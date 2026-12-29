// Carry only catalog filters between neighbors. Consume the fragment on arrival
// so copied detail URLs stay clean and a reload keeps the same return link.
const backToLibraries = document.querySelector("#back-to-libraries");
if (backToLibraries) {
  const index = new URL(backToLibraries.href);
  const previous = document.referrer && new URL(document.referrer);
  const prefix = "#results?";
  let search = history.state?.catalogSearch;
  if (location.hash.startsWith(prefix)) {
    search = location.hash.slice(prefix.length);
    history.replaceState({ ...history.state, catalogSearch: search }, "", location.pathname + location.search);
  } else if (previous && previous.origin === index.origin && previous.pathname === index.pathname) {
    search = previous.search;
  }
  const params = new URLSearchParams(search);
  for (const key of ["q", "category", "proof", "order", "page"]) {
    if (params.has(key)) index.searchParams.set(key, params.get(key));
  }
  if (index.search) {
    backToLibraries.href = index.href;
    backToLibraries.textContent = "Back to results";
    for (const link of document.querySelectorAll(".category-browser a")) {
      link.hash = prefix + index.searchParams;
    }
  }
}

const copyStatus = document.createElement("p");
copyStatus.className = "visually-hidden";
copyStatus.setAttribute("role", "status");
document.body.append(copyStatus);

// The static catalog links to the command on the detail page. Enhance it in place.
function copyButton(target, label, inline = false) {
  const button = document.createElement("button");
  button.type = "button";
  button.className = label ? "copy-command" : "copy-value";
  button.innerHTML = `<svg width="16" height="16" viewBox="0 0 24 24" aria-hidden="true">
    <g><rect x="8" y="8" width="13" height="13" rx="2"/>
    <path d="M15 5V4a1 1 0 0 0-1-1H4a1 1 0 0 0-1 1v10a1 1 0 0 0 1 1h1"/></g>
    <path class="check" d="m4 12 5 5L20 6"/>
  </svg>`;
  const text = document.createElement("span");
  if (label) button.append(text);
  let timer;
  const value = () => inline ? target.dataset.command : target.textContent;
  function reset() {
    clearTimeout(timer);
    button.classList.remove("copied");
    text.textContent = label || "";
    const subject = label ? value() : target.parentElement.previousElementSibling.textContent;
    button.title = "Copy " + subject;
    button.setAttribute("aria-label", button.title);
  }
  reset();
  if (inline) target.replaceWith(button);
  else target.after(button);
  button.addEventListener("click", async () => {
    const content = value();
    reset();
    copyStatus.textContent = "";
    try {
      await navigator.clipboard.writeText(content);
      copyStatus.textContent = "Copied " + content;
      text.textContent = "Copied";
      button.classList.add("copied");
    } catch {
      const code = inline ? document.createElement("code") : target;
      if (inline) {
        code.textContent = content;
        button.replaceWith(code);
      }
      code.classList.add("manual-copy");
      window.getSelection().selectAllChildren(code);
      copyStatus.textContent = "Text selected. Copy manually.";
      text.textContent = "Selected";
    }
    timer = setTimeout(reset, 1500);
  });
  return reset;
}

for (const link of document.querySelectorAll("[data-command]")) copyButton(link, "fang add", true);
for (const code of document.querySelectorAll(".pin code, .declarations code")) {
  if (code.closest(".revision")) code.title = code.textContent;
  copyButton(code);
}
const command = document.querySelector(".fang-command code");
if (command) {
  const reset = copyButton(command, "Copy");
  const preview = document.querySelector("#dry-run");
  if (preview) {
    const addCommand = command.textContent;
    preview.parentElement.hidden = false;
    function syncPreview() {
      command.textContent = addCommand + (preview.checked ? " --dry-run" : "");
      for (const link of document.querySelectorAll(".fang-links a")) {
        const url = new URL(link.href);
        if (preview.checked) url.searchParams.set("dry-run", "1");
        else url.searchParams.delete("dry-run");
        link.href = url.href;
      }
      reset();
    }
    preview.addEventListener("change", syncPreview);
    // Back navigation can restore a checked box after the initial scripts run.
    window.addEventListener("pageshow", syncPreview);
  }
}
