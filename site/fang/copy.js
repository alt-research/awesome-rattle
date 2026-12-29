const copyStatus = document.querySelector("#copy-status");
const template = document.querySelector("#copy");
function addCopy(code, label, container = code.parentElement) {
  const button = template.content.firstElementChild.cloneNode(true);
  button.setAttribute("aria-label", label);
  button.title = label;
  let timer;
  function reset() {
    clearTimeout(timer);
    button.classList.remove("copied");
    delete button.dataset.error;
  }
  button.addEventListener("click", async () => {
    reset();
    copyStatus.textContent = "";
    try {
      await navigator.clipboard.writeText(code.textContent);
      button.classList.add("copied");
      copyStatus.textContent = "Copied to clipboard.";
      timer = setTimeout(() => button.classList.remove("copied"), 1200);
    } catch {
      window.getSelection().selectAllChildren(code);
      button.dataset.error = "Text selected. Copy manually.";
      copyStatus.textContent = button.dataset.error;
      timer = setTimeout(() => { delete button.dataset.error; }, 3000);
    }
  });
  container.append(button);
  return reset;
}
