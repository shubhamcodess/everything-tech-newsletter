// The paper's behaviour, carried over from the 1.x template: masonry columns (now
// with balanced bottoms), topic/signal filters, copy link, "more from the wire",
// picture framing, the pinned sidebar and the j/k/e/o/c shortcuts. "e" and the
// "Full story" button open the reading panel (reader.js) instead of expanding.
import { copyText } from "./toast.js";
import { openStory, readerOpen } from "./reader.js";

const reduced = () => matchMedia("(prefers-reduced-motion: reduce)").matches;
const state = { topic: "", signal: "", cursor: -1 };

/* ---------- masonry: each card goes to the shortest column, in rank order ---------- */
function masonryCols(grid) {
  const max = +grid.dataset.cols || 3;
  return innerWidth <= 720 ? 1 : innerWidth <= 1180 ? Math.min(2, max) : max;
}
function place(grid, n) {
  const cols = Array.from({ length: n }, () => Object.assign(document.createElement("div"), { className: "mcol" }));
  grid.replaceChildren(...cols);
  grid._cards.forEach((card) => {
    const target = card.hidden || getComputedStyle(card).display === "none"
      ? cols[0]
      : cols.reduce((best, c) => (c.offsetHeight < best.offsetHeight ? c : best), cols[0]);
    target.appendChild(card);
  });
  const h = cols.map((c) => c.offsetHeight);
  return Math.max(...h) - Math.min(...h);   // how ragged the bottom is
}
function layoutMasonry(grid) {
  if (!grid._cards) grid._cards = [...grid.querySelectorAll(".story")];
  grid.querySelectorAll(".story").forEach(reset);
  place(grid, masonryCols(grid));
  grid.dataset.laid = masonryCols(grid);
}
const layoutAll = () => document.querySelectorAll(".masonry").forEach((g) => { layoutMasonry(g); balance(g); });

/* Balanced bottoms. Greedy placement still leaves columns ending at different
   heights, worst with an odd number of cards. So each shorter column is topped up
   until its bottom meets the tallest one: first by showing more lines of its cards'
   teasers (the paragraph is already there, just clamped), bottom card first, then by
   stretching the column's last card for whatever is left under one line. The cards
   keep their criss-cross heights; only the ragged edge goes. */
function reset(card) {
  card.style.removeProperty("min-height");
  card.querySelectorAll(":scope > .body p, :scope > .takeaways").forEach((el) => { el.classList.remove("on"); el.style.removeProperty("--clamp"); });
}

/* Balanced bottoms. Greedy placement still leaves columns ending at different
   heights. Each shorter column is topped up until its bottom meets the tallest one,
   bottom card first: the card's takeaways where they fit whole, then more lines of
   its text (every card carries all its paragraphs, clamped). Whatever is left, under
   about a line, becomes space above the last card's buttons. The cards keep their
   criss-cross heights; only the ragged edge goes. Works for any number of cards. */
function balance(grid) {
  const cols = [...grid.querySelectorAll(":scope > .mcol")];
  if (cols.length < 2) return;
  const tallest = Math.max(...cols.map((c) => c.offsetHeight));
  const boxed = !grid.classList.contains("briefs");
  cols.forEach((col) => {
    const gap = () => tallest - col.offsetHeight;
    if (gap() < 4) return;
    const cards = [...col.querySelectorAll(".story")].filter((c) => !c.hidden && c.offsetParent).reverse();
    for (const card of cards) {
      const tk = card.classList.contains("collapsible") && card.querySelector(":scope > .takeaways");
      if (!tk || gap() < 60) continue;
      tk.classList.add("on");
      if (gap() < 0) tk.classList.remove("on");
    }
    for (const card of cards) {
      if (!card.classList.contains("collapsible")) continue;
      for (const p of card.querySelectorAll(":scope > .body p")) {
        if (gap() < 4) break;
        fill(p, gap(), card.classList.contains("brief-item"));
        while (gap() < 0 && shrink(p)) { /* never push past the tallest column */ }
      }
    }
    const last = cards[0];
    if (gap() <= 0) return;
    if (boxed && last) last.style.minHeight = `${last.offsetHeight + gap()}px`;
    // In Brief has no boxes: spread the last few pixels evenly between its items instead
    else if (!boxed) { col.style.minHeight = `${tallest}px`; col.classList.add("spread"); }
  });
}

