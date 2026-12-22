"""Render the README catalog as a static GitHub Pages site."""

from argparse import ArgumentParser
from hashlib import sha256
from html import escape
import json
from pathlib import Path
import re
from shutil import copyfile
from string import Template

from markdown_it import MarkdownIt


SITE = Path(__file__).resolve().parent
REPO = "https://github.com/alt-research/awesome-rattle"
CANONICAL = "https://rattle.to/"
DESCRIPTION = (
    "A curated directory of libraries, tools, guides, and examples for Anthropic’s Rattle programming language, "
    "with proof coverage for each cataloged library."
)
IMAGE_ALT = "Awesome Rattle. Libraries, tools, and guides for the Rattle programming language."
MARKDOWN = MarkdownIt("commonmark", {"html": False}).enable("table")


def sections(text, level):
    parts = re.split(rf"(?m)^{'#' * level} (.+)\n", text)
    return dict(zip(parts[1::2], parts[2::2]))


def slug(title):
    return re.sub(r"[^\w -]", "", title.lower()).replace(" ", "-")


def render(text):
    return MARKDOWN.render(absolute_repo_links(text))


def absolute_repo_links(text):
    for path in ("CONTRIBUTING.md", "LICENSE", "PROOF_SOURCES.md"):
        text = text.replace(f"]({path})", f"]({REPO}/blob/master/{path})")
    return text


def write_discovery_files(output, content):
    robots = f"User-agent: *\nAllow: /\n\nSitemap: {CANONICAL}sitemap.xml\n"
    sitemap = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f"  <url><loc>{CANONICAL}</loc></url>\n"
        '</urlset>\n'
    )
    llms = Template((SITE / "llms.txt").read_text(encoding="utf-8")).substitute(
        canonical=CANONICAL, description=DESCRIPTION, repo=REPO,
    )
    catalog = f"# Awesome Rattle\n\n{DESCRIPTION}\n\n" + "".join(
        f"## {title}\n{body}"
        for title, body in content.items()
        if title != "Contents"
    )
    for name, text in {
        "robots.txt": robots,
        "sitemap.xml": sitemap,
        "llms.txt": llms,
        "index.md": absolute_repo_links(catalog),
    }.items():
        (output / name).write_text(text, encoding="utf-8")



def apply_site_library_layout(content):
    # GitHub has a standalone Proof column. Keep the website’s compact layout.
    coverage = content["Proof coverage"]
    legend = r"(?m)^- [🟢🟠🔴⚪] \*\*([\w-]+)\*\* — ([^\\\n]+)(?=\\$)"
    full_labels = dict(re.findall(legend, coverage))
    libraries = content["Libraries"]
    entry = r"(?m)^(\| \[[^\]]+\]\([^)]+\) \|) [🟢🟠🔴⚪]&nbsp;([\w-]+) \| (.+) \|$"
    def site_row(match):
        details = re.sub(r"^.+? <!-- site-details: (.+) -->$", r"\1", match[3])
        return f"{match[1]} {details} (*{full_labels[match[2]]}*) |"

    normalized, count = re.subn(entry, site_row, libraries)
    if count != sum(line.startswith("| [") for line in libraries.splitlines()):
        raise ValueError("A library row does not match the GitHub catalog format.")
    content["Libraries"] = (
        normalized.replace("| Library | Proof | Details |", "| Library | Details |")
        .replace("| --- | --- | --- |", "| --- | --- |")
    )
    content["Proof coverage"] = re.sub(legend, r"- **\2**", coverage)


def build(output):
    readme = (SITE.parent / "README.md").read_text(encoding="utf-8")
    content = sections(readme, 2)
    apply_site_library_layout(content)
    categories = sections(content["Libraries"], 3)
    library_lines = content["Libraries"].splitlines()
    library_count = sum(line.startswith("| [") for line in library_lines)
    proved = sum(line.endswith("(*Core behavior proved*) |") for line in library_lines)

    group_html = []
    category_links = []
    for title, body in categories.items():
        target = slug(title)
        group_html.append(
            f'<section class="library-group" aria-labelledby="{target}">\n'
            f'<h3 id="{target}">{escape(title)}</h3>\n{render(body)}</section>'
        )
        category_links.append(f'<a href="#{target}">{escape(title)}</a>')

    app_assets = ("styles.css", "catalog.js")
    asset_version = sha256(b"".join((SITE / name).read_bytes() for name in app_assets)).hexdigest()[:12]
    layout = Template((SITE / "index.html").read_text(encoding="utf-8"))
    website_schema = json.dumps({
        "@context": "https://schema.org",
        "@type": "WebSite",
        "name": "Awesome Rattle",
        "url": CANONICAL,
        "description": DESCRIPTION,
        "inLanguage": "en",
    })
    html = layout.substitute(
        asset_version=asset_version,
        canonical=escape(CANONICAL),
        description=escape(DESCRIPTION),
        image_alt=escape(IMAGE_ALT),
        website_schema=website_schema,
        library_count=library_count,
        category_count=len(categories),
        proved_count=proved,
        categories="\n".join(category_links),
        libraries="\n".join(group_html),
        start=render(content["Start here"]),
        tools=render(content["Tools"]),
        examples=render(content["Examples and applications"]),
        proofs=render(content["Proof coverage"]),
        contributing=render(content["Contributing"]),
        license=render(content["License"]),
    )
    output.mkdir(parents=True, exist_ok=True)
    (output / "index.html").write_text(html, encoding="utf-8")
    write_discovery_files(output, content)
    for name in (*app_assets, "favicon.png", "social-card.png"):
        copyfile(SITE / name, output / name)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    build(parser.parse_args().output)
