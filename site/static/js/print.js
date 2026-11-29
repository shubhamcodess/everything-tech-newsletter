// PDF export through the browser's print dialog ("Save as PDF"). The cards on the
// page are clamped teasers, so the paper is built from each story's full write-up
// (the <template> the build already ships for the reading panel) and printed in the
// theme the page is showing. printEdition() prints every story; printStory() one.
const root = () => document.getElementById("print-root");

const SECTIONS = [
  ["must-read", "Must-read", "The stories not to miss today"],
  ["recommended", "Recommended", "Solid reads, worth the time"],
  ["notable", "In brief", "Quick hits worth knowing about"],
];

// picture frame shapes (width / height) per kind of story: [squarest, widest]
const FRAMES = { single: [1.6, 2.3], "must-read": [1.75, 2.3], side: [1.3, 1.9] };

// A4 and its margins, in mm; the page area is what the layout pass measures against
const PAGE = { top: 18, side: 17, bottom: 17 };
PAGE.w = 210 - 2 * PAGE.side;
PAGE.h = 297 - PAGE.top - PAGE.bottom;
const MM = 96 / 25.4;

function el(tag, cls, text) {
  const n = document.createElement(tag);
  if (cls) n.className = cls;
  if (text != null) n.textContent = text;
  return n;
}

const clean = (s) => (s || "").replace(/\s+/g, " ").trim();
const textOf = (sel, from = document) => clean(from.querySelector(sel)?.textContent);
const theme = () => document.documentElement.dataset.theme
  || (matchMedia("(prefers-color-scheme: light)").matches ? "light" : "dark");
const ordered = () => [...document.querySelectorAll(".story[id^='s-']")].sort((a, b) => +a.id.slice(2) - +b.id.slice(2));

function edition() {
  const mh = document.querySelector("[data-nameplate]");
  const site = clean(mh?.querySelector(".mh-name span")?.firstChild?.textContent) || "EverythingTech";
  let host = "";
  try { host = new URL(document.querySelector("link[rel=canonical]")?.href || location.href).host; } catch (e) {}
  return {
    site,
    host,
    neon: textOf(".tag-neon", mh || document),
    tagline: textOf(".tag-body", mh || document),
    number: textOf(".folio-ed b", mh || document),
    minutes: (textOf(".f-min", mh || document).match(/\d+/) || [""])[0],
    date: textOf(".folio-date .fl", mh || document),
    iso: document.querySelector(".folio-date")?.getAttribute("datetime") || "",
    chip: mh?.querySelector("svg.chip"),
  };
}

function brand(info) {
  const b = el("div", "pr-brand");
  if (info.chip) {
    const chip = info.chip.cloneNode(true);
    chip.setAttribute("class", "pr-chip");
    b.appendChild(chip);
  }
  const name = el("span", "pr-name", info.site);
  name.appendChild(el("span", "pr-cursor", "_"));
  b.appendChild(name);
  return b;
}

function masthead(info, cards) {
  const h = el("header", "pr-mast");
  h.appendChild(brand(info));
  const tag = el("p", "pr-tag");
  if (info.neon) tag.append(el("span", "pr-neon", info.neon), " ");
  tag.append(info.tagline);
  h.appendChild(tag);
  const folio = el("div", "pr-folio");
  folio.append(
    el("span", null, info.number ? `Edition No. ${info.number}` : ""),
    el("span", "pr-date", info.date),
    el("span", null, [`${cards.length} stories`, info.minutes && `${info.minutes} min read`].filter(Boolean).join(" · ")),
  );
  h.appendChild(folio);
  return h;
}

function strip(info, label) {
  const h = el("header", "pr-strip");
  h.appendChild(brand(info));
  const right = el("div", "pr-strip-meta");
  right.append(el("span", "pr-date", info.date), el("span", null, [info.number && `Edition No. ${info.number}`, label].filter(Boolean).join(" · ")));
  h.appendChild(right);
  return h;
}

