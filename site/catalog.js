// Keep bookmarks from the former single-page catalog working.
function followLegacyLink() {
  const routes = new Map([
    ["#start-here", "start/"],
    ["#tools", "tools/"],
    ["#examples-and-applications", "examples/"],
    ["#proof-coverage", "proofs/"],
    ["#contributing", "contribute/"],
    ["#license", "contribute/#license"],
  ]);
  const target = location.hash.startsWith("#proof-") && location.hash !== "#proof-coverage"
    ? "proofs/" + location.hash : routes.get(location.hash);
  if (target) location.replace("./" + target);
}
followLegacyLink();
window.addEventListener("hashchange", followLegacyLink);

const PAGE_SIZE = 20;
const pagers = document.querySelectorAll(".pagination");
const catalog = document.querySelector("#libraries");
const toolbar = document.querySelector("#catalog-controls");
const query = document.querySelector("#library-query");
const proof = document.querySelector("#proof-filter");
const category = document.querySelector("#category-filter");
const order = document.querySelector("#order");
const resultCount = document.querySelector("#library-status");
const reset = document.querySelector("#reset");
const links = [...document.querySelectorAll("#category-links a")];
const scopes = [...document.querySelectorAll(".proof-filters button")];
const list = document.querySelector("#library-list");

// Match Fang's spelling aliases and rank exact names, prefixes, then other name matches.
function normalize(value) {
  return value.toLowerCase().replaceAll("_", "-");
}

function rankMatches(matches, terms) {
  const phrase = terms.join(" ");
  const scores = new Map();
  for (const entry of matches) {
    const name = entry.normalized;
    const hits = terms.filter((term) => name.includes(term)).length;
    const exact = phrase === name || phrase === name.replace(/-rattle$/, "");
    const prefix = name.startsWith(phrase);
    scores.set(entry, exact ? terms.length + 2 : prefix ? terms.length + 1 : hits);
  }
  matches.sort((a, b) => scores.get(b) - scores.get(a));
}

const groups = [...list.querySelectorAll(".library-group")].map((section) => {
  const heading = section.querySelector("h3");
  return {
    section, name: heading.textContent, id: heading.id,
    body: section.querySelector("tbody"), note: section.querySelector("p"),
  };
});
const entries = groups.flatMap((group) => [...group.body.rows].map((row) => {
  const name = row.querySelector(".library-name").textContent;
  const scope = row.dataset.proof;
  const label = row.querySelector(".scope").title;
  const pinnable = Boolean(row.querySelector("[data-command]"));
  const text = normalize([name, group.name, scope, label, row.cells[1].textContent].join(" "));
  const source = document.createElement("small");
  source.textContent = group.name;
  row.querySelector(".library-actions").before(source);
  return { row, group, name, normalized: normalize(name), scope, text, pinnable };
}));

const compact = matchMedia("(max-width: 32rem)");
const filterToggle = document.querySelector("#filter-toggle");
const filterCount = document.querySelector("#filter-count");
filterToggle.addEventListener("click", () => {
  const open = filterToggle.getAttribute("aria-expanded") === "true";
  filterToggle.setAttribute("aria-expanded", String(!open));
});
toolbar.addEventListener("keydown", (event) => {
  // An open dropdown handles the first Escape. Leave native search clearing alone.
  if (event.key !== "Escape" || event.defaultPrevented || event.target === query ||
      !compact.matches || filterToggle.getAttribute("aria-expanded") !== "true") return;
  filterToggle.setAttribute("aria-expanded", "false");
  filterToggle.focus({ preventScroll: true });
});

const categoryIds = links.map((link, index) => index ? link.hash.slice(1) : "");
const syncCategory = setupDropdown(category, links.map((link, index) => [
  categoryIds[index], link.firstChild.textContent,
]));
const syncProof = setupDropdown(proof, [["", "All scopes"], ...scopes.map((button) => [button.value])]);
const syncOrder = setupDropdown(order, [
  ["category", "By category"],
  ["relevance", "Best match"],
  ["proof", "By proof scope", "By proof"],
  ["name", "By name"],
]);
const controls = { q: query, category, proof, order };

// Keep counts in the open menus only. The closed buttons show just the filter names.
function menuCounts(trigger) {
  const menu = document.getElementById(trigger.getAttribute("aria-controls"));
  return [...menu.children].map((item) => {
    const count = document.createElement("span");
    count.className = "count";
    item.append(count);
    return { value: item.value, count };
  });
}
const categoryCounts = menuCounts(category);
const proofCounts = menuCounts(proof);

function restoreView() {
  const params = new URLSearchParams(location.search);
  for (const [key, field] of Object.entries(controls)) {
    field.value = params.get(key) || "";
  }
  // A bookmarked category can start beyond the first page of the full catalog.
  const target = groups.find((group) => location.hash === "#" + group.id);
  if (target) category.value = target.id;
  const page = Number(params.get("page"));
  filterLibraries(Number.isInteger(page) && page > 0 ? page : 1);
}

