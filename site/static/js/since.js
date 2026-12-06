// "Since your last visit": remembers the last day you opened each desk (localStorage,
// nothing leaves the device) and highlights anything dated after that. Runs once per
// page; the element carrying data-since-visit="<desk>" is the scope, and any descendant
// with data-since="<date>" is a candidate.
export function initSinceVisit() {
  const root = document.querySelector("[data-since-visit]");
  if (!root) return;
  const desk = root.dataset.sinceVisit;
  const storeKey = `et-last-visit-${desk}`;
  let last;
  try { last = localStorage.getItem(storeKey); } catch (e) { last = null; }
  if (last) {
    root.querySelectorAll("[data-since]").forEach((el) => {
      if (el.dataset.since > last) el.classList.add("is-sincevisit");
    });
  }
  try { localStorage.setItem(storeKey, new Date().toISOString().slice(0, 10)); } catch (e) { /* private mode */ }
}
