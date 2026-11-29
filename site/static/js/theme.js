// Day / night toggle. The choice is remembered; until then the system setting wins.
const KEY = "et-theme";

const current = () =>
  document.documentElement.dataset.theme ||
  (matchMedia("(prefers-color-scheme: light)").matches ? "light" : "dark");

function label(btn) {
  btn.setAttribute("aria-label", current() === "dark" ? "Switch to light theme" : "Switch to dark theme");
}

function toggle() {
  const next = current() === "dark" ? "light" : "dark";
  document.documentElement.dataset.theme = next;
  try { localStorage.setItem(KEY, next); } catch (e) {}
  document.querySelectorAll("[data-theme-toggle]").forEach(label);
}

export function initTheme() {
  document.querySelectorAll("[data-theme-toggle]").forEach((btn) => {
    label(btn);
    btn.addEventListener("click", toggle);
  });
  document.addEventListener("keydown", (e) => {
    if (e.key === "t" && !e.metaKey && !e.ctrlKey && !e.altKey && !/INPUT|TEXTAREA|SELECT/.test(e.target.tagName)) toggle();
  });
}