function catalogUrl(page) {
  const url = new URL(location.href);
  for (const [key, field] of Object.entries(controls)) {
    if (!field.value) url.searchParams.delete(key);
    else url.searchParams.set(key, field.value);
  }
  if (page > 1) url.searchParams.set("page", page);
  else url.searchParams.delete("page");
  return url;
}

function renderPagination(page, pageCount) {
  for (const pager of pagers) {
    pager.hidden = pageCount <= 1;
    pager.replaceChildren();
    if (pager.hidden) continue;

    function addLink(number, label, direction) {
      const active = number === page;
      const disabled = number < 1 || number > pageCount;
      const item = document.createElement(active || disabled ? "span" : "a");
      if (direction) item.className = `page-arrow ${direction}`;
      else item.textContent = number;
      item.setAttribute("aria-label", label);
      if (active) item.setAttribute("aria-current", "page");
      else if (disabled) {
        item.setAttribute("role", "link");
        item.setAttribute("aria-disabled", "true");
      } else {
        const url = catalogUrl(number);
        url.hash = "libraries";
        item.href = url;
      }
      pager.append(item);
    }

    addLink(page - 1, "Previous page", "previous");
    const first = Math.max(1, Math.min(page - 2, pageCount - 4));
    for (let n = first; n <= Math.min(first + 4, pageCount); n++) {
      addLink(n, `Page ${n}`);
    }
    addLink(page + 1, "Next page", "next");
  }
}

