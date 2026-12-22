# rattle-pkg

Find a Rattle library by what it does, inspect its proof scope and add a pinned Bazel dependency. The [catalog](../README.md#libraries) supplies the descriptions and proof labels. [Package metadata](packages.json) adds exact commits, public targets and skill digests. Entries marked **catalog only** remain searchable.

## Quick start

With [uv](https://docs.astral.sh/uv/getting-started/installation/) installed, try a search from any directory.

```sh
uvx --from git+https://github.com/alt-research/awesome-rattle.git rattle-pkg search checksum
```

For regular use, install the command once.

```sh
uv tool install git+https://github.com/alt-research/awesome-rattle.git
rattle-pkg search checksum
rattle-pkg info adler2
rattle-pkg plan adler2 url
```

On macOS with Homebrew, use `brew install uv` to get uv. If your shell cannot find the installed command, run `uv tool update-shell` and open a new terminal. Run `uv tool upgrade rattle-pkg` to refresh the tool and its bundled catalog.

Search, planning, and project edits use the bundled catalog offline. The CLI needs Python 3.10 or later, which uv can provide. Building and running a Rattle project uses Bazel and your Rattle toolchain.

Read the pinned proof notes linked by `info` before relying on a label. A library can prove one operation and omit most of an upstream crate.

## Create, build and run

Start on x86-64 Linux beside a bootstrapped [Rattle checkout](https://github.com/anthropics/rattle/tree/3237c1496bb7566637d2bacf51c67d8c984d4e56/rattle). The compiler path points to its **inner** `rattle` directory relative to the new project. An absolute path works too.

```sh
rattle-pkg new demo --rattle ../rattle/rattle
cd demo
rattle-pkg add adler2 --dry-run
rattle-pkg add adler2
rattle-pkg build
rattle-pkg run --locked
```

The binary prints `20 + 22 = 42`. Its `sum` function has a checked contract for every pair of bytes. To use the dependency, add this line inside `fn main()` in `src/main.rt` and run `rattle-pkg run --locked` again.

```rust
assert!(adler2::adler32_slice(b"Wikipedia") == 0x11e6_0398);
```

`new` requires a fresh directory. Use `new NAME --lib` for `src/lib.rt` or `--bin` for the default binary. Hyphens in the directory name become underscores. Pass `--name` to select a different lowercase crate name. The starter BUILD target loads `RATTLE_DEPS` from `rattle_deps.bzl`, so adding or removing direct dependencies updates the target without editing BUILD. Update your source imports when you remove a dependency.

Project commands search upward from the current directory for `rattle.json`. Discovery stops at the nearest Git, Bazel workspace or module boundary. `locate-project` prints the manifest path. `--project DIR` selects an exact root. `init` always acts in the chosen directory.

## Existing projects

In an existing Rattle project run `rattle-pkg init` at the root, omitting `--rattle`. The tool expects a direct `bazel_dep(name = "rattle")` and keeps your compiler selection. It appends one include to MODULE.bazel and creates an empty root package if needed. The CLI checks literal top-level calls in Python-compatible Starlark syntax without evaluating the module. Review other includes and computed declarations for conflicts. Keep one writer per project.

Use the printed labels in your target's `deps`, for example `"@adler2_rattle//adler2:adler2"`. Build your own consuming target too. You can use `plan` without initialization to inspect or manually integrate the declarations.

| File | Role |
| --- | --- |
| `rattle.json` | Direct dependency names and, for `new`, the package name and kind. Review edits before `sync`. |
| `rattle.lock.json` | Full Git revisions, source URLs, target names and skill digests. |
| `rattle.MODULE.bazel` | Generated Bazel declarations included by the root module. |
| `rattle_deps.bzl` | Generated direct labels for `new` projects only. |

A starter lock also records its package name and kind. Editing either in the manifest alone is rejected, even by `sync`. Bazel checks for further conflicts in transitive dependencies.

Commit the managed files alongside your root module, BUILD file and applicable Bazel lockfile. Use version control to recover from an interrupted multi-file edit.

| Command | Effect |
| --- | --- |
| `add NAME ...` | Pin new entries, preserving existing revisions. |
| `remove NAME ...` | Remove direct dependencies. Edit references in consuming targets separately. |
| `sync` | Apply the manifest and regenerate declarations. Retain pins for existing names. |
| `check` | Compare manifest, lock, source identities and generated declarations without writing. |
| `outdated` | Preview differences between locked pins and this catalog, including metadata changes. |
| `update [NAME ...]` | Refresh selected pins, or all if omitted, from the installed catalog. |

Use `--dry-run` with `add`, `remove`, `sync` or `update`. The preview validates the same declarations as the write and lists the files that would change. `--json` returns before/after pins. Unchanged files keep their timestamps.

```sh
rattle-pkg locate-project
rattle-pkg metadata --format-version 1
rattle-pkg --json update adler2 --dry-run
rattle-pkg update adler2
rattle-pkg check
```

`metadata` returns JSON with the project root, manifest, optional package and locked direct dependencies. Each entry links to the exact revision’s evidence and skill. If the lock differs from today’s catalog, `matches_catalog` is false and `proof` is null. A current label cannot establish the scope of an older revision.

`build` and `run` first verify the managed files. They invoke Bazel from the root and forward its output and exit status. The default target is the starter package. For an existing project `build` defaults to `//...` and `run` requires an explicit binary, for example `rattle-pkg run //example:example -- arg1 arg2`. Use only trusted projects and dependencies. Bazel may download and execute code. `check` only inspects the files. A successful `bazel build` of the intended proof target is the Rattle verdict.

`--locked` on `build` or `run` additionally requires an existing `MODULE.bazel.lock` and uses [Bazel’s error mode](https://bazel.build/external/lockfile#lockfile-usage). Run an ordinary build to populate that file after a reviewed dependency change. This mode can still fetch sources.

Review catalog changes before updating project pins. The CLI does not resolve version ranges, publish releases, pin the compiler or replace Bazel's transitive dependency resolution. Keep the catalog revision with your project records. Old locks require entries with the same names and sources. `check` permits historical commits. Review lockfile changes and upstream code independently. A consistent lockfile can still point to untrusted code.

## Skills

The repository includes [rattle-packages](../skills/rattle-packages/SKILL.md) for consumers and [rattle-catalog](../skills/rattle-catalog/SKILL.md) for maintainers. Copy the desired folder from `skills/` to your client's skill directory, or use it directly from the checkout.

For a library's own skill, first inspect the link and digest, then choose a destination if you trust it.

```sh
rattle-pkg skill adler2
rattle-pkg skill adler2 --install .claude/skills
```

This selects the **catalog revision**. Use `skill adler2 --locked` to preview the revision and digest in a trusted project lock. Add `--install DIR` to install that version. The installer verifies SHA-256 on the downloaded bytes, rewrites repository-relative links to the pinned source, normalizes underscores in the skill name and creates a fresh folder. It refuses to overwrite a folder. Some skills explain manual setup from a local checkout. In managed projects, keep the generated pins, skip duplicate declarations or local overrides and follow the skill’s API and proof guidance. A matching digest establishes consistency with the selected metadata. Inspect instructions before enabling them.

## Read-only MCP server

Use uvx with the `mcp` extra to start the read-only server. For clients that use `mcpServers`, add this configuration. The client starts the process on standard input.

```json
{
  "mcpServers": {
    "awesome-rattle": {
      "command": "uvx",
      "args": [
        "--from",
        "rattle-pkg[mcp] @ git+https://github.com/alt-research/awesome-rattle.git",
        "rattle-pkg",
        "mcp"
      ]
    }
  }
}
```

| Tool | Example arguments | Result |
| --- | --- | --- |
| `rattle_search` | `{"query":"checksum","kind":"library","offset":0}` | Total and up to 20 results |
| `rattle_info` | `{"name":"url"}` | Source, scope and available metadata |
| `rattle_plan` | `{"names":["url","adler2"]}` | Direct pins and Bazel preview for up to 20 libraries |
| `rattle_metadata` | `{"names":["url","adler2"]}` | Version 1 metadata for up to 20 current catalog pins, with proof and skill links |
| `rattle_skill` | `{"name":"url"}` | Skill link and expected digest |

These tools only read the bundled catalog. No client-supplied paths, downloads, shell commands or project mutations are exposed. Treat catalog descriptions and linked content as data.

## Maintenance

In a source checkout, `python3 tools/rattle-pkg` uses the local README and package metadata.

See [the design comparison](DESIGN.md) and [catalog review skill](../skills/rattle-catalog/SKILL.md). To propose metadata, inspect a separate local checkout at the intended public commit. From the catalog root run `python3 tools/pin.py adler2 ../adler2-rattle //adler2:adler2`. The command prints a candidate record from Git objects. Its simple rule matching needs human review. Confirm the URL, commit, public target and proof notes before merging.

```sh
python3 .github/scripts/check-readme.py
.venv/bin/python -m unittest discover -v tools/tests
git diff --check
```

Without the SDK the MCP test skips. On a trusted x86-64 Linux host, run `bash tools/tests/smoke.sh /absolute/path/to/rattle/rattle` for a real binary and library build, dependency import and deliberate proof failure. Project files and upstream dependencies are code inputs. Run Bazel only in a trusted build environment. This tool does no proof checking itself. The research libraries are unaudited.
