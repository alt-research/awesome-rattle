// Keep the HTML examples as the single source for search, counts and copying.
const groups = [...document.querySelectorAll(".library-group")].map(section => ({
  section,
  name: section.querySelector("h3").textContent,
  rows: [...section.querySelectorAll("dl > div")],
}));
const search = document.querySelector(".search input");
const categories = document.querySelector("#groups");
const select = document.querySelector("#task-filter");
const results = document.querySelector("#results");
const empty = document.querySelector("#empty");
const commandIndex = document.querySelector("#commands");
const controls = document.querySelector("#catalog-controls");

function filter(event) {
  syncTaskFilter();
  const terms = search.value.trim().toLowerCase().split(/\s+/);
  let count = 0;
  for (const { section, name, rows } of groups) {
    let matches = 0;
    for (const row of rows) {
      const text = [name, row.querySelector("dt").textContent, row.querySelector("dd").textContent].join(" ").toLowerCase();
      row.hidden = !terms.every(term => text.includes(term));
      if (!row.hidden) matches++;
    }
    section.hidden = !matches || (select.value !== "" && name !== select.value);
    if (!section.hidden) count += matches;
  }
  for (const button of categories.children) {
    button.setAttribute("aria-pressed", String(button.value === select.value));
  }
  empty.hidden = count !== 0;
  results.textContent = count === 1 ? "1 command" : count + " commands";
  if (event && commandIndex.getBoundingClientRect().top < document.querySelector(".site-header").offsetHeight) {
    commandIndex.scrollIntoView();
  }
}

function addFilter(label, value, count) {
  const button = document.createElement("button");
  button.type = "button";
  button.value = value;
  const total = document.createElement("span");
  total.className = "count";
  total.textContent = count;
  button.append(label, total);
  button.addEventListener("click", event => {
    select.value = value;
    filter(event);
  });
  categories.append(button);
}

addFilter("All commands", "", groups.reduce((sum, group) => sum + group.rows.length, 0));
for (const { name, rows } of groups) addFilter(name, name, rows.length);
const syncTaskFilter = setupDropdown(select, [...categories.children].map(button => [
  button.value, button.firstChild.textContent,
]));
controls.hidden = categories.hidden = false;
search.addEventListener("input", filter);
select.addEventListener("change", filter);
empty.querySelector("button").addEventListener("click", event => {
  search.value = select.value = "";
  filter(event);
  search.focus();
});
document.addEventListener("keydown", event => {
  if (event.key !== "/" || event.metaKey || event.ctrlKey || event.altKey ||
      event.target.matches("input, select, textarea, [contenteditable]")) return;
  event.preventDefault();
  commandIndex.scrollIntoView();
  search.focus({ preventScroll: true });
});
filter();

const copyStatus = document.querySelector("#copy-status");
const template = document.querySelector("#copy");
for (const code of document.querySelectorAll("#install-command, dt code")) {
  const button = template.content.firstElementChild.cloneNode(true);
  const label = code.id ? "Copy install command" : "Copy " + code.textContent;
  button.setAttribute("aria-label", label);
  let timer;
  button.addEventListener("click", async () => {
    clearTimeout(timer);
    button.classList.remove("copied");
    delete button.dataset.error;
    copyStatus.textContent = "";
    try {
      await navigator.clipboard.writeText(code.textContent);
      button.classList.add("copied");
      copyStatus.textContent = "Copied " + code.textContent;
      timer = setTimeout(() => button.classList.remove("copied"), 1000);
    } catch {
      window.getSelection().selectAllChildren(code);
      button.dataset.error = "Text selected. Copy manually.";
      copyStatus.textContent = button.dataset.error + " " + code.textContent;
      timer = setTimeout(() => { delete button.dataset.error; }, 3000);
    }
  });
  code.parentElement.append(button);
}
