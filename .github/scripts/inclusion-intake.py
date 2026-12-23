"""Label inclusion submissions and collect source metadata for a maintainer."""
import json
import os
from pathlib import Path
import re
import subprocess
from urllib.parse import quote


LABEL = "inclusion-request"
CORRECTION_FIELDS = {"Affected entry", "What should change?"}
FORM_FIELDS = {"Upstream project URL", "Category", "What does it do?", "References and limits"}
GITHUB_REPO = re.compile(r"https://github\.com/([A-Za-z0-9][\w.-]*/[A-Za-z0-9_.-]+)/?", re.ASCII)
REPO_TEAM = {"OWNER", "MEMBER", "COLLABORATOR"}


def github(*args):
    response = subprocess.check_output(["gh", "api", *args], timeout=20)
    return json.loads(response)


def form_fields(body):
    sections = re.split(r"(?m)^### ([^\r\n]+)\r?\n", body or "")
    return {key.strip(): value.strip() for key, value in zip(sections[1::2], sections[2::2])}


def review_revision(repo, submitted):
    if not submitted or submitted == "_No response_":
        return ""
    ref = re.fullmatch(
        rf"https://github\.com/{re.escape(repo)}/(?:commit/|releases/tag/)([A-Za-z0-9][\w./-]*)",
        submitted,
        re.ASCII | re.IGNORECASE,
    )
    return ref[1] if ref else None


def describe_request(issue, project, add_label):
    fields = form_fields(issue["body"])
    labels = {label["name"] for label in issue["labels"]}
    if LABEL not in labels and not FORM_FIELDS.issubset(fields):
        if CORRECTION_FIELDS.issubset(fields):
            return "Catalog correction. Compare the existing listing with the cited upstream evidence."
        return "This issue does not use a catalog request form."

    if LABEL not in labels:
        add_label()
    report = [f"## Inclusion request #{issue['number']}", ""]
    if issue["author_association"] in REPO_TEAM or issue["user"]["type"] != "User":
        return "\n".join(report + ["Labeled for maintainer intake."])
    upstream = GITHUB_REPO.fullmatch(fields.get("Upstream project URL", ""))
    if not upstream or upstream[1].split("/")[-1] in {".", ".."}:
        return "\n".join(report + ["Resolve the official upstream link during review."])

    slug = upstream[1]
    report.append(f"- Upstream repository [`{slug}`](https://github.com/{slug})")
    if re.search(rf"\]\(https://github\.com/{re.escape(slug)}(?:[)/?#])", project, re.IGNORECASE):
        return "\n".join(report + ["- A link to this project already appears in the catalog. Check for duplicates."])

    try:
        candidate = github(f"repos/{slug}")
    except (subprocess.CalledProcessError, subprocess.TimeoutExpired):
        return "\n".join(report + ["- Could not read the upstream repository. Confirm that its source is public."])
    if candidate["private"] or candidate["archived"]:
        return "\n".join(report + ["- Upstream metadata indicates a private or archived repository."])

    license_id = (candidate.get("license") or {}).get("spdx_id")
    if license_id and re.fullmatch(r"[A-Za-z0-9.-]+", license_id) and license_id != "NOASSERTION":
        report.append(f"- Detected license `{license_id}`")
    else:
        report.append("- Confirm the upstream license during review.")
    if candidate["fork"]:
        report.append("- The submission links to a fork. Confirm which repository maintains the project.")

    ref = review_revision(slug, fields.get("Upstream commit or release", ""))
    if ref is None:
        report.append("- Check the submitted commit or release link during review.")
    else:
        try:
            revision = github(f"repos/{slug}/commits/{quote(ref or candidate['default_branch'], safe='')}")["sha"]
            if re.fullmatch(r"[a-f0-9]{40}", revision):
                report.append(f"- Revision to inspect [`{revision[:12]}`](https://github.com/{slug}/commit/{revision})")
        except (subprocess.CalledProcessError, subprocess.TimeoutExpired):
            report.append("- Could not resolve the source revision.")

    return "\n".join(report + ["", "Review the source, dependencies, advisories, and proof evidence before opening a catalog PR."])


def main():
    repository = os.environ["GITHUB_REPOSITORY"]
    number = int(os.environ["ISSUE_NUMBER"])
    path = f"repos/{repository}/issues/{number}"
    issue = github(path)
    if "pull_request" in issue:
        return
    report = describe_request(
        issue,
        Path("README.md").read_text(encoding="utf-8"),
        lambda: github("--method", "POST", f"{path}/labels", "-f", f"labels[]={LABEL}"),
    )
    with Path(os.environ["GITHUB_STEP_SUMMARY"]).open("a", encoding="utf-8") as output:
        output.write(report + "\n")


if __name__ == "__main__":
    main()
