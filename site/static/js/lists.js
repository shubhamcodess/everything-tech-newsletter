// Filter pills and sortable tables for list pages (repos, models, archive).
//   <button data-list-filter="lang" data-value="Rust">  hides items in [data-list]
//   whose data-lang doesn't match. data-value="" shows everything.
//   <table data-sortable> with <th data-sort="text|num|date">  sorts on click,
//   reading each cell's data-v.
export function initLists() {
  document.addEventListener("click", (ev) => {
    const pill = ev.target.closest("[data-list-filter]");
    if (pill) {
      const key = pill.dataset.listFilter, value = pill.dataset.value;
      pill.parentElement.querySelectorAll(`[data-list-filter="${key}"]`).forEach((p) => p.setAttribute("aria-pressed", String(p === pill)));
      document.querySelectorAll("[data-list] > *").forEach((item) => {
        if (key in item.dataset) item.hidden = !!value && item.dataset[key] !== value;
      });
      return;
    }
    const arc = ev.target.closest("[data-arc-filter]");
    if (arc) {
      const value = arc.dataset.arcFilter;
      arc.parentElement.querySelectorAll("[data-arc-filter]").forEach((p) => p.setAttribute("aria-pressed", String(p === arc)));
      document.querySelectorAll("[data-arc]").forEach((el) => { el.hidden = !!value && el.dataset.arc !== value; });
      return;
    }
    const tab = ev.target.closest("[data-tabs] [data-tab]");
    if (tab) {
      tab.parentElement.querySelectorAll("[data-tab]").forEach((t) => {
        const on = t === tab;
        t.setAttribute("aria-pressed", String(on));
        t.setAttribute("aria-selected", String(on));
      });
      document.querySelectorAll("[data-panel]").forEach((p) => { p.hidden = p.dataset.panel !== tab.dataset.tab; });
      return;
    }
    const th = ev.target.closest("[data-sortable] th[data-sort]");
    if (th) sortBy(th);
  });
}

function sortBy(th) {
  const table = th.closest("table");
  const col = [...th.parentElement.children].indexOf(th);
  const dir = th.getAttribute("aria-sort") === "descending" ? "ascending" : "descending";
  table.querySelectorAll("th").forEach((h) => h.removeAttribute("aria-sort"));
  th.setAttribute("aria-sort", dir);
  const kind = th.dataset.sort;
  const val = (tr) => {
    const v = tr.children[col].dataset.v || "";
    return kind === "num" ? parseFloat(v) || 0 : v.toLowerCase();
  };
  const body = table.tBodies[0];
  const rows = [...body.rows].sort((a, b) => {
    const x = val(a), y = val(b);
    const c = x < y ? -1 : x > y ? 1 : 0;
    return dir === "ascending" ? c : -c;
  });
  body.append(...rows);
}
