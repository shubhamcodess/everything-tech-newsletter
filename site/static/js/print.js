// PDF export through the browser's print dialog ("Save as PDF"). The cards on the
// page are clamped teasers, so the printout is built from each story's full
// write-up (the <template> the build already ships for the reading panel), laid out
// as a clean, light paper. printEdition() prints every story; printStory() one.
const root = () => document.getElementById("print-root");

function head(label) {
  const mh = document.querySelector("[data-nameplate]");
  const name = mh?.querySelector(".mh-name span")?.firstChild?.textContent?.trim() || "EverythingTech";
  const tag = mh?.querySelector(".tagline")?.textContent?.trim() || "";
  const ed = mh?.querySelector(".folio-ed")?.textContent?.trim() || "";
  const date = mh?.querySelector(".folio-date")?.textContent?.trim() || "";
  const h = document.createElement("header");
  h.className = "pr-head";
  h.innerHTML = `<p class="pr-name"></p><p class="pr-tag"></p><p class="pr-folio"><span></span><span></span><span></span></p>`;
  h.querySelector(".pr-name").textContent = name;
  h.querySelector(".pr-tag").textContent = tag;
  const [a, b, c] = h.querySelectorAll(".pr-folio span");
  a.textContent = ed; b.textContent = date; c.textContent = label;
  return h;
}

function story(card) {
  const tpl = document.getElementById(`full-${card.id}`);
  if (!tpl) return null;
  const node = tpl.content.firstElementChild.cloneNode(true);
  node.classList.add("pr-story");
  const src = card.querySelector("h3 a")?.href;
  if (src) {
    const p = document.createElement("p");
    p.className = "pr-src";
    p.textContent = `Read at the source: ${src}`;
    node.appendChild(p);
  }
  return node;
}

function waitForImages(el, ms = 4000) {
  const imgs = [...el.querySelectorAll("img")];
  imgs.forEach((img) => img.addEventListener("error", () => img.closest("figure")?.remove()));
  return Promise.race([
    Promise.all(imgs.map((img) => img.complete ? null : new Promise((r) => { img.onload = img.onerror = r; }))),
    new Promise((r) => setTimeout(r, ms)),
  ]);
}

async function run(nodes, title) {
  const el = root();
  if (!el) return;
  el.replaceChildren(...nodes.filter(Boolean));
  const was = document.title;
  document.title = title;   // becomes the PDF's file name
  document.documentElement.classList.add("printing");
  await waitForImages(el);
  const done = () => {
    document.documentElement.classList.remove("printing");
    document.title = was;
    el.replaceChildren();
    removeEventListener("afterprint", done);
  };
  addEventListener("afterprint", done);
  print();
}

const ordered = () => [...document.querySelectorAll(".story[id^='s-']")].sort((a, b) => +a.id.slice(2) - +b.id.slice(2));
const dateLabel = () => document.querySelector(".folio-date")?.getAttribute("datetime") || "";

function editionNodes() {
  const cards = ordered();
  const brief = document.querySelector(".side .brief ol")?.cloneNode(true);
  const nodes = [head(`${cards.length} stories`)];
  if (brief) {
    const box = document.createElement("section");
    box.className = "pr-brief";
    box.innerHTML = "<h2>The Brief</h2>";
    box.appendChild(brief);
    nodes.push(box);
  }
  cards.forEach((c) => nodes.push(story(c)));
  return nodes;
}

export function printEdition() {
  run(editionNodes(), `EverythingTech ${dateLabel()}`);
}

export function printStory(card) {
  if (!card) return;
  const headline = card.querySelector("h3")?.textContent?.trim() || "story";
  run([head(card.querySelector(".kicker .topic")?.textContent || ""), story(card)], `EverythingTech ${dateLabel()} - ${headline.slice(0, 80)}`);
}

export function initPrint() {
  // Cmd/Ctrl+P on a news page prints the paper too, not the screen layout
  addEventListener("beforeprint", () => {
    if (document.documentElement.classList.contains("printing") || !document.querySelector("[data-print-edition]")) return;
    root()?.replaceChildren(...editionNodes().filter(Boolean));
    document.documentElement.classList.add("printing");
    addEventListener("afterprint", () => { document.documentElement.classList.remove("printing"); root()?.replaceChildren(); }, { once: true });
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
