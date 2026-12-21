"""Render the README catalog as a static GitHub Pages site."""

from argparse import ArgumentParser
from html import escape
from pathlib import Path
import re
from shutil import copyfile
from string import Template

from markdown_it import MarkdownIt


SITE = Path(__file__).resolve().parent
REPO = "https://github.com/alt-research/awesome-rattle"
MARKDOWN = MarkdownIt("commonmark", {"html": False}).enable("table")


def sections(text, level):
    parts = re.split(rf"(?m)^{'#' * level} (.+)\n", text)
    return dict(zip(parts[1::2], parts[2::2]))


def slug(title):
    return re.sub(r"[^\w -]", "", title.lower()).replace(" ", "-")


def render(text):
    tokens = MARKDOWN.parse(text)
    for token in tokens:
        for child in token.children or []:
            if child.type != "link_open":
                continue
            url = child.attrGet("href")
            if url in ("CONTRIBUTING.md", "LICENSE"):
                child.attrSet("href", f"{REPO}/blob/master/{url}")
    return MARKDOWN.renderer.render(tokens, MARKDOWN.options, {})


def build(output):
    readme = (SITE.parent / "README.md").read_text(encoding="utf-8")
    content = sections(readme, 2)
    categories = sections(content["Libraries"], 3)
    rows = [line for line in content["Libraries"].splitlines() if line.startswith("| [")]
    proved = sum(line.endswith("| Core functions match their specs |") for line in rows)

    group_html = []
    category_links = []
    for title, body in categories.items():
        target = slug(title)
        group_html.append(
            f'<section class="library-group" aria-labelledby="{target}">\n'
            f'<h3 id="{target}">{escape(title)}</h3>\n{render(body)}</section>'
        )
        category_links.append(f'<a href="#{target}">{escape(title)}</a>')

    layout = Template((SITE / "index.html").read_text(encoding="utf-8"))
    html = layout.substitute(
        library_count=len(rows),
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
    for name in ("styles.css", "catalog.js"):
        copyfile(SITE / name, output / name)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    build(parser.parse_args().output)
