// The edition-details popover opens under its (i) button. The native popover
// attribute handles open, close, Esc and click-outside; this only positions it.
export function initDetails() {
  const pop = document.getElementById("details");
  const btn = document.querySelector("[data-details-btn]");
  if (!pop || !btn) return;
  pop.addEventListener("toggle", (e) => {
    btn.setAttribute("aria-expanded", String(e.newState === "open"));
    if (e.newState !== "open") return;
    const r = btn.getBoundingClientRect();
    const w = pop.offsetWidth;
    pop.style.top = `${r.bottom + 10}px`;
    pop.style.left = `${Math.max(12, Math.min(innerWidth - w - 12, r.right - w))}px`;
  });
  addEventListener("scroll", () => pop.matches(":popover-open") && pop.hidePopover(), { passive: true });
}
