// Sticky app bar: a soft shadow once the page scrolls, reading progress along its
// bottom edge, and on the front page the wordmark fades in once the masthead has
// scrolled away. The bar's height never changes, so nothing under it shifts; it
// publishes that height as --appbar-h for the sticky filter bar.
export function initAppBar() {
  const bar = document.querySelector("[data-appbar]");
  if (!bar) return;
  const progress = bar.querySelector("[data-progress]");
  const root = document.documentElement;

  const publishHeight = () => root.style.setProperty("--appbar-h", bar.offsetHeight + "px");
  publishHeight();
  addEventListener("resize", publishHeight, { passive: true });

  let ticking = false;
  const update = () => {
    ticking = false;
    const y = scrollY;
    bar.classList.toggle("is-scrolled", y > 8);
    if (progress) {
      const max = root.scrollHeight - innerHeight;
      progress.style.transform = `scaleX(${max > 0 ? Math.min(1, y / max) : 0})`;
    }
  };
  addEventListener("scroll", () => {
    bar.classList.toggle("is-scrolled", scrollY > 8);   // hides the Live Wire; cheap, so right away
    if (!ticking) { ticking = true; requestAnimationFrame(update); }
  }, { passive: true });
  update();

  const plate = document.querySelector("[data-nameplate] .mh-name");
  if (plate && bar.hasAttribute("data-has-nameplate")) {
    new IntersectionObserver(([e]) => bar.classList.toggle("show-name", !e.isIntersecting),
      { rootMargin: `-${bar.offsetHeight}px 0px 0px 0px` }).observe(plate);
  }

  // the chip goes home; on the home page it scrolls back to the top instead
  const logo = bar.querySelector("[data-logo]");
  logo?.addEventListener("click", (e) => {
    if (new URL(logo.href).pathname === location.pathname) {
      e.preventDefault();
      scrollTo({ top: 0, behavior: "smooth" });
    }
  });

  // "?" opens the shortcuts list
  const keys = document.getElementById("keys");
  document.addEventListener("keydown", (e) => {
    if (e.key === "?" && keys && !/INPUT|TEXTAREA|SELECT/.test(e.target.tagName) && !document.querySelector("dialog[open]")) {
      keys.togglePopover();
      e.preventDefault();
    }
  });
}