function shortUrl(href) {
  try {
    const u = new URL(href);
    const path = u.pathname.replace(/\/$/, "");
    const s = u.host.replace(/^www\./, "") + path;
    return s.length > 72 ? `${s.slice(0, 71)}…` : s;
  } catch (e) { return href; }
}

function story(card, { single = false } = {}) {
  const tpl = document.getElementById(`full-${card.id}`);
  const src = tpl?.content.firstElementChild;
  if (!src) return null;
  const pick = (sel) => src.querySelector(sel)?.cloneNode(true);
  const signal = card.dataset.signal || "recommended";
  const a = el("article", `pr-story pr-${signal}`);
  a.id = `pr-${card.id}`;
  a.style.setProperty("--c", card.style.getPropertyValue("--c") || "var(--accent)");

  const lede = el("div", "pr-lede");
  const side = !single && signal === "recommended";
  if (side) lede.classList.add("is-side");
  const head = el("header", "pr-head");
  [pick(".kicker"), pick(".r-title"), pick(".dek"), pick(".byline")].forEach((n) => n && head.appendChild(n));
  head.querySelector(".r-title")?.classList.add("pr-title");
  lede.appendChild(head);

  const img = src.querySelector(".r-img img");
  if (img && (single || signal !== "notable")) {
    const fig = el("figure", "pr-fig");
    const box = el("div", "pr-frame");
    const [lo, hi] = FRAMES[single ? "single" : side ? "side" : signal] || FRAMES.side;
    Object.assign(box.dataset, { lo, hi });
    box.style.aspectRatio = String(hi);
    const pic = img.cloneNode();
    pic.removeAttribute("decoding");
    box.appendChild(pic);
    fig.appendChild(box);
    const credit = textOf(".byline a", src);
    if (credit) fig.appendChild(el("figcaption", null, `Image · ${credit}`));
    lede.appendChild(fig);
  }
  a.appendChild(lede);

  // one text column with a rail beside it: Chrome leaves the second of two CSS columns
  // empty once a story runs onto a new page
  const cols = el("div", "pr-cols");
  const body = pick(".body");
  if (body) {
    body.classList.add("pr-body");
    if (signal === "notable" && !single) body.classList.remove("dropcap");
    cols.appendChild(body);
  }
  const rail = el("aside", "pr-rail");
  const take = pick(".takeaways");
  if (take) rail.appendChild(take);

  const foot = el("div", "pr-src");
  const href = card.querySelector("h3 a")?.href;
  if (href) {
    foot.appendChild(el("p", "pr-src-label", "Read the original"));
    const link = el("a", null, shortUrl(href));
    link.href = href;
    foot.appendChild(link);
  }
  const also = pick(".also");
  if (also) foot.appendChild(also);
  if (foot.childElementCount) rail.appendChild(foot);
  cols.prepend(rail);
  a.appendChild(cols);
  return a;
}

function contents(cards) {
  const box = el("section", "pr-toc");
  const h = el("div", "pr-box-head");
  h.append(el("h2", null, "In this edition"), el("span", null, `${cards.length} stories`));
  box.appendChild(h);
  const ol = el("ol");
  cards.forEach((c) => {
    const tpl = document.getElementById(`full-${c.id}`);
    if (!tpl) return;
    const li = el("li");
    li.style.setProperty("--c", c.style.getPropertyValue("--c") || "var(--accent)");
    const link = el("a");
    link.href = `#pr-${c.id}`;
    link.append(el("span", "pr-toc-n", c.id.slice(2).padStart(2, "0")), el("span", "pr-toc-t", textOf(".r-title", tpl.content)));
    li.appendChild(link);
    if (c.dataset.signal === "must-read") li.classList.add("is-must");
    ol.appendChild(li);
  });
  box.appendChild(ol);
  return box;
}

