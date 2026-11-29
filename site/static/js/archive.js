// Archive: the calendar and the month lists stay in step.
//  - ‹ › on the calendar steps between the first edition's month and the current one,
//    and opens that month's list (closing the others) and brings it into view.
//  - Opening a month in the list shows that month on the calendar; closing it leaves
//    the calendar where it is.
//  - While scrolling, the calendar follows whichever open month is at the top.
export function initArchive() {
  const cal = document.querySelector("[data-cal]");
  if (!cal) return;
  const months = [...cal.querySelectorAll(".cal-month")];   // newest first
  const lists = [...document.querySelectorAll(".arc-month[data-ym]")];
  const title = cal.querySelector("[data-cal-title]");
  const prev = cal.querySelector('[data-cal-step="1"]'), next = cal.querySelector('[data-cal-step="-1"]');
  const bar = () => parseFloat(getComputedStyle(document.documentElement).getPropertyValue("--appbar-h")) || 53;
  let i = 0, syncing = false;

  const show = (n) => {
    i = Math.max(0, Math.min(months.length - 1, n));
    months.forEach((m, k) => { m.hidden = k !== i; });
    title.textContent = months[i].dataset.label;
    title.href = `#m-${months[i].dataset.ym}`;
    prev.disabled = i === months.length - 1;
    next.disabled = i === 0;
  };
  const showYm = (ym) => { const k = months.findIndex((m) => m.dataset.ym === ym); if (k >= 0) show(k); };
  const openList = (ym) => {
    const d = lists.find((l) => l.dataset.ym === ym);
    if (!d) return;
    syncing = true;
    lists.forEach((l) => { l.open = l === d; });
    const y = d.getBoundingClientRect().top + scrollY - bar() - 16;
    scrollTo({ top: y, behavior: "smooth" });
    setTimeout(() => { syncing = false; }, 700);
  };

  cal.addEventListener("click", (e) => {
    const step = e.target.closest("[data-cal-step]");
    if (step) { show(i + +step.dataset.calStep); openList(months[i].dataset.ym); }
    if (e.target.closest("[data-cal-title]")) { e.preventDefault(); openList(months[i].dataset.ym); }
  });
  lists.forEach((d) => d.addEventListener("toggle", () => { if (d.open && !syncing) showYm(d.dataset.ym); }));

  // scroll: the open month nearest the top of the screen drives the calendar
  let ticking = false;
  addEventListener("scroll", () => {
    if (ticking || syncing) return;
    ticking = true;
    requestAnimationFrame(() => {
      ticking = false;
      const line = bar() + 80;
      let cur = null;
      for (const d of lists) if (d.open && d.getBoundingClientRect().top <= line) cur = d;
      if (cur) showYm(cur.dataset.ym);
    });
  }, { passive: true });

  show(0);
  const m = location.hash.match(/^#m-(\d{4}-\d{2})$/);
  if (m) { showYm(m[1]); openList(m[1]); }
}
