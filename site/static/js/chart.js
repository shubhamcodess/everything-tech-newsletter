// "Enlarge" on a chart: shows the same chart and list in a pop-up (a native <dialog>,
// so Esc, the backdrop and focus all behave). On phones it fills the screen and the
// chart can be scrolled sideways at full size.
export function initCharts() {
  document.querySelectorAll("[data-chart]").forEach((box) => {
    const dlg = box.parentElement.querySelector("[data-chart-dialog]");
    const slot = dlg?.querySelector("[data-chart-slot]");
    if (!dlg || !slot) return;
    box.querySelector("[data-chart-open]")?.addEventListener("click", () => {
      const copy = box.cloneNode(true);
      copy.removeAttribute("data-chart");
      copy.querySelectorAll("[id]").forEach((el) => el.removeAttribute("id"));
      slot.replaceChildren(copy);
      dlg.showModal();
      document.documentElement.classList.add("reading");
    });
    dlg.querySelector("[data-chart-close]")?.addEventListener("click", () => dlg.close());
    dlg.addEventListener("click", (e) => { if (e.target === dlg) dlg.close(); });
    dlg.addEventListener("close", () => document.documentElement.classList.remove("reading"));
  });
}
