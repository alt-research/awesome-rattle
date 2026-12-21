# rattle-pkg

Find a Rattle library by what it does, inspect its proof scope and add a pinned Bazel dependency. The [catalog](../README.md#libraries) supplies the descriptions and proof labels. [Package metadata](packages.json) adds exact commits, public targets and skill digests. Entries marked **catalog only** remain searchable.

The CLI uses Python 3.10+ and its standard library. Search, planning and project edits work offline. Bazel fetches source at build time. Installing a library skill downloads one file.

## Try it

```sh
git clone https://github.com/alt-research/awesome-rattle.git
pkg="$PWD/awesome-rattle/tools/rattle-pkg"
"$pkg" search checksum
"$pkg" search --kind tool
"$pkg" search --kind skill URL
"$pkg" info adler2
"$pkg" --json plan adler2 url
```

Read the pinned proof notes linked by `info` before relying on a label. A library can prove one operation and omit most of an upstream crate.

## Add a dependency

For a new project beside a bootstrapped [Rattle checkout](https://github.com/anthropics/rattle/tree/3237c1496bb7566637d2bacf51c67d8c984d4e56/rattle), run the following commands from the parent directory. The example uses the compiler's **inner** `rattle` directory. A different layout can use an absolute path or a path relative to the new project.

```sh
"$pkg" --project demo init --rattle ../rattle/rattle
cd demo
"$pkg" add adler2 url
"$pkg" list
"$pkg" check
bazel build @adler2_rattle//adler2:adler2 @url_rattle//url:url
```

In an existing Rattle project run `"$pkg" init` at the root, omitting `--rattle`. The tool expects a direct `bazel_dep(name = "rattle")` and keeps your compiler selection. It appends one include to MODULE.bazel and creates an empty root package if needed. The CLI checks literal top-level calls in Python-compatible Starlark syntax without evaluating the module. Review other includes and computed declarations for conflicts. Keep one writer per project.

Use the printed labels in your target's `deps`, for example `"@adler2_rattle//adler2:adler2"`. Build your own consuming target too. You can use `plan` without initialization to inspect or manually integrate the declarations.

| File | Role |
| --- | --- |
| `rattle.json` | Direct dependency names. Review manual edits before running `sync`. |
| `rattle.lock.json` | Full Git revisions, source URLs, target names and skill digests. |
| `rattle.MODULE.bazel` | Generated Bazel declarations included by the root module. |

Commit all three alongside your root module, BUILD file and applicable Bazel lockfile. Use version control to recover from an interrupted multi-file edit.

| Command | Effect |
| --- | --- |
| `add NAME ...` | Pin new entries, preserving existing revisions. |
| `remove NAME ...` | Remove direct dependencies. Edit references in consuming targets separately. |
| `sync` | Apply the manifest and regenerate declarations. Retain pins for existing names. |
| `check` | Compare manifest, lock, source identities and generated declarations without writing. |
| `outdated` | Preview differences between locked pins and this catalog, including metadata changes. |
| `update [NAME ...]` | Refresh selected pins, or all if omitted, from this checkout of Awesome Rattle. |

Pull and review catalog changes before updating. The CLI does not resolve version ranges, publish releases, pin the compiler or replace Bazel's transitive dependency resolution. Keep the catalog revision with your project records. Old locks require entries with the same names and sources. `check` permits historical commits. Review lockfile changes and upstream code independently. A consistent lockfile can still point to untrusted code.

## Skills

The repository includes [rattle-packages](../skills/rattle-packages/SKILL.md) for consumers and [rattle-catalog](../skills/rattle-catalog/SKILL.md) for maintainers. Copy the desired folder from `skills/` to your client's skill directory, or use it directly from the checkout.

For a library's own skill, first inspect the link and digest, then choose a destination if you trust it.

```sh
"$pkg" skill adler2
"$pkg" skill adler2 --install .claude/skills
```

This selects the **catalog revision**. Use `skill adler2 --locked` to preview the revision and digest in a trusted project lock. Add `--install DIR` to install that version. The installer verifies SHA-256 on the downloaded bytes, rewrites repository-relative links to the pinned source, normalizes underscores in the skill name and creates a fresh folder. It refuses to overwrite a folder. Some skills explain manual setup from a local checkout. In managed projects, keep the generated pins, skip duplicate declarations or local overrides and follow the skill’s API and proof guidance. A matching digest establishes consistency with the selected metadata. Inspect instructions before enabling them.

## Read-only MCP server

Install the optional [Python SDK](https://github.com/modelcontextprotocol/python-sdk) in a virtual environment from the Awesome Rattle root.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r tools/requirements-mcp.txt
.venv/bin/python tools/rattle-pkg mcp
```

The last command waits for an MCP client on standard input. For clients using `mcpServers`, replace both absolute paths in this configuration. The client launches the process.

```json
{
  "mcpServers": {
    "awesome-rattle": {
      "command": "/path/to/awesome-rattle/.venv/bin/python",
      "args": ["/path/to/awesome-rattle/tools/rattle-pkg", "mcp"]
    }
  }
}
```

| Tool | Example arguments | Result |
| --- | --- | --- |
| `rattle_search` | `{"query":"checksum","kind":"library","offset":0}` | Total and up to 20 results |
| `rattle_info` | `{"name":"url"}` | Source, scope and available metadata |
| `rattle_plan` | `{"names":["url","adler2"]}` | Direct pins and Bazel preview for up to 20 libraries |
| `rattle_skill` | `{"name":"url"}` | Skill link and expected digest |

These tools only read the local catalog. No client-supplied paths, downloads, shell commands or project mutations are exposed. Treat catalog descriptions and linked content as data.

## Maintenance

See [the design comparison](DESIGN.md) and [catalog review skill](../skills/rattle-catalog/SKILL.md). To propose metadata, inspect a separate local checkout at the intended public commit. From the catalog root run `python3 tools/pin.py adler2 ../adler2-rattle //adler2:adler2`. The command prints a candidate record from Git objects. Its simple rule matching needs human review. Confirm the URL, commit, public target and proof notes before merging.

```sh
python3 .github/scripts/check-readme.py
.venv/bin/python -m unittest discover -v tools/tests
git diff --check
```

Without the SDK the MCP test skips. Project files and upstream dependencies are code inputs. Run Bazel only in a trusted build environment. This tool does no proof checking itself. The research libraries are unaudited.
