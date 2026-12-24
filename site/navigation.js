const menu = document.querySelector(".menu");
const nav = document.querySelector("#navigation");
let current = nav.querySelector("[aria-current]");
menu.hidden = false;

function toggleMenu(open) {
  if (menu.getAttribute("aria-expanded") === String(open)) return;
  nav.classList.add("is-moving");
  menu.setAttribute("aria-expanded", String(open));
}

menu.addEventListener("click", () => toggleMenu(menu.getAttribute("aria-expanded") !== "true"));
document.addEventListener("click", (event) => {
  if (!menu.contains(event.target)) toggleMenu(false);
});
document.addEventListener("focusin", (event) => {
  if (event.target !== menu && !nav.contains(event.target)) toggleMenu(false);
});
document.addEventListener("keydown", (event) => {
  if (event.key === "Escape" && menu.getAttribute("aria-expanded") === "true") {
    toggleMenu(false);
    menu.focus();
  }
});

// Slide one underline between links. Keep the current page highlighted throughout.
function indicate(link, animate = true) {
  if (menu.offsetWidth) return;
  nav.classList.toggle("is-moving", animate);
  nav.style.setProperty("--offset", link.offsetLeft + "px");
  nav.style.setProperty("--length", link.offsetWidth);
  nav.classList.add("has-line");
}

for (const link of nav.querySelectorAll("a")) {
  link.addEventListener("pointerenter", () => indicate(link));
  link.addEventListener("focus", () => indicate(link));
}
nav.addEventListener("pointerleave", () => indicate(nav.querySelector(":focus-visible") || current));
nav.addEventListener("focusout", (event) => {
  if (!nav.contains(event.relatedTarget)) indicate(current);
});

// Never animate the initial layout, a breakpoint change or a restored page.
function positionNavigation() {
  nav.classList.remove("is-moving");
  menu.setAttribute("aria-expanded", "false");
  indicate(current, false);
}
new ResizeObserver(positionNavigation).observe(nav);
window.addEventListener("pageshow", positionNavigation);
positionNavigation();

// Single-page guides mark a location instead of a separate page.
if (current.getAttribute("aria-current") === "location") {
  const links = [...nav.querySelectorAll('a[href^="#"]')];
  const sections = links.map(link => document.querySelector(link.hash));
  function trackSection() {
    const header = nav.parentElement.offsetHeight;
    const atEnd = window.scrollY + window.innerHeight >= document.documentElement.scrollHeight - 1;
    const index = sections.findLastIndex(section => section.getBoundingClientRect().top <= header + 4);
    // A short final section cannot scroll all the way to the header.
    const next = atEnd ? links.at(-1) : links[Math.max(0, index)];
    if (current === next) return;
    current.removeAttribute("aria-current");
    current = next;
    current.setAttribute("aria-current", "location");
    indicate(current);
  }
  window.addEventListener("scroll", trackSection, { passive: true });
  new ResizeObserver(trackSection).observe(document.body);
}
