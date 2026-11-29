// Website preview on the curator link: the site loads into the card only on the
// first hover or focus, so nobody else's page is fetched until someone asks.
export function initPreview() {
  document.querySelectorAll("[data-preview]").forEach((wrap) => {
    const load = () => {
      const slot = wrap.querySelector("[data-lp-frame]");
      if (!slot || slot.firstChild) return;
      const f = document.createElement("iframe");
      f.src = wrap.dataset.preview;
      f.title = "Website preview";
      f.tabIndex = -1;
      f.setAttribute("sandbox", "allow-scripts allow-same-origin");
      f.setAttribute("referrerpolicy", "no-referrer");
      slot.appendChild(f);
    };
    wrap.addEventListener("mouseenter", load, { once: true });
    wrap.addEventListener("focusin", load, { once: true });
  });
}
