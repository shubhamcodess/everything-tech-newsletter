// Sections menu (Models, GitHub, Security, Stats): a floating button above
// back-to-top that shows once the reader has scrolled down and paused, and opens
// the page's sections as a native popover. The section on screen is marked.
export function initJumpNav() {
  const menu = document.querySelector("[data-jumpnav]");
  const btn = document.querySelector("[data-jumpnav-btn]");
  if (!menu || !btn) return;
  const links = [...menu.querySelectorAll("[data-jump]")];
  const sections = links.map((a) => document.getElementById(a.dataset.jump)).filter(Boolean);
  if (!sections.length) return;

  const mark = () => {
    const line = innerHeight * 0.35;
    let cur = sections[0];
    for (const s of sections) if (s.getBoundingClientRect().top <= line) cur = s;
    links.forEach((a) => a.setAttribute("aria-current", String(a.dataset.jump === cur.id)));
  };

  // show after scrolling stops (and only past the first screen); hide while scrolling
  let idle;
  addEventListener("scroll", () => {
    if (!menu.matches(":popover-open")) btn.classList.remove("on");
    clearTimeout(idle);
    idle = setTimeout(() => { btn.classList.toggle("on", scrollY > innerHeight * 0.6); mark(); }, 220);
  }, { passive: true });

  menu.addEventListener("toggle", (e) => { if (e.newState === "open") mark(); });
  menu.addEventListener("click", (e) => {
    const a = e.target.closest("[data-jump]");
    const target = a && document.getElementById(a.dataset.jump);
    if (!target) return;
    e.preventDefault();
    menu.hidePopover();
    const bar = parseFloat(getComputedStyle(document.documentElement).getPropertyValue("--appbar-h")) || 53;
    scrollTo({ top: target.getBoundingClientRect().top + scrollY - bar - 14, behavior: "smooth" });
  });
}