function briefBox() {
  const list = document.querySelector(".brief ol");
  if (!list) return null;
  const box = el("section", "pr-brief");
  const h = el("div", "pr-box-head");
  h.append(el("h2", null, "The Brief"), el("span", null, "60-second version"));
  box.append(h, list.cloneNode(true));
  return box;
}

function colophon(info) {
  const f = el("footer", "pr-colophon");
  f.appendChild(el("span", "pr-end", "■"));
  f.appendChild(el("p", null, [`${info.site}${info.number ? `, edition No. ${info.number}` : ""}${info.date ? `, ${info.date}` : ""}.`, info.host && `Every edition at ${info.host}`].filter(Boolean).join(" ")));
  return f;
}

function editionDoc(info) {
  const cards = ordered();
  const doc = el("div", "pr-doc pr-edition");
  doc.appendChild(masthead(info, cards));
  const brief = briefBox();
  if (brief) doc.appendChild(brief);
  doc.appendChild(contents(cards));
  SECTIONS.forEach(([key, title, note]) => {
    const group = cards.filter((c) => (c.dataset.signal || "recommended") === key);
    if (!group.length) return;
    const sec = el("section", `pr-section pr-section-${key}`);
    const h = el("div", "pr-section-head");
    h.append(el("h2", null, title), el("span", null, `${note} · ${group.length}`));
    sec.appendChild(h);
    group.forEach((c) => { const s = story(c); if (s) sec.appendChild(s); });
    doc.appendChild(sec);
  });
  doc.appendChild(colophon(info));
  return doc;
}

function storyDoc(info, card) {
  const doc = el("div", "pr-doc pr-single");
  doc.appendChild(strip(info, card.dataset.topic || ""));
  const s = story(card, { single: true });
  if (s) doc.appendChild(s);
  return doc;
}

// @page can't read CSS variables, so the paper colour and the running header
// are written out with the page's resolved theme values.
const cssString = (s) => `"${String(s).replace(/[\\"]/g, "\\$&").replace(/[\n\r]/g, " ")}"`;

function pageStyle(info, label) {
  const cs = getComputedStyle(document.documentElement);
  const v = (name, fallback) => clean(cs.getPropertyValue(name)) || fallback;
  const light = theme() === "light";
  const paper = light ? v("--surface", "#faf7f0") : v("--bg", "#16181f");
  const faint = v("--muted", "#888");
  const mono = v("--font-mono", "monospace");
  const box = `font-family: ${mono}; font-size: 6.8pt; letter-spacing: .12em; text-transform: uppercase; color: ${faint};`;
  const left = [info.site, info.number && `No. ${info.number}`].filter(Boolean).join(" · ");
  return `
@page {
  size: A4; margin: ${PAGE.top}mm ${PAGE.side}mm ${PAGE.bottom}mm; background: ${paper};
  @top-left { content: ${cssString(left)}; ${box} vertical-align: bottom; padding-bottom: 4mm; }
  @top-right { content: ${cssString([info.date, label].filter(Boolean).join(" · "))}; ${box} vertical-align: bottom; padding-bottom: 4mm; }
  @bottom-right { content: counter(page) " / " counter(pages); ${box} vertical-align: top; padding-top: 4mm; }
  @bottom-left { content: ${cssString(info.host)}; ${box} vertical-align: top; padding-top: 4mm; }
}
@page :first { @top-left { content: none; } @top-right { content: none; } }
html.printing { --pr-paper: ${paper}; }`;
}

function setFrame(box, [lo, hi]) {
  box.style.aspectRatio = String(Math.min(hi, Math.max(lo, +box.dataset.ratio || hi)));
}

// the frame takes the picture's own shape within its range, so little is cropped;
// small pictures, logos and far-off shapes are shown whole over a blur instead
function showWhole(box) {
  if (box.classList.contains("is-fit")) return;
  box.classList.add("is-fit");
  const blur = box.querySelector("img").cloneNode();
  blur.className = "pr-blur";
  blur.alt = "";
  box.prepend(blur);
}

