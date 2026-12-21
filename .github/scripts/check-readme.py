"""Check that the catalog entries, coverage summary, and badges agree."""

from collections import Counter
from pathlib import Path
import re


def check(condition, message):
    if not condition:
        raise SystemExit(message)


readme = (Path(__file__).resolve().parents[2] / "README.md").read_text(encoding="utf-8")
coverage, libraries = readme.split("\n## Proof coverage\n", 1)[1].split("\n## Libraries\n", 1)
libraries = libraries.split("\n## ", 1)[0]

proof_counts = Counter()
project_links = set()
coverage_entry = r"^- ([🟢🟠🔴⚪]) \*\*(.+?)\*\*\\\n  \*\*(\d+) librar(?:y|ies) \((\d+)%\)\*\* — "
coverage_rows = re.findall(coverage_entry, coverage, re.M)
proof_indicators = {label: indicator for indicator, label, _, _ in coverage_rows}
library_entry = re.compile(r"\| \[[^\]]+\]\((https://[^\s)]+)\) \| ([🟢🟠🔴⚪]) ([^|]+) \| .+ \|")
github_repo = re.compile(r"https://github\.com/([A-Za-z0-9][A-Za-z0-9-]*)/([A-Za-z0-9_.-]+)/?", re.IGNORECASE)
for entry in libraries.splitlines():
    if not entry.startswith("| ["):
        continue
    match = library_entry.fullmatch(entry)
    check(match is not None, f"Missing or invalid proof column for {entry}")
    link, indicator, proof_label = match.groups()
    check(proof_indicators.get(proof_label) == indicator, f"Use the indicator in Proof coverage for {proof_label}: {entry}")
    repo = github_repo.fullmatch(link)
    check(repo is not None and repo[2] not in {".", ".."}, f"Use a direct GitHub repository URL: {link}")
    project = (repo[1].lower(), repo[2].lower())
    check(project not in project_links, f"Duplicate library link: {link}")
    project_links.add(project)
    proof_counts[proof_label] += 1

library_count = len(project_links)
check(library_count > 0, "No library entries found.")
coverage_counts = {}
for _, label, count, percentage in coverage_rows:
    count = int(count)
    check(label not in coverage_counts, f"Duplicate coverage label: {label}")
    check(f"{count / library_count:.0%}" == f"{percentage}%", f"Update the percentage for {label}.")
    coverage_counts[label] = count

# A category can stay in the legend even when no library currently uses it.
check({label: count for label, count in coverage_counts.items() if count} == dict(proof_counts),
      f"Update the coverage summary to match the library entries: {dict(proof_counts)}.")

proved_count = proof_counts["Core behavior proved"]
for badge in (f"libraries-{library_count}-", f"core_behavior_proved-{proved_count}_of_{library_count}-"):
    check(f"https://img.shields.io/badge/{badge}" in readme, f"Update the badge URL for {badge}.")
for alt in (f"Libraries: {library_count}", f"Core behavior proved in {proved_count} of {library_count} libraries"):
    check(f'alt="{alt}"' in readme, f"Update the badge description: {alt}.")

print(f"Checked {library_count} library entries, {len(coverage_counts)} coverage counts, and both metrics badges.")