for (const pager of pagers) {
  pager.addEventListener("click", (event) => {
    const link = event.target.closest("a");
    if (!link || event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
    event.preventDefault();
    history.pushState(null, "", link.href);
    restoreView();
    catalog.scrollIntoView();
    document.querySelector(".results").focus({ preventScroll: true });
  });
}
window.addEventListener("popstate", restoreView);

// Move the existing rows so links, explanations and proof labels stay identical in every order.
const alphabetical = [...entries].sort((a, b) => a.name.localeCompare(b.name, "en"));
// Sort the complete result set before slicing it into pages.
const orders = {
  category: entries,
  relevance: entries,
  name: alphabetical,
  proof: scopes.flatMap((button) => alphabetical.filter((entry) => entry.scope === button.value)),
};
const sortedList = document.createElement("div");
sortedList.className = "sorted";
list.after(sortedList);

function addGroup(title, rows, definition) {
  if (!rows.length) return;
  const section = document.createElement("section");
  section.className = "library-group";
  const heading = document.createElement("h3");
  heading.textContent = title;
  const table = list.querySelector("table").cloneNode(false);
  table.removeAttribute("aria-labelledby");
  table.setAttribute("aria-label", title);
  table.append(list.querySelector("colgroup").cloneNode(true), list.querySelector("thead").cloneNode(true));
  table.createTBody().append(...rows.map((entry) => entry.row));
  section.append(heading);
  if (definition) {
    const description = document.createElement("p");
    description.textContent = definition;
    section.append(description);
  }
  for (const group of groups) {
    if (!group.note || !rows.some((entry) => entry.group === group)) continue;
    const note = document.createElement("details");
    const summary = document.createElement("summary");
    summary.textContent = `Note on ${group.name.toLowerCase()}`;
    note.append(summary, group.note.cloneNode(true));
    section.append(note);
  }
  section.append(table);
  sortedList.append(section);
}

function renderGroups(matches, sortOrder) {
  const wasSorted = list.hidden;
  const byCategory = sortOrder === "category" || (sortOrder === "relevance" && !query.value.trim());
  list.hidden = !byCategory;
  sortedList.hidden = byCategory;
  if (byCategory) {
    if (wasSorted) {
      for (const entry of entries) entry.group.body.append(entry.row);
      sortedList.replaceChildren();
    }
    for (const group of groups) {
      group.section.hidden = !matches.some((entry) => entry.group === group);
    }
    return;
  }

  sortedList.replaceChildren();
  if (sortOrder === "relevance") {
    addGroup("Search results", matches);
  } else if (sortOrder === "name") {
    addGroup("Libraries A–Z", matches);
  } else {
    for (const button of scopes) {
      const title = button.querySelector(".scope").title;
      addGroup(title, matches.filter((entry) => entry.scope === button.value), button.dataset.definition);
    }
  }
}

function filterLibraries(requestedPage = 1) {
  syncCategory();
  syncProof();
  const terms = normalize(query.value).split(/\s+/).filter(Boolean);
  const sortOrder = syncOrder(terms.length ? "relevance" : "category");
  const catalogOnly = terms.join(" ") === "catalog only";
  const categoryTotals = new Map();
  const proofTotals = new Map();
  function increment(totals, value) {
    // The empty value clears this filter while retaining the other one.
    totals.set("", (totals.get("") || 0) + 1);
    totals.set(value, (totals.get(value) || 0) + 1);
  }
  const matches = orders[sortOrder].filter((entry) => {
    const textMatch = catalogOnly ? !entry.pinnable : terms.every((term) =>
      term === "fang" ? entry.pinnable : entry.text.includes(term));
    const scopeMatch = !proof.value || proof.value === entry.scope;
    const categoryMatch = !category.value || category.value === entry.group.id;
    // Each filter shows how many results that choice would give with the other filters.
    if (textMatch && scopeMatch) increment(categoryTotals, entry.group.id);
    if (textMatch && categoryMatch) increment(proofTotals, entry.scope);
    return textMatch && scopeMatch && categoryMatch;
  });
  if (terms.length && sortOrder === "relevance") rankMatches(matches, terms);

  links.forEach((link, index) => {
    const id = categoryIds[index];
    link.setAttribute("aria-current", String(id === category.value));
    link.querySelector("span").textContent = categoryTotals.get(id) || 0;
  });
  for (const button of scopes) {
    button.setAttribute("aria-pressed", String(button.value === proof.value));
    button.querySelector(".count").textContent = proofTotals.get(button.value) || 0;
  }
  for (const { value, count } of categoryCounts) count.textContent = categoryTotals.get(value) || 0;
  for (const { value, count } of proofCounts) count.textContent = proofTotals.get(value) || 0;
  const total = matches.length;
  const pageCount = Math.max(1, Math.ceil(total / PAGE_SIZE));
  const page = Math.min(requestedPage, pageCount);
  const start = (page - 1) * PAGE_SIZE;
  const visible = matches.slice(start, start + PAGE_SIZE);
  for (const entry of entries) entry.row.hidden = !visible.includes(entry);
  renderGroups(visible, sortOrder);
  renderPagination(page, pageCount);
  resultCount.textContent = pageCount > 1
    ? `${start + 1}–${start + visible.length} of ${total} libraries`
    : `${total} of ${entries.length} libraries`;
  const activeFilters = [category.value, proof.value].filter(Boolean).length;
  filterCount.textContent = activeFilters ? ` (${activeFilters})` : "";
  reset.hidden = !terms.length && !activeFilters;
  document.querySelector("#empty").hidden = total > 0;

  const url = catalogUrl(page);
  if (groups.some((group) => url.hash === "#" + group.id)) url.hash = "libraries";
  if (url.href !== location.href) history.replaceState(null, "", url);
}

function update() {
  filterLibraries();
  if (catalog.getBoundingClientRect().top < document.querySelector("header").offsetHeight) {
    catalog.scrollIntoView();
  }
}

links.forEach((link, index) => link.addEventListener("click", (event) => {
  if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
  event.preventDefault();
  category.value = categoryIds[index];
  update();
}));
for (const stack of document.querySelectorAll(".stacks a")) {
  stack.addEventListener("click", (event) => {
    if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
    event.preventDefault();
    query.value = proof.value = "";
    category.value = stack.hash.slice(1);
    update();
    catalog.scrollIntoView();
    catalog.focus({ preventScroll: true });
  });
}
for (const button of scopes) {
  button.addEventListener("click", () => {
    proof.value = proof.value === button.value ? "" : button.value;
    update();
  });
}
query.addEventListener("input", update);
query.addEventListener("keydown", (event) => {
  if (event.key === "Enter" && !event.isComposing && matchMedia("(pointer: coarse)").matches) {
    query.blur();
    catalog.scrollIntoView();
  }
});
for (const trigger of [category, proof, order]) trigger.addEventListener("change", update);
reset.addEventListener("click", () => {
  category.value = proof.value = query.value = "";
  update();
  query.focus({ preventScroll: true });
});

document.addEventListener("keydown", (event) => {
  if (event.key !== "/" || event.ctrlKey || event.metaKey || event.altKey ||
      event.target.matches("input, select, textarea, [contenteditable]")) return;
  event.preventDefault();
  catalog.scrollIntoView();
  query.focus({ preventScroll: true });
});

const placeholder = query.placeholder;
function updatePlaceholder() {
  query.placeholder = compact.matches ? "Search libraries" : placeholder;
}
compact.addEventListener("change", updatePlaceholder);
updatePlaceholder();

// The browser can leave keyboard focus behind the sticky filter bar.
catalog.addEventListener("focusin", (event) => {
  const target = event.target;
  if (!target.matches(":focus-visible") || !target.closest(".library-group")) return;
  // Leave room for the focus outline. The toolbar height changes as filters wrap.
  const gap = target.getBoundingClientRect().top - toolbar.getBoundingClientRect().bottom;
  if (gap < 6) window.scrollBy(0, gap - 10);
});

restoreView();
toolbar.hidden = false;
document.querySelector(".proof-filters").hidden = false;
catalog.classList.add("interactive");