function frame(img) {
  const ratio = img.naturalWidth / img.naturalHeight;
  const box = img.parentElement;
  box.dataset.ratio = ratio;
  setFrame(box, [+box.dataset.lo, +box.dataset.hi]);
  if (img.naturalWidth < 520 || ratio < box.dataset.lo * 0.75 || ratio > box.dataset.hi * 1.4) showWhole(box);
}

// make a frame shorter; past a light crop the picture is shown whole instead
function resize(box, h) {
  const w = box.offsetWidth;
  if (h < w / 3.2) return false;
  box.style.aspectRatio = `${w} / ${h}`;
  if (w / h > (+box.dataset.ratio || 0) * 1.25) showWhole(box);
  return true;
}

function fitImages(el) {
  return Promise.all([...el.querySelectorAll(".pr-fig img")].map(async (img) => {
    try {
      if (!img.complete) await new Promise((r, x) => { img.onload = r; img.onerror = x; });
      if (!img.naturalWidth) throw new Error("empty");
      await img.decode().catch(() => {});
    } catch (e) { img.closest("figure").remove(); return; }
    frame(img);
  }));
}

// Chrome won't split a story's opening (headline and picture), so one that misses the
// room left on a page leaves a hole there. Walk the paper as it will print and, where
// an opening doesn't fit, shrink its picture or move it beside the headline. Only
// sizes change here, never breaks: a misjudged size costs little, a misplaced break
// costs a page.
function paginate(doc) {
  const pageH = PAGE.h * MM;
  const tail = 16 * MM;      // the opening keeps ~3 lines of text with it
  const worth = 45 * MM;     // less room than this isn't worth squeezing an opening into
  const loss = 7 * MM;       // room a break inside a story costs (widows, orphans, unsplit items)
  const origin = doc.getBoundingClientRect().top;
  const top = (n) => n.getBoundingClientRect().top - origin;
  let shift = 0;             // space the breaks so far have added above the current node
  for (const s of doc.querySelectorAll(".pr-section-must-read, .pr-story")) {
    const at = (top(s) + shift) % pageH;
    if (s.matches(".pr-section")) { if (at > 1) shift += pageH - at; continue; }
    const n = s.querySelector(".pr-lede");
    const room = pageH - (top(n) + shift) % pageH;
    const fits = () => n.offsetHeight + tail <= room;
    const box = n.querySelector(".pr-frame");
    if (!fits() && box && room >= worth) {
      const was = box.style.aspectRatio, whole = box.classList.contains("is-fit");
      const undo = () => { if (!whole) { box.classList.remove("is-fit"); box.querySelector(".pr-blur")?.remove(); } };
      const shrink = () => resize(box, box.offsetHeight - (n.offsetHeight + tail - room)) && fits();
      let ok = shrink();
      if (!ok && !n.classList.contains("is-side")) {
        undo();
        n.classList.add("is-side");
        setFrame(box, FRAMES.side);
        ok = fits() || shrink();
        if (!ok) n.classList.remove("is-side");
      }
      if (!ok) {
        box.style.aspectRatio = was;
        undo();
      }
    }
    if (!fits()) shift += room;   // Chrome moves the opening to the next page
    const start = (top(s) + shift) % pageH;
    shift += Math.floor((start + s.offsetHeight) / pageH) * loss;
  }

  // a single story that spills a little onto one more page gets a shorter picture, or
  // the picture beside the headline, instead
  const box = doc.matches(".pr-single") && doc.querySelector(".pr-frame");
  if (box) {
    const pages = () => Math.ceil((doc.offsetHeight + Math.floor(doc.offsetHeight / pageH) * loss) / pageH);
    const before = pages(), was = box.style.aspectRatio, whole = box.classList.contains("is-fit");
    const over = doc.offsetHeight + (before - 1) * loss - (before - 1) * pageH;
    if (before > 1 && over < box.offsetHeight / 2 && resize(box, box.offsetHeight - over - 6 * MM) && pages() < before) return;
    box.style.aspectRatio = was;
    if (!whole) { box.classList.remove("is-fit"); box.querySelector(".pr-blur")?.remove(); }
    if (before > 1) {
      const lede = box.closest(".pr-lede");
      lede.classList.add("is-side");
      setFrame(box, FRAMES.side);
      if (pages() >= before) { lede.classList.remove("is-side"); box.style.aspectRatio = was; }
    }
  }
}