const lineHeight = (p) => parseFloat(getComputedStyle(p).lineHeight) || 28;
const isTeaser = (p, brief) => !brief && !p.previousElementSibling; // the always-visible first paragraph

// show as many more lines of one paragraph as fit in `room` pixels
function fill(p, room, brief) {
  const teaser = isTeaser(p, brief);
  const lh = lineHeight(p);
  const visible = teaser || p.classList.contains("on");
  const shown = visible ? Math.round(p.clientHeight / lh) : 0;
  const before = p.parentElement.offsetHeight;
  if (!teaser) p.classList.add("on");
  p.style.setProperty("--clamp", "999");
  const total = Math.round(p.scrollHeight / lh);
  const cost = visible ? 0 : Math.max(0, p.parentElement.offsetHeight - before - p.offsetHeight); // margins it brings
  const add = Math.max(0, Math.min(total - shown, Math.floor((room - cost) / lh)));
  if (!teaser && shown + add < 2) { p.classList.remove("on"); p.style.removeProperty("--clamp"); return; }
  p.style.setProperty("--clamp", String((teaser ? Math.max(6, shown) : shown) + add));
}

// take one line back off a paragraph; false when there is nothing left to take
function shrink(p) {
  const n = parseInt(p.style.getPropertyValue("--clamp")) || 0;
  if (p.classList.contains("on") && n <= 2) { p.classList.remove("on"); p.style.removeProperty("--clamp"); return true; }
  if (!p.classList.contains("on") && n <= 6) return false;
  p.style.setProperty("--clamp", String(n - 1));
  return true;
}

/* ---------- filters (state lives in the URL: ?t=Security&s=must-read) ---------- */
function readUrl() {
  const q = new URLSearchParams(location.search);
  state.topic = q.get("t") || "";
  state.signal = q.get("s") || "";
}
function writeUrl() {
  const q = new URLSearchParams(location.search);
  state.topic ? q.set("t", state.topic) : q.delete("t");
  state.signal ? q.set("s", state.signal) : q.delete("s");
  const qs = q.toString();
  history.replaceState(null, "", location.pathname + (qs ? `?${qs}` : "") + location.hash);
}
function applyFilters() {
  const cards = document.querySelectorAll(".story");
  const filtered = !!(state.topic || state.signal);
  let shown = 0;
  cards.forEach((card) => {
    const ok = (!state.topic || card.dataset.topic === state.topic) && (!state.signal || card.dataset.signal === state.signal);
    card.hidden = !ok;
    shown += ok;
  });
  document.querySelectorAll("[data-section]").forEach((sec) => {
    sec.hidden = !sec.querySelector(".story:not([hidden])");
    const grid = sec.querySelector(".grid-wire, .grid-feature");
    if (!grid) return;
    const visible = grid.querySelectorAll(".story:not([hidden])").length;
    if (grid.classList.contains("grid-wire")) grid.classList.toggle("filtering", filtered);
    else grid.classList.toggle("is-filtered", filtered && visible > 0 && visible < 4);
  });
  document.querySelectorAll(".pill").forEach((p) => {
    const cur = p.dataset.filter === "t" ? state.topic : state.signal;
    p.setAttribute("aria-pressed", String(cur === p.dataset.value));
  });
  const status = document.getElementById("filter-status");
  if (status) status.textContent = filtered ? `showing ${shown} of ${cards.length}` : "";
  document.getElementById("empty-filter")?.classList.toggle("on", cards.length > 0 && shown === 0);
  layoutAll();
}
const clearFilters = () => { state.topic = state.signal = ""; writeUrl(); applyFilters(); };

