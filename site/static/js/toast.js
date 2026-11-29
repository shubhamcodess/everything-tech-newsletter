// A one-line confirmation ("link copied"). It is a manual popover, so it lands in the
// top layer and shows above the reading panel and its backdrop.
export function toast(msg) {
  const el = document.getElementById("toast");
  if (!el) return;
  el.textContent = msg;
  try { el.hidePopover(); el.showPopover(); } catch (e) {}
  el.classList.add("on");
  clearTimeout(toast.t);
  toast.t = setTimeout(() => { el.classList.remove("on"); try { el.hidePopover(); } catch (e) {} }, 1800);
}

// Copy text and confirm with a toast. Uses the async clipboard where allowed, and a
// hidden textarea otherwise (older browsers, http, some in-app browsers).
export async function copyText(text, done = "link copied") {
  try {
    await navigator.clipboard.writeText(text);
    toast(done);
    return;
  } catch (e) { /* fall through */ }
  const ta = Object.assign(document.createElement("textarea"), { value: text, readOnly: true });
  ta.style.cssText = "position:fixed;top:0;left:0;opacity:0;pointer-events:none";
  (document.querySelector("dialog[open]") || document.body).appendChild(ta);
  ta.select();
  let ok = false;
  try { ok = document.execCommand("copy"); } catch (e) {}
  ta.remove();
  toast(ok ? done : "couldn't copy: the link is in the address bar");
}
