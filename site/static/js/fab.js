// Floating back-to-top button, shown once the reader is a screen down.
export function initToTop() {
  const btn = document.querySelector("[data-to-top]");
  if (!btn) return;
  const onScroll = () => btn.classList.toggle("on", scrollY > 600);
  addEventListener("scroll", onScroll, { passive: true });
  onScroll();
  btn.addEventListener("click", () => scrollTo({ top: 0, behavior: "smooth" }));
}
