// Sticky jump-to-section pill strip (Models, GitHub, Stats, Security): the pill for
// the section on screen lights up, and the whole strip hides on scroll down, returns
// on scroll up, so it doesn't eat the screen on phones.
export function initJumpNav() {
  const nav = document.querySelector("[data-jumpnav]");
  if (!nav) return;
  const pills = [...nav.querySelectorAll("[data-jump]")];
  const sections = pills.map((p) => document.getElementById(p.dataset.jump)).filter(Boolean);
  if (!sections.length) return;

  const setActive = (id) => {
    pills.forEach((p) => p.setAttribute("aria-current", String(p.dataset.jump === id)));
  };
  const io = new IntersectionObserver((entries) => {
    const visible = entries.filter((e) => e.isIntersecting);
    if (visible.length) setActive(visible.sort((a, b) => a.boundingClientRect.top - b.boundingClientRect.top)[0].target.id);
  }, { rootMargin: "-40% 0px -50% 0px", threshold: 0 });
  sections.forEach((s) => io.observe(s));
  setActive(sections[0].id);

  let lastY = scrollY, ticking = false;
  const onScroll = () => {
    ticking = false;
    const y = scrollY;
    if (y > lastY + 4 && y > 80) nav.classList.add("is-hidden");
    else if (y < lastY - 4 || y <= 80) nav.classList.remove("is-hidden");
    lastY = y;
  };
  addEventListener("scroll", () => { if (!ticking) { ticking = true; requestAnimationFrame(onScroll); } }, { passive: true });

  nav.addEventListener("click", (e) => {
    const a = e.target.closest("[data-jump]");
    if (!a) return;
    const target = document.getElementById(a.dataset.jump);
    if (!target) return;
    e.preventDefault();
    const top = target.getBoundingClientRect().top + scrollY - (parseFloat(getComputedStyle(document.documentElement).getPropertyValue("--appbar-h")) || 53) - nav.offsetHeight - 10;
    scrollTo({ top, behavior: "smooth" });
  });
}
