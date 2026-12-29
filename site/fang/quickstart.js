const packages = JSON.parse(document.querySelector("#package-names").textContent);
const selected = readSelection(Object.keys(packages));
const write = document.querySelector("#write-command");
write.open = new URLSearchParams(location.search).get("dry-run") !== "1";
if (selected.size) {
  document.querySelector("#example-title").textContent = "Your selection";
} else {
  selected.add("adler2");
}
const selection = document.querySelector("#guide-selection");
selection.replaceChildren();
for (const name of selected) {
  const link = document.createElement("a");
  link.className = "arrow-out";
  link.href = packages[name].details;
  link.textContent = name;
  selection.append(link);
}
const inspect = document.querySelector("#inspect-name");
const reference = document.querySelector("#reference");
const search = document.querySelector("#search-command");
const info = document.querySelector("#info-command");
const resetSearch = addCopy(search, "Copy search command");
const resetInfo = addCopy(info, "Copy info command");
const syncInspect = setupDropdown(inspect, [...selected].map(name => [name]));
document.querySelector("#inspect").hidden = selected.size === 1;
function showLibrary() {
  const name = syncInspect();
  const item = packages[name];
  search.textContent = "fang search --kind library " + name;
  info.textContent = "fang info " + name;
  resetSearch();
  resetInfo();
  const link = reference.querySelector("a");
  link.href = item.details;
  link.textContent = name;
  reference.querySelector("span").textContent = item.proof;
  reference.querySelector("code").textContent = item.revision;
  reference.hidden = false;
}
inspect.addEventListener("change", showLibrary);
showLibrary();

const command = "fang add " + [...selected].join(" ");
document.querySelector("#preview-command").textContent = command + " --dry-run";
document.querySelector("#add-command").textContent = command;
function syncLinks() {
  const step = document.querySelector("#steps [aria-current]").hash.slice(1);
  linkSelection("../builder/", selected, !write.open, { step });
}
write.addEventListener("toggle", syncLinks);
document.querySelector("#navigation [aria-current]").href = location.search || "./";

const project = document.querySelector("#project");
const create = document.querySelector("#new-command");
const projectError = document.querySelector("#project-error");
const reserved = new Set(["core", "std", "rattle", "alloc", "os", "heap", "global", "access", "all"]);
// Match Fang's Project.check_identity using only the dependencies in this guide.
const dependencyNames = new Map();
for (const name of selected) {
  dependencyNames.set(packages[name].module, name);
  dependencyNames.set(packages[name].crate, name);
}
function updateProject() {
  const name = project.value;
  let error = "";
  if (!/^[a-z][a-z0-9_]*$/.test(name)) {
    error = "Start with a lowercase letter and use only lowercase letters, digits and underscores.";
  } else if (reserved.has(name)) {
    error = "That name is reserved. Choose another name.";
  } else if (dependencyNames.has(name)) {
    error = "The " + dependencyNames.get(name) + " dependency uses this name. Choose a different project name.";
  }
  const valid = !error;
  projectError.textContent = error;
  project.setAttribute("aria-invalid", String(!valid));
  create.parentElement.hidden = !valid;
  create.textContent = valid ? `fang new ${name} --rattle ../rattle/rattle && cd ./${name}` : "";
  resetCreate();
}
const resetCreate = addCopy(create, "Copy project commands");
project.addEventListener("input", updateProject);
document.querySelector("#project-options").hidden = false;
for (const code of document.querySelectorAll(".install-line code")) {
  if (![create, search, info].includes(code)) addCopy(code, "Copy " + code.textContent.split("\n")[0]);
}

const steps = [...document.querySelectorAll("#steps a")];
const lessons = [...document.querySelectorAll("#lesson section")];
const back = document.querySelector("#back-step");
const next = document.querySelector("#next-step");
function showStep() {
  if (location.hash === "#top" && document.querySelector("#steps [aria-current]")) return;
  const index = Math.max(0, steps.findIndex(link => link.hash === location.hash));
  steps.forEach((link, i) => {
    if (i === index) link.setAttribute("aria-current", "step");
    else link.removeAttribute("aria-current");
    lessons[i].hidden = i !== index;
  });
  syncLinks();
  back.hidden = index === 0;
  back.href = steps[index - 1]?.hash || "#install";
  next.href = steps[index + 1]?.hash || "../#commands";
  next.textContent = steps[index + 1]?.lastElementChild.textContent || "Explore commands";
  if (steps[index].hash === location.hash) {
    lessons[index].tabIndex = -1;
    lessons[index].focus({ preventScroll: true });
    document.querySelector("#guide").scrollIntoView({ block: "start" });
  }
}
document.querySelector("#step-controls").hidden = false;
window.addEventListener("hashchange", showStep);
window.addEventListener("pageshow", updateProject);
showStep();
