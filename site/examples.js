const controls = document.querySelector("#example-search");
const query = document.querySelector("#example-query");
const resultCount = document.querySelector("#example-status");
const reset = document.querySelector("#reset");
const list = document.querySelector(".resources");

function normalize(value) {
  return value.toLowerCase().replaceAll("_", "-");
}

const examples = [...list.children].map((row) => ({
  row, text: normalize([...row.children].map((part) => part.textContent).join(" ")),
}));

function filterExamples() {
  const value = query.value.trim();
  const terms = normalize(value).split(/\s+/).filter(Boolean);
  let count = 0;
  for (const { row, text } of examples) {
    row.hidden = !terms.every((term) => text.includes(term));
    if (!row.hidden) count++;
  }
  list.hidden = count === 0;
  reset.hidden = !query.value;
  resultCount.textContent = count ? `${count} of ${examples.length} examples` : "No examples match.";

  const url = new URL(location.href);
  if (value) url.searchParams.set("q", value);
  else url.searchParams.delete("q");
  if (url.href !== location.href) history.replaceState(null, "", url);
}

function restoreSearch() {
  query.value = new URLSearchParams(location.search).get("q") || "";
  filterExamples();
}

// When editing the pinned search, bring the first match back into view.
function updateResults() {
  const reading = list.parentElement;
  const pinned = controls.getBoundingClientRect().top > reading.getBoundingClientRect().top;
  filterExamples();
  if (pinned) reading.scrollIntoView();
}

query.addEventListener("input", updateResults);
query.addEventListener("keydown", (event) => {
  if (event.key === "Enter" && !event.isComposing && matchMedia("(pointer: coarse)").matches) {
    query.blur();
  }
});
reset.addEventListener("click", () => {
  query.value = "";
  updateResults();
  query.focus();
});
document.addEventListener("keydown", (event) => {
  if (event.key !== "/" || event.ctrlKey || event.metaKey || event.altKey ||
      event.target.matches("input, select, textarea, [contenteditable]")) return;
  event.preventDefault();
  query.focus();
});
window.addEventListener("popstate", restoreSearch);
restoreSearch();
controls.hidden = false;
