function setupDropdown(trigger, options) {
  const compact = matchMedia("(max-width: 32rem)");
  const label = trigger.querySelector(".select-value");
  const menu = document.createElement("div");
  menu.id = trigger.id + "-menu";
  menu.className = "select-menu";
  menu.hidden = true;
  menu.setAttribute("role", "menu");
  const title = trigger.labels[0] || trigger.querySelector(".visually-hidden");
  menu.setAttribute("aria-label", title.textContent);
  trigger.setAttribute("aria-haspopup", "menu");
  trigger.setAttribute("aria-controls", menu.id);
  trigger.setAttribute("aria-expanded", "false");
  trigger.after(menu);

  const items = options.map(([value, text = value, shortText]) => {
    const item = document.createElement("button");
    item.type = "button";
    item.tabIndex = -1;
    item.value = value;
    item.textContent = text;
    item.dataset.label = text;
    if (shortText) item.dataset.short = shortText;
    item.setAttribute("role", "menuitemradio");
    item.setAttribute("aria-checked", "false");
    item.addEventListener("click", () => {
      close();
      if (trigger.value === value) return;
      trigger.value = value;
      trigger.dispatchEvent(new Event("change", { bubbles: true }));
    });
    menu.append(item);
    return item;
  });

  let selected;
  function sync(defaultValue = "") {
    // Show the default without recording it as a choice in the URL.
    const choice = items.find((item) => item.value === trigger.value);
    if (!choice) trigger.value = "";
    const next = choice || items.find((item) => item.value === defaultValue) || items[0];
    if (selected !== next) {
      selected?.setAttribute("aria-checked", "false");
      selected = next;
      selected.setAttribute("aria-checked", "true");
      updateLabel();
    }
    return selected.value;
  }
  function updateLabel() {
    label.textContent = compact.matches && selected.dataset.short ? selected.dataset.short : selected.dataset.label;
  }
  compact.addEventListener("change", updateLabel);

  // Measure on open and resize. Scrolling can move the trigger without resizing it.
  let menuHeight;
  function measureMenu() {
    menu.style.removeProperty("--menu-space");
    menuHeight = menu.offsetHeight;
    placeMenu();
  }

  function placeMenu() {
    const { top, bottom } = trigger.getBoundingClientRect();
    const above = top - document.querySelector(".site-header").getBoundingClientRect().bottom;
    const below = document.documentElement.clientHeight - bottom;
    const upward = below < menuHeight + 12 && above > below;
    menu.classList.toggle("opens-up", upward);
    menu.style.setProperty("--menu-space", ((upward ? above : below) - 12) + "px");

    // A shorter popup can clip keyboard focus. Scroll only the options, not the page.
    const active = document.activeElement;
    if (menu.contains(active) && active.matches(":focus-visible")) {
      const start = active.offsetTop;
      const end = start + active.offsetHeight;
      if (start < menu.scrollTop) menu.scrollTop = start;
      else if (end > menu.scrollTop + menu.clientHeight) menu.scrollTop = end - menu.clientHeight;
    }
  }

  function toggle(open) {
    menu.hidden = !open;
    trigger.setAttribute("aria-expanded", String(open));
    if (open) {
      measureMenu();
      window.addEventListener("scroll", placeMenu);
      menu.scrollTop = selected.offsetTop - (menu.clientHeight - selected.offsetHeight) / 2;
      selected.focus({ preventScroll: true });
    } else {
      window.removeEventListener("scroll", placeMenu);
    }
  }
  function close() {
    toggle(false);
    trigger.focus({ preventScroll: true });
  }
  trigger.addEventListener("click", () => toggle(menu.hidden));
  trigger.addEventListener("keydown", (event) => {
    if (event.key === "ArrowDown" || event.key === "ArrowUp") {
      event.preventDefault();
      toggle(true);
    }
  });
  menu.addEventListener("keydown", (event) => {
    const index = items.indexOf(event.target);
    const count = items.length;
    switch (event.key) {
      case "ArrowDown": items[(index + 1) % count].focus(); break;
      case "ArrowUp": items[(index + count - 1) % count].focus(); break;
      case "Home": items[0].focus(); break;
      case "End": items[count - 1].focus(); break;
      case "Escape": close(); break;
      case "Tab": close(); return;
      default: return;
    }
    event.preventDefault();
  });
  function dismiss(event) {
    if (!menu.hidden && !trigger.parentElement.contains(event.target)) toggle(false);
  }
  document.addEventListener("click", dismiss);
  document.addEventListener("focusin", dismiss);
  window.addEventListener("resize", () => {
    if (menu.hidden) return;
    if (trigger.offsetWidth) measureMenu();
    else toggle(false);
  });
  return sync;
}
