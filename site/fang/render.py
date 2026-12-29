"""Build the three standalone Fang pages from the checkout, without a CLI cache."""
from hashlib import sha256
from html import escape
import json
from pathlib import Path
from string import Template
import sys

SITE = Path(__file__).resolve().parent
sys.path.insert(0, str(SITE.parent))
sys.path.insert(0, str(SITE.parents[1] / "tools"))
from library_paths import library_id
from rattle_pkg.catalog import Catalog, LEGEND, bazel

PAGES = {
    "": ("Fang — Command-Line Package Manager for Rattle",
         "Use Fang to search the Awesome Rattle catalog, check what each library’s proofs cover, "
         "and pin exact revisions for Bazel from the command line."),
    "builder": ("Dependency builder — Fang",
                "Select Rattle libraries, inspect their proof scopes and preview a Fang command, "
                "Bazel declarations or a JSON plan."),
    "quickstart": ("Quickstart — Fang",
                   "Install Fang, find libraries, create a Rattle project, add dependencies and run your first program."),
}


def json_data(data):
    # Prevent a catalog description from closing the inert script element.
    return json.dumps(data, ensure_ascii=False, sort_keys=True, separators=(",", ":")).replace("<", r"\u003c")


def library_data():
    catalog = Catalog()
    readme = (SITE.parents[1] / "README.md").read_text(encoding="utf-8")
    scopes = {label: short for _, short, label in LEGEND.findall(readme)}
    names = [item["name"] for item in catalog.libraries.values() if item["installable"]]
    pins = catalog.plan(names)
    # Validate module uniqueness across every possible selection, then reuse the CLI's blocks.
    header, *blocks = bazel(pins).rstrip().split("\n\n")
    if len(blocks) != len(pins):
        raise ValueError("Expected one generated Bazel declaration per library")
    declarations = dict(zip(sorted(pins), blocks))
    entries = []
    for item in sorted(catalog.libraries.values(), key=lambda item: item["name"].removesuffix("-rattle").lower()):
        name = item["name"]
        entry = dict(name=name.removesuffix("-rattle"), repo=name, category=item["category"],
                     details=f'https://rattle.to/libs/{library_id(name)}/', scope=scopes[item["proof"]],
                     proof=item["proof"], description=item["description"].replace("`", ""))
        if name in pins:
            entry.update(pin=pins[name], bazel=declarations[name], evidence=item["evidence"])
        entries.append(entry)
    return dict(header=header, libraries=entries)


def render(out):
    layout = Template((SITE / "layout.html").read_text(encoding="utf-8"))
    data = library_data()
    available = {
        item["name"]: dict(
            details=item["details"], proof=item["proof"], revision=item["pin"]["revision"][:10],
            module=item["pin"]["module"], crate=item["pin"]["target"].split(":")[-1],
        )
        for item in data["libraries"] if "pin" in item
    }
    if "adler2" not in available:
        raise ValueError("The quickstart example requires an installable adler2 library")
    for route, (title, description) in PAGES.items():
        script = route or "commands"
        assets = ("style.css", "navigation.js", "dropdown.js", script + ".js")
        version = sha256(b"".join((out / name).read_bytes() for name in assets)).hexdigest()[:12]
        body = (SITE / f"{route or 'index'}.html").read_text(encoding="utf-8")
        if route == "builder":
            fallback = "".join(
                f'<li><a href="{item["details"]}">{escape(item["name"])}</a> '
                f'<code>fang add {escape(item["name"])}</code></li>'
                for item in data["libraries"] if "pin" in item
            )
            body = body.replace("__STATIC_LIST__", fallback).replace("__CATALOG__", json_data(data))
        elif route == "quickstart":
            body = body.replace("__PACKAGES__", json_data(available))
        else:
            error = (SITE / "404.html").read_text(encoding="utf-8")
            (out / "404.html").write_text(error.replace("__ASSET_VERSION__", version), encoding="utf-8")
        html = layout.substitute(
            title=escape(title), description=escape(description), body=body.rstrip(), script=script,
            canonical="https://fang.rattle.to/" + (route + "/" if route else ""),
            root="../" if route else "./", home="../" if route else "", version=version,
            install_current='' if route else ' aria-current="location"',
            builder_current=' aria-current="page"' if route == "builder" else '',
            quickstart_current=' aria-current="page"' if route == "quickstart" else '',
        )
        (out / route).mkdir(exist_ok=True)
        (out / route / "index.html").write_text(html, encoding="utf-8")


if __name__ == "__main__":
    render(Path(sys.argv[1]))