/* ---------- cards ---------- */
function copyLink(card) {
  if (card) copyText(`${location.origin}${location.pathname}#${card.id}`);
}
const visibleCards = () => [...document.querySelectorAll(".story:not([hidden])")].filter((c) => c.offsetParent).sort((a, b) => a.dataset.n - b.dataset.n);
const currentCard = () => document.querySelector(".story.is-current");
function focusCard(i) {
  const cards = visibleCards();
  if (!cards.length) return;
  state.cursor = Math.max(0, Math.min(cards.length - 1, i));
  document.querySelectorAll(".story.is-current").forEach((c) => c.classList.remove("is-current"));
  const card = cards[state.cursor];
  card.classList.add("is-current");
  card.scrollIntoView({ block: "start", behavior: reduced() ? "auto" : "smooth" });
}

/* pictures: logos get padding, odd shapes are shown whole over a blurred copy, broken ones go */
function framePictures() {
  const frame = (img) => {
    const fig = img.closest("figure");
    if (!img.naturalWidth) return;
    if (img.naturalWidth < 700) { fig.classList.add("logo"); return; }
    const box = fig.getBoundingClientRect();
    if (!box.width || !box.height) return;
    const a = img.naturalWidth / img.naturalHeight, b = box.width / box.height;
    if (1 - Math.min(a, b) / Math.max(a, b) > 0.14) {
      fig.style.setProperty("--src", `url("${img.currentSrc.replace(/"/g, "%22")}")`);
      fig.classList.add("fit");
    }
  };
  document.querySelectorAll(".story figure img").forEach((img) => {
    img.complete ? frame(img) : img.addEventListener("load", () => { frame(img); layoutAll(); });
    img.addEventListener("error", () => {
      img.closest(".lead")?.classList.remove("has-image");
      img.closest("figure")?.remove();
      layoutAll();
    });
  });
}

/* a sidebar taller than the window pins by its bottom edge so all of it is reachable */
function pinSide() {
  const side = document.querySelector(".front > .side");
  const bar = parseFloat(getComputedStyle(document.documentElement).getPropertyValue("--appbar-h")) || 52;
  if (side) side.style.setProperty("--side-top", Math.min(bar + 20, innerHeight - side.offsetHeight - 20) + "px");
}

export function initEdition() {
  if (!document.querySelector(".front")) return;
  readUrl();
  framePictures();
  applyFilters();
  pinSide();
  document.fonts?.ready.then(layoutAll);
  addEventListener("resize", () => {
    pinSide();
    if ([...document.querySelectorAll(".masonry")].some((g) => masonryCols(g) !== +g.dataset.laid)) layoutAll();
  });

  document.addEventListener("click", (ev) => {
    const pill = ev.target.closest(".pill");
    if (pill) {
      const key = pill.dataset.filter === "t" ? "topic" : "signal";
      state[key] = state[key] === pill.dataset.value ? "" : pill.dataset.value;
      writeUrl();
      applyFilters();
      return;
    }
    const act = ev.target.closest("[data-act]");
    if (!act) return;
    const card = act.closest(".story");
    switch (act.dataset.act) {
      case "copy": copyLink(card); break;
      case "clear": clearFilters(); break;
      case "more-wire":
        document.querySelectorAll(".grid-wire .deferred").forEach((c) => c.classList.remove("deferred"));
        act.closest(".more-wrap").remove();
        layoutAll();
        break;
    }
  });

  document.addEventListener("keydown", (ev) => {
    if (readerOpen()) return;
    if (ev.metaKey || ev.ctrlKey || ev.altKey || /INPUT|TEXTAREA|SELECT/.test(ev.target.tagName)) return;
    switch (ev.key) {
      case "j": focusCard(state.cursor + 1); break;
      case "k": focusCard(state.cursor - 1); break;
      case "o": { const a = currentCard()?.querySelector("h3 a"); if (a) open(a.href, "_blank", "noopener"); break; }
      case "e": if (currentCard()) openStory(currentCard()); break;
      case "c": copyLink(currentCard()); break;
      case "Escape": if (state.topic || state.signal) clearFilters(); else return; break;
      default: return;
    }
    ev.preventDefault();
  });

}
