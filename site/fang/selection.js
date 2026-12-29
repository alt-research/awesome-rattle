// Accept CLI aliases, but only emit package names from the checked-in index.
function normalize(value) {
  return value.toLowerCase().replaceAll("_", "-");
}

function readSelection(available) {
  const names = new Map(available.map(name => [normalize(name), name]));
  const requested = new URLSearchParams(location.search).getAll("libs").flatMap(list => list.split(","));
  const selected = new Set();
  const skipped = [];
  for (const original of requested) {
    const value = original.trim();
    if (!value) continue;
    const name = names.get(normalize(value).replace(/-rattle$/, ""));
    if (name) selected.add(name);
    else skipped.push(value);
  }
  const warning = document.querySelector("#selection-warning");
  warning.hidden = !skipped.length;
  warning.textContent = skipped.length ? "No catalog pin for " + skipped.join(", ") + ". Excluded from the selection." : "";
  return selected;
}

function selectionUrl(path, selected, dryRun) {
  const url = new URL(path, location.href);
  if (selected.size) url.searchParams.set("libs", [...selected].join(","));
  if (dryRun) url.searchParams.set("dry-run", "1");
  return url;
}

function linkSelection(path, selected, dryRun, { hash = "", step = "" } = {}) {
  const url = selectionUrl(path, selected, dryRun);
  if (step) url.searchParams.set("step", step);
  for (const link of document.querySelectorAll(`a[href^="${path}"]`)) {
    link.setAttribute("href", path + url.search + hash);
  }
}
