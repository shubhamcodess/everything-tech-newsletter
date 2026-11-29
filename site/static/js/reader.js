// The reading panel. "Full story" on a card (or e, or a #s-N link, or a Live Wire
// headline) opens the story's full write-up here instead of expanding the card,
// so the masonry never reflows. The panel is a native <dialog> (focus trap, Esc,
// backdrop for free); its content is cloned from the <template> the build wrote
// for each story. j/k step through the visible stories in rank order.
import { copyText } from "./toast.js";
import { printStory } from "./print.js";

const READ_KEY = "et-read";
let dlg, content, scroller, pos, source, current = null;

const storyNum = (card) => +card.id.replace("s-", "");
const visible = () => [...document.querySelectorAll(".story[id^='s-']")]
  .filter((c) => !c.hidden && document.getElementById(`full-${c.id}`))
  .sort((a, b) => storyNum(a) - storyNum(b));

function remember(card) {
  card.classList.add("is-read");
  try {
    const ids = new Set(JSON.parse(localStorage.getItem(READ_KEY) || "[]"));
    ids.add(`${location.pathname}#${card.id}`);
    localStorage.setItem(READ_KEY, JSON.stringify([...ids].slice(-500)));
  } catch (e) {}
}

export function openStory(card, { push = true } = {}) {
  if (!dlg || !card) return;
  const tpl = document.getElementById(`full-${card.id}`);
  if (!tpl) return;
  current = card;
  content.replaceChildren(tpl.content.cloneNode(true));
  scroller.scrollTop = 0;
  content.querySelectorAll("img").forEach((img) => img.addEventListener("error", () => img.closest("figure")?.remove()));
  const list = visible();
  pos.textContent = `${list.indexOf(card) + 1} of ${list.length}`;
  source.href = card.querySelector("h3 a")?.href || "#";
  dlg.style.setProperty("--c", card.style.getPropertyValue("--c"));
  if (!dlg.open) { dlg.showModal(); document.documentElement.classList.add("reading"); }
  if (push) history.replaceState(null, "", `${location.pathname}${location.search}#${card.id}`);
  remember(card);
}

function step(d) {
  const list = visible();
  const next = list[list.indexOf(current) + d];
  if (next) openStory(next);
}

function copy() {
  if (current) copyText(`${location.origin}${location.pathname}#${current.id}`);
}

export const readerOpen = () => !!dlg?.open;

export function initReader() {
  dlg = document.getElementById("reader");
  if (!dlg) return;
  content = dlg.querySelector("[data-r-content]");
  scroller = dlg.querySelector("[data-r-scroll]");
  pos = dlg.querySelector("[data-r-pos]");
  source = dlg.querySelector("[data-r-source]");

  try {
    const read = new Set(JSON.parse(localStorage.getItem(READ_KEY) || "[]"));
    document.querySelectorAll(".story[id^='s-']").forEach((c) => read.has(`${location.pathname}#${c.id}`) && c.classList.add("is-read"));
  } catch (e) {}

  dlg.addEventListener("close", () => {
    document.documentElement.classList.remove("reading");
    history.replaceState(null, "", location.pathname + location.search);
    if (current) {
      // bring the card you were on into view and let it glow briefly; no lasting highlight
      document.querySelectorAll(".story.is-current").forEach((c) => c.classList.remove("is-current"));
      current.scrollIntoView({ block: "nearest" });
      current.classList.remove("just-read");
      void current.offsetWidth;
      current.classList.add("just-read");
      setTimeout(() => current?.classList.remove("just-read"), 1700);
    }
  });
  dlg.addEventListener("click", (e) => { if (e.target === dlg) dlg.close(); }); // click on the backdrop
  dlg.querySelector("[data-r-close]").addEventListener("click", () => dlg.close());
  dlg.querySelector("[data-r-prev]").addEventListener("click", () => step(-1));
  dlg.querySelector("[data-r-next]").addEventListener("click", () => step(1));
  dlg.querySelector("[data-r-copy]").addEventListener("click", copy);
  dlg.querySelector("[data-r-pdf]").addEventListener("click", () => printStory(current));

  document.addEventListener("click", (e) => {
    const btn = e.target.closest("[data-open]");
    if (btn) { e.preventDefault(); openStory(btn.closest(".story")); }
  });

  dlg.addEventListener("keydown", (e) => {
    if (e.metaKey || e.ctrlKey || e.altKey) return;
    if (e.key === "j" || e.key === "ArrowRight") step(1);
    else if (e.key === "k" || e.key === "ArrowLeft") step(-1);
    else if (e.key === "c") copy();
    else if (e.key === "o") open(source.href, "_blank", "noopener");
    else return;
    e.preventDefault();
    e.stopPropagation();
  });

  // a shared link (#s-4) or a Live Wire headline opens the story
  const fromHash = () => {
    const card = /^#s-\d+$/.test(location.hash) && document.querySelector(location.hash);
    if (card && document.getElementById(`full-${card.id}`)) openStory(card, { push: false });
  };
  addEventListener("hashchange", fromHash);
  fromHash();
}
