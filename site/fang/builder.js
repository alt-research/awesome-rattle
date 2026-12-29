const { libraries, header } = JSON.parse(document.querySelector("#catalog-data").textContent);
const packages = new Map(libraries.filter(item => item.pin).map(item => [item.name, item]));
const selected = readSelection([...packages.keys()]);
const params = new URLSearchParams(location.search);
const returnStep = params.get("step");
const resume = ["install", "find", "new", "add", "run"].includes(returnStep);
if (resume) document.querySelector(".start-link a").textContent = "Back to quickstart";
const search = document.querySelector("#find");
const category = document.querySelector("#category-filter");
const categories = [...new Set(libraries.map(item => item.category))].sort();
const syncCategory = setupDropdown(category, [["", "All categories"], ...categories.map(name => [name])]);
const matches = document.querySelector("#matches");
const previous = document.querySelector(".previous");
const next = document.querySelector(".next");
const reset = document.querySelector("#reset");
const chosen = document.querySelector("#chosen");
const clear = document.querySelector("#clear-all");
const tabs = [...document.querySelectorAll('[role="tab"]')];
const output = document.querySelector("#output");
const snippet = document.querySelector("#snippet");
const dryRun = document.querySelector("#dry-run");
const share = document.querySelector("#share");
const shareUrl = document.querySelector("#share-url");
const pageSize = 6;
let page = 0;
let format = tabs.find(tab => tab.id === params.get("view"))?.id || "cli";
dryRun.checked = params.get("dry-run") === "1";

function element(tag, text, style) {
  const el = document.createElement(tag);
  if (text) el.textContent = text;
  if (style) el.className = style;
  return el;
}

function packageLink(item) {
  const link = element("a", item.name, "arrow-out");
  link.href = item.details;
  link.title = "View " + item.name + " on Awesome Rattle";
  return link;
}

function proofLabel(item, full = false) {
  const label = element("span", full ? item.proof : item.scope, "scope");
  label.dataset.scope = item.scope;
  label.title = item.proof;
  return label;
}

function markButton(button) {
  const added = selected.has(button.value);
  button.setAttribute("aria-pressed", String(added));
  button.textContent = added ? "Added" : "Add";
  button.setAttribute("aria-label", button.textContent + " " + button.value);
}

function libraryRow(item) {
  const row = element("li");
  const description = element("div");
  const name = element("div", "", "package-name");
  name.append(packageLink(item), proofLabel(item));
  description.append(name, element("p", item.description));
  row.append(description);
  if (item.pin) {
    const button = element("button", "", "line-button choose");
    button.value = item.name;
    button.type = "button";
    markButton(button);
    button.addEventListener("click", () => toggle(item.name));
    row.append(button);
  } else {
    row.append(element("span", "Catalog only", "fine"));
  }
  return row;
}

function renderResults() {
  syncCategory();
  const phrase = normalize(search.value.trim());
  const terms = phrase.split(/\s+/);
  const results = [];
  for (const item of libraries) {
    if (category.value && category.value !== item.category) continue;
    const name = normalize(item.name);
    const text = normalize([item.repo, item.description, item.category, item.proof].join(" "));
    if (!terms.every(term => text.includes(term))) continue;
    const rank = name === phrase || name + "-rattle" === phrase ? 0 :
      name.startsWith(phrase) ? 1 : name.includes(phrase) ? 2 : 3;
    results.push({ item, rank });
  }
  results.sort((a, b) => a.rank - b.rank);
  const start = page * pageSize;
  const rows = results.slice(start, start + pageSize);
  matches.replaceChildren(...rows.map(row => libraryRow(row.item)));
  document.querySelector("#empty").hidden = results.length > 0;
  document.querySelector("#library-count").textContent = results.length > pageSize
    ? `${start + 1}–${start + rows.length} of ${results.length} libraries`
    : `${results.length} ${results.length === 1 ? "library" : "libraries"}`;
  reset.hidden = !phrase && !category.value;
  previous.parentElement.hidden = results.length <= pageSize;
  previous.disabled = page === 0;
  next.disabled = start + pageSize >= results.length;
}

function filter() {
  page = 0;
  renderResults();
}
search.addEventListener("input", filter);
category.addEventListener("change", filter);
reset.addEventListener("click", () => {
  category.value = search.value = "";
  filter();
  search.focus();
});
document.addEventListener("keydown", event => {
  if (event.key === "/" && !event.ctrlKey && !event.metaKey && !event.altKey && event.target !== search) {
    event.preventDefault();
    search.focus();
  }
});
for (const button of [previous, next]) {
  button.addEventListener("click", () => {
    page += button === next ? 1 : -1;
    renderResults();
    if (button.disabled) (button === next ? previous : next).focus({ preventScroll: true });
  });
}

function selectedRow(item) {
  const row = element("li");
  const pin = element("a", item.pin.revision.slice(0, 10), "revision-link");
  pin.href = item.evidence;
  pin.title = "Pinned revision " + item.pin.revision;
  pin.setAttribute("aria-label", `Proof notes for ${item.name} at ${pin.textContent}`);
  const remove = element("button", "", "remove");
  remove.type = "button";
  remove.setAttribute("aria-label", "Remove " + item.name);
  remove.addEventListener("click", () => {
    const index = [...chosen.children].indexOf(row);
    toggle(item.name);
    const buttons = chosen.querySelectorAll("button");
    (buttons[index] || buttons[index - 1] || search).focus();
  });
  const details = element("div");
  details.append(packageLink(item), proofLabel(item, true));
  row.append(details, pin, remove);
  return row;
}