// lay the paper out off-screen at its printed width, so paginate() measures real lines
function measure(el, on) {
  el.classList.toggle("is-measuring", on);
  el.style.width = on ? `${PAGE.w}mm` : "";
}

let busy = false;

async function run(build, title) {
  const el = root();
  if (!el || busy) return;
  busy = true;
  const info = edition();
  const { doc, label } = build(info);
  const style = Object.assign(document.createElement("style"), { id: "print-page", textContent: pageStyle(info, label) });
  document.head.appendChild(style);
  el.dataset.theme = theme();
  el.replaceChildren(doc);
  const was = document.title;
  document.title = title;   // becomes the PDF's file name
  measure(el, true);
  await Promise.race([
    Promise.all([fitImages(el), document.fonts.ready]),
    new Promise((r) => setTimeout(r, 5000)),
  ]);
  // a picture still loading at the deadline would print as an empty frame
  el.querySelectorAll(".pr-fig img:not(.pr-blur)").forEach((img) => { if (!img.complete || !img.naturalWidth) img.closest("figure").remove(); });
  paginate(doc);
  measure(el, false);
  document.documentElement.classList.add("printing");
  const done = () => {
    document.documentElement.classList.remove("printing");
    document.title = was;
    el.replaceChildren();
    style.remove();
    busy = false;
    removeEventListener("afterprint", done);
  };
  addEventListener("afterprint", done);
  print();
}

const fileDate = (info) => info.iso || info.date;

export function printEdition() {
  run((info) => ({ doc: editionDoc(info), label: "" }), `${edition().site} ${fileDate(edition())}`);
}

export function printStory(card) {
  if (!card) return;
  const info = edition();
  const headline = clean(card.querySelector("h3")?.textContent) || "story";
  run((i) => ({ doc: storyDoc(i, card), label: card.dataset.topic || "" }), `${info.site} ${fileDate(info)} - ${headline.slice(0, 80)}`);
}

export function initPrint() {
  // Cmd/Ctrl+P on a news page prints the paper too, not the screen layout. The
  // dialog opens synchronously, so images that aren't loaded yet are left out.
  addEventListener("beforeprint", () => {
    if (busy || document.documentElement.classList.contains("printing") || !document.querySelector("[data-print-edition]")) return;
    const info = edition();
    const style = Object.assign(document.createElement("style"), { id: "print-page", textContent: pageStyle(info, "") });
    document.head.appendChild(style);
    const el = root();
    el.dataset.theme = theme();
    const doc = editionDoc(info);
    el.replaceChildren(doc);
    el.querySelectorAll(".pr-fig img").forEach((img) => (img.complete && img.naturalWidth ? frame(img) : img.closest("figure").remove()));
    measure(el, true);
    paginate(doc);
    measure(el, false);
    document.documentElement.classList.add("printing");
    addEventListener("afterprint", () => {
      document.documentElement.classList.remove("printing");
      el.replaceChildren();
      style.remove();
    }, { once: true });
  });
  document.addEventListener("click", (e) => {
    if (e.target.closest("[data-print-edition]")) { e.preventDefault(); printEdition(); }
  });
  document.addEventListener("keydown", (e) => {
    if (e.key === "p" && !e.metaKey && !e.ctrlKey && !e.altKey && !/INPUT|TEXTAREA|SELECT/.test(e.target.tagName)
        && !document.querySelector("dialog[open]") && document.querySelector("[data-print-edition]")) {
      e.preventDefault();
      printEdition();
    }
  });
}
