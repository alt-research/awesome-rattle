const controls = document.querySelector("#catalog-controls");
const query = document.querySelector("#library-query");
const proof = document.querySelector("#proof-filter");
const status = document.querySelector("#library-status");

const groups = Array.from(document.querySelectorAll(".library-group"), (section) => {
  const heading = section.querySelector("h3");
  const shortcut = document.querySelector(`#category-links a[href="#${heading.id}"]`);
  const rows = Array.from(section.querySelectorAll("tbody tr"), (row) => ({
    row,
    text: `${heading.textContent} ${row.textContent}`.toLowerCase(),
    proof: row.cells[2].textContent.trim(),
  }));
  return { section, shortcut, rows };
});

const rows = groups.flatMap((group) => group.rows);
for (const label of new Set(rows.map((row) => row.proof))) {
  proof.add(new Option(label, label));
}

function filterLibraries() {
  const terms = query.value.trim().toLowerCase().split(/\s+/).filter(Boolean);
  let total = 0;

  for (const group of groups) {
    let matches = 0;
    for (const entry of group.rows) {
      const matchesQuery = terms.every((term) => entry.text.includes(term));
      const matchesProof = !proof.value || proof.value === entry.proof;
      entry.row.hidden = !(matchesQuery && matchesProof);
      if (!entry.row.hidden) matches += 1;
    }

    group.section.hidden = matches === 0;
    group.shortcut.hidden = matches === 0;
    total += matches;
  }

  status.textContent = total === 0
    ? "No matching libraries. Try a different search or proof label."
    : `Showing ${total} of ${rows.length} libraries`;
}

query.addEventListener("input", filterLibraries);
proof.addEventListener("change", filterLibraries);
filterLibraries();
controls.hidden = false;
