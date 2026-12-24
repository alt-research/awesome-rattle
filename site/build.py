"""Render the README catalog as a static GitHub Pages site."""

from argparse import ArgumentParser
from hashlib import sha256
from html import escape
import json
from pathlib import Path
import re
from shutil import copyfile, copytree
from string import Template
from typing import NamedTuple

from markdown_it import MarkdownIt


SITE = Path(__file__).resolve().parent
REPO = "https://github.com/alt-research/awesome-rattle"
CANONICAL = "https://rattle.to/"
SOCIAL_IMAGE = CANONICAL + "social-card.png"
IMAGE_ALT = "Awesome Rattle — six stacks of paper representing library categories in the Rattle catalog."
MARKDOWN = MarkdownIt("commonmark", {"html": False}).enable("table")
ENTRY = r"\| (\[[^\]]+\]\([^)]+\)) \| [🟢🟠🔴⚪]&nbsp;([\w-]+) \| (.+) \|"


class Page(NamedTuple):
    label: str
    title: str
    description: str
    body: str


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


def write_discovery_files(output, content, pages):
    description = pages[""].description
    robots = f"User-agent: *\nAllow: /\n\nSitemap: {CANONICAL}sitemap.xml\n"
    urls = "".join(f"  <url><loc>{CANONICAL}{path}</loc></url>\n" for path in pages)
    sitemap = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f"{urls}"
        '</urlset>\n'
    )
    llms = Template((SITE / "llms.txt").read_text(encoding="utf-8")).substitute(
        canonical=CANONICAL, description=description, repo=REPO,
    )
    catalog = f"# Awesome Rattle\n\n{description}\n\n" + "".join(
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


def proof_label(short, label):
    return (
        f'<span class="scope" data-scope="{escape(short)}" '
        f'title="{escape(label)}">{escape(short)}</span>'
    )


def library_table(body, labels):
    """Keep the source order and any category notes above the table."""
    notes, _, table = body.partition("| Library | Proof | Details |")
    rows = []
    for line in table.splitlines():
        if not line.startswith("| ["):
            continue
        match = re.fullmatch(ENTRY, line)
        if not match:
            raise ValueError(f"Unexpected library row: {line}")
        name, short, details = match.groups()
        label = labels[short]
        rows.append(
            f'<tr data-proof="{escape(short)}">'
            f'<th scope="row">{MARKDOWN.renderInline(name)}</th>'
            f'<td>{MARKDOWN.renderInline(details)}</td>'
            f'<td><a href="./proofs/#proof-{slug(short)}" aria-label="{escape(short)} — {escape(label)}">'
            f'{proof_label(short, label)}</a></td></tr>'
        )
    if not rows:
        raise ValueError("Expected a library table in each category.")
    return render(notes), "\n".join(rows), len(rows)


def draw_stack(title, count, tallest):
    """Each offset sheet in the plate represents one catalog entry."""
    step = 106 / tallest
    top = 163 - (count - 1) * step
    sheets = []
    for i in range(count):
        y = 163 - i * step
        sheet = f'<use href="#sheet" y="{y:.2f}"/>'
        depth = count - 1 - i
        if depth == 0:
            sheet += (
                f'<use class="cover" href="#cover" y="{y:.2f}"/>'
                f'<use class="print" href="#print" y="{y:.2f}"/>'
            )
        # Only the top three sheets fan out. Keep the base of a short stack still.
        if depth < 3 and (i or count == 1):
            sheet = f'<g class="leaf layer-{depth}">{sheet}</g>'
        sheets.append(sheet)

    quantity = f"{count} library" if count == 1 else f"{count} libraries"
    return (
        f'<a href="#{slug(title)}" aria-label="{escape(title)}, {quantity}">'
        f'<svg viewBox="0 0 94 190" aria-hidden="true">'
        f'<path class="guide" d="M47 10V182"/>'
        f'<use href="#shadow" y="166"/>{"".join(sheets)}'
        f'<text x="47" y="{top - 36:.2f}">{count}</text></svg>'
        f'<span class="stack-caption" aria-hidden="true">{escape(title)}'
        f'<small>({quantity})</small></span></a>'
    )


def proof_guide(coverage, legend):
    """Collect the short labels, full names and definitions from the same legend."""
    items = []
    filters = []
    labels = {}
    matches = list(re.finditer(legend + r"\\\n  (\*\*.+?\*\*) — (.+)$", coverage))
    if not matches:
        raise ValueError("Expected a proof legend with counts and definitions.")
    for match in matches:
        short, label, stats, definition = match.groups()
        labels[short] = label
        marker = proof_label(short, label)
        items.append(
            f'<li id="proof-{slug(short)}">{marker}'
            f'<div><h2>{escape(label)}</h2><p>{MARKDOWN.renderInline(definition)}</p></div>'
            f'<a href="../?proof={escape(short)}#libraries">{MARKDOWN.renderInline(stats)}'
            ' <span aria-hidden="true">→</span></a></li>'
        )
        filters.append(
            f'<button type="button" value="{escape(short)}" aria-pressed="false" '
            f'data-definition="{escape(definition)}">'
            f'{marker}<span class="count"></span></button>'
        )
    intro = render(coverage[:matches[0].start()])
    sources = render(coverage[matches[-1].end():])
    return labels, "\n".join(filters), intro + "<ul>" + "\n".join(items) + "</ul>" + sources


def resource_index(body):
    """Align each resource name with its original Markdown description."""
    intro, *items = re.split(r"(?m)^- ", body.strip())
    rows = []
    for item in items:
        link, separator, details = item.partition(" — ")
        if not separator:
            raise ValueError(f"Expected a resource with a description: {item}")
        rows.append(
            f'<li>{MARKDOWN.renderInline(link)}<div>{MARKDOWN.renderInline(details)}</div></li>'
        )
    return render(intro) + '<ul class="resources">' + "\n".join(rows) + "</ul>"


def contribution_page(content):
    guide = sections((SITE.parent / "CONTRIBUTING.md").read_text(encoding="utf-8"), 2)
    steps = guide["Request project inclusion"].replace("](README.md)", "](../)")
    return (
        '<div class="contributing"><h2>Request project inclusion</h2>'
        + render(steps)
        + '<h2>Report a correction</h2>'
        + render(guide["Report a correction"])
        + '<h2>Prepare a pull request</h2>'
        + render("See the [contribution guide](CONTRIBUTING.md) for source review, pull requests, and corrections.")
        + '<h2 id="license">License</h2>'
        + render(content["License"])
        + "</div>"
    )


def write_pages(output, pages, asset_version):
    layout = Template((SITE / "layout.html").read_text(encoding="utf-8"))
    for path, page in pages.items():
        root = "../" if path else "./"
        links = []
        for route, target in pages.items():
            current = ' aria-current="page"' if route == path else ""
            href = root + route if route or path else "#libraries"
            icon = route.rstrip("/") or "libraries"
            links.append(
                f'<a href="{href}"{current}>'
                f'<svg class="nav-icon" viewBox="0 0 24 24" aria-hidden="true">'
                f'<use href="#nav-{icon}"/></svg>{escape(target.label)}</a>'
            )

        canonical = CANONICAL + path
        body = page.body
        if path:
            body = (
                '<article class="reference"><header>'
                f'<h1>{escape(page.label)}</h1><p>{escape(page.description)}</p>'
                '</header><div class="reading">' + body + '</div></article>'
            )
        schema = json.dumps({
            "@context": "https://schema.org",
            "@type": "WebPage" if path else "WebSite",
            "name": page.title if path else "Awesome Rattle",
            "headline": page.title,
            "url": canonical,
            "description": page.description,
            "image": SOCIAL_IMAGE,
            "inLanguage": "en",
        })
        html = layout.substitute(
            asset_version=asset_version,
            canonical=escape(canonical),
            root=root,
            title=escape(page.title),
            description=escape(page.description),
            image_alt=escape(IMAGE_ALT),
            social_image=SOCIAL_IMAGE,
            website_schema=schema,
            skip_target="content" if path else "libraries",
            navigation="\n        ".join(links),
            catalog_script="" if path else "\n  ".join(
                f'<script defer src="./{name}?v={asset_version}"></script>'
                for name in ("dropdown.js", "catalog.js")
            ),
            main=body,
        )
        directory = output / path
        directory.mkdir(parents=True, exist_ok=True)
        (directory / "index.html").write_text(html, encoding="utf-8")


def build(output):
    readme = (SITE.parent / "README.md").read_text(encoding="utf-8")
    content = sections(readme, 2)
    # Keep expanded site descriptions in both the HTML and Markdown editions.
    libraries = re.sub(
        r"(?m) \| [^|]+? <!-- site-details: (.+) --> \|$", r" | \1 |", content["Libraries"]
    )
    coverage = content["Proof coverage"]
    legend = r"(?m)^- [🟢🟠🔴⚪] \*\*([\w-]+)\*\* — ([^\\\n]+)(?=\\$)"
    labels, filters, proofs = proof_guide(coverage, legend)
    categories = sections(libraries, 3)
    group_html = []
    category_links = []
    counts = {}
    for title, body in categories.items():
        target = slug(title)
        notes, rows, count = library_table(body, labels)
        counts[title] = count
        group_html.append(
            f'<section class="library-group" aria-labelledby="{target}">'
            f'<h3 id="{target}">{escape(title)}</h3>{notes}'
            f'<table aria-labelledby="{target}">'
            '<colgroup><col><col><col></colgroup>'
            '<thead class="visually-hidden"><tr><th>Library</th><th>Details</th>'
            f'<th>Proof scope</th></tr></thead><tbody>{rows}</tbody></table></section>'
        )
        category_links.append(
            f'<a href="#{target}">{escape(title)}<span>{count}</span></a>'
        )

    # The downloadable catalog spells out each proof scope in the Details column.
    def markdown_row(match):
        return f"| {match[1]} | {match[3]} (*{labels[match[2]]}*) |"

    content["Libraries"] = (
        re.sub(f"(?m)^{ENTRY}$", markdown_row, libraries)
        .replace("| Library | Proof | Details |", "| Library | Details |")
        .replace("| --- | --- | --- |", "| --- | --- |")
    )
    content["Proof coverage"] = re.sub(legend, r"- **\2**", coverage)

    library_count = sum(counts.values())
    if library_count != sum(line.startswith("| [") for line in libraries.splitlines()):
        raise ValueError("A library row does not match the GitHub catalog format.")

    catalog = Template((SITE / "index.html").read_text(encoding="utf-8")).substitute(
        library_count=library_count,
        stacks="".join(draw_stack(name, n, max(counts.values())) for name, n in counts.items()),
        filters=filters,
        categories="\n".join(category_links),
        libraries="\n".join(group_html),
    )
    # One entry supplies the navigation, page metadata and sitemap for each route.
    pages = {
        "": Page(
            "Libraries",
            "Awesome Rattle — Libraries, Tools & Proof Coverage",
            f"Browse {library_count} libraries for Anthropic’s Rattle programming language, compare what their proofs cover, "
            "and find tools, guides, and example programs.",
            catalog,
        ),
        "start/": Page(
            "Start here",
            "Getting Started with Contracts — Awesome Rattle",
            "Read your first contract, build the Rattle compiler and run an example.",
            resource_index(content["Start here"]),
        ),
        "tools/": Page(
            "Tools",
            "Developer Tools — Awesome Rattle",
            "Find a package manager, set up your editor or inspect a failed Rattle proof.",
            resource_index(content["Tools"]),
        ),
        "examples/": Page(
            "Examples",
            "Example Programs & Applications — Awesome Rattle",
            "Explore Rattle programs, from a small expression compiler to databases and web applications.",
            resource_index(content["Examples and applications"]),
        ),
        "proofs/": Page(
            "Proof guide",
            "Library Proof Coverage — Awesome Rattle",
            "Learn what each proof label means and select a count to see the libraries with that label.",
            f'<div class="proof-guide">{proofs}</div>',
        ),
        "contribute/": Page(
            "Contribute",
            "Contribute to Awesome Rattle",
            "Suggest a project or help keep the Awesome Rattle catalog accurate.",
            contribution_page(content),
        ),
    }
    app_assets = ("styles.css", "navigation.js", "dropdown.js", "catalog.js")
    asset_version = sha256(b"".join((SITE / name).read_bytes() for name in app_assets)).hexdigest()[:12]
    write_pages(output, pages, asset_version)
    write_discovery_files(output, content, pages)
    copytree(SITE / "fonts", output / "fonts", dirs_exist_ok=True)
    logo = SITE.parent / "tools" / "assets" / "fang-icon-reverse.svg"
    copyfile(logo, output / logo.name)
    for name in (*app_assets, "favicon.png", "social-card.png"):
        copyfile(SITE / name, output / name)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    build(parser.parse_args().output)
