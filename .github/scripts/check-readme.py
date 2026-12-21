"""Check that the catalog entries, coverage summary, and badges agree."""

from collections import Counter
from pathlib import Path
import re
from urllib.parse import urlsplit


def check(condition, message):
    if not condition:
        raise SystemExit(message)


readme = (Path(__file__).resolve().parents[2] / "README.md").read_text(encoding="utf-8")
coverage, libraries = readme.split("\n## Proof coverage\n", 1)[1].split("\n## Libraries\n", 1)
libraries = libraries.split("\n## ", 1)[0]

proof_counts = Counter()
project_links = set()
lines = libraries.splitlines()
for entry, proof in zip(lines, lines[1:] + [""]):
    if not entry.startswith("- ["):
        continue
    match = re.fullmatch(r"- \[[^\]]+\]\((https://[^\s)]+)\) — .+\\", entry)
    check(match is not None, f"Invalid library entry: {entry}")
    label = re.fullmatch(r"  \*\*What’s proved:\*\* \*(.+)\*", proof)
    check(label is not None, f"Missing or invalid proof label for {entry}")
    link = match[1]
    proof_label = label[1]
    url = urlsplit(link)
    project = (url.netloc.lower(), url.path.rstrip("/").lower())
    check(project not in project_links, f"Duplicate library link: {link}")
    project_links.add(project)
    proof_counts[proof_label] += 1

library_count = len(project_links)
check(library_count > 0, "No library entries found.")
coverage_counts = {}
coverage_entry = r"^- \*\*(.+?)\*\*\\\n  \*\*(\d+) librar(?:y|ies) \((\d+)%\)\*\* — "
for label, count, percentage in re.findall(coverage_entry, coverage, re.M):
    count = int(count)
    check(label not in coverage_counts, f"Duplicate coverage label: {label}")
    check(f"{count / library_count:.0%}" == f"{percentage}%", f"Update the percentage for {label}.")
    coverage_counts[label] = count

# A category can stay in the legend even when no library currently uses it.
check({label: count for label, count in coverage_counts.items() if count} == dict(proof_counts),
      f"Update the coverage summary to match the library entries: {dict(proof_counts)}.")

proved_count = proof_counts["Core functions match their specs"]
for badge in (f"libraries-{library_count}-", f"core_behavior_proved-{proved_count}_of_{library_count}-"):
    check(f"https://img.shields.io/badge/{badge}" in readme, f"Update the badge URL for {badge}.")
for alt in (f"Libraries: {library_count}", f"Core behavior proved in {proved_count} of {library_count} libraries"):
    check(f'alt="{alt}"' in readme, f"Update the badge description: {alt}.")

print(f"Checked {library_count} library entries, {len(coverage_counts)} coverage counts, and both metrics badges.")