function updatePlan() {
  const url = selectionUrl(location.pathname, selected, dryRun.checked);
  if (format !== "cli") url.searchParams.set("view", format);
  if (resume) url.searchParams.set("step", returnStep);
  url.hash = location.hash;
  if (url.href !== location.href) history.replaceState(null, "", url);
  linkSelection("../quickstart/", selected, dryRun.checked, { hash: resume ? "#" + returnStep : "" });
  document.querySelector("#navigation [aria-current]").href = url.search || "./";
  shareUrl.hidden = true;
  share.querySelector("span").textContent = "Copy link";
  for (const tab of tabs) {
    tab.setAttribute("aria-selected", String(tab.id === format));
    tab.tabIndex = tab.id === format ? 0 : -1;
  }
  dryRun.parentElement.hidden = format !== "cli";
  output.setAttribute("aria-labelledby", format);
  output.dataset.format = format;
  output.querySelector("pre").scrollTop = 0;
  resetCopy();
  if (!selected.size) {
    snippet.textContent = "";
    return;
  }
  const names = [...selected].join(" ");
  const note = document.querySelector("#plan-note");
  if (format === "cli") {
    snippet.textContent = "fang add " + names + (dryRun.checked ? " --dry-run" : "");
    note.textContent = dryRun.checked
      ? "Run in your project to see which files would change. This leaves your files untouched."
      : "Run in your Fang project. Existing pins are kept. Use Dry run to check your local catalog first.";
  } else {
    // Match the CLI's sorted plan independently of the order packages were picked.
    const items = [...selected].map(name => packages.get(name)).sort((a, b) => a.repo < b.repo ? -1 : 1);
    const bazel = [header, ...items.map(item => item.bazel)].join("\n\n") + "\n";
    const pins = Object.fromEntries(items.map(item => [item.repo, item.pin]));
    snippet.textContent = format === "bazel" ? bazel : JSON.stringify({ bazel, packages: pins }, null, 2);
    note.textContent = "Preview from the site catalog. Check your local pins with ";
    note.append(element("code", `fang ${format === "json" ? "--json " : ""}plan ${names}`), ".");
  }
}

function renderSelection(message) {
  for (const counter of document.querySelectorAll("[data-total]")) counter.textContent = selected.size;
  for (const button of matches.querySelectorAll("button")) markButton(button);
  clear.hidden = document.querySelector("#plan").hidden = !selected.size;
  document.querySelector("#unselected").hidden = selected.size > 0;
  chosen.replaceChildren(...[...selected].map(name => selectedRow(packages.get(name))));
  if (message) document.querySelector("#change-status").textContent = `${message} ${selected.size} selected.`;
  updatePlan();
}
function toggle(name) {
  if (!selected.delete(name)) selected.add(name);
  renderSelection(name + (selected.has(name) ? " added." : " removed."));
}

for (const [index, tab] of tabs.entries()) {
  tab.addEventListener("click", () => {
    format = tab.id;
    updatePlan();
  });
  tab.addEventListener("keydown", event => {
    const dest = { ArrowLeft: (index + tabs.length - 1) % tabs.length, ArrowRight: (index + 1) % tabs.length,
      Home: 0, End: tabs.length - 1 }[event.key];
    if (dest === undefined) return;
    event.preventDefault();
    tabs[dest].click();
    tabs[dest].focus();
  });
}
dryRun.addEventListener("change", updatePlan);
clear.addEventListener("click", () => {
  selected.clear();
  renderSelection("Selection cleared.");
  search.focus();
});
document.querySelector("#example").addEventListener("click", () => {
  for (const name of ["serde_json", "adler2", "url"]) if (packages.has(name)) selected.add(name);
  renderSelection("Example loaded.");
  chosen.querySelector("a")?.focus();
});
let shareTimer;
share.addEventListener("click", async () => {
  const label = share.querySelector("span");
  const url = new URL(location.href);
  url.hash = "";
  clearTimeout(shareTimer);
  try {
    await navigator.clipboard.writeText(url.href);
    label.textContent = copyStatus.textContent = "Link copied";
    shareTimer = setTimeout(() => label.textContent = "Copy link", 1800);
  } catch {
    shareUrl.hidden = false;
    shareUrl.value = url.href;
    shareUrl.select();
    copyStatus.textContent = "Link selected. Copy manually.";
  }
});
const resetCopy = addCopy(snippet, "Copy output", output);
// Jump between the mobile columns without storing outdated selections in history.
for (const link of document.querySelectorAll(".jump")) {
  link.addEventListener("click", event => {
    if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
    event.preventDefault();
    const target = document.querySelector(link.hash);
    target.focus({ preventScroll: true });
    target.scrollIntoView();
  });
}
document.querySelector("#builder").hidden = false;
filter();
renderSelection();
