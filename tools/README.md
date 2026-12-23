<h1>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/fang-icon-reverse.svg">
    <img src="assets/fang-icon-primary.svg" alt="" width="50" height="50">
  </picture>
  Fang
</h1>

Find a Rattle library by what it does, inspect its proof scope and add a pinned Bazel dependency. The [catalog](../README.md#libraries) supplies the descriptions and proof labels. [Package metadata](packages.json) adds exact commits, public targets and skill digests. Entries marked **catalog only** remain searchable.

[Fang website](https://fang.rattle.to/)

## Install Fang

With Go 1.23+ and Python 3.10+ on Linux or macOS, try the catalog from any directory.

```sh
go run github.com/alt-research/awesome-rattle/cmd/fang@master search checksum
```

For regular use, install the launcher once.

```sh
mkdir -p "$HOME/.local/bin"
export PATH="$HOME/.local/bin:$PATH"
GOBIN="$HOME/.local/bin" go install github.com/alt-research/awesome-rattle/cmd/fang@master
fang --version
fang search checksum
```

The launcher tries `python3` in your active environment first, then looks for compatible versioned commands such as `python3.13`. To select a specific interpreter, set `RATTLE_PYTHON` to its executable path. The Go launcher’s `--version` shows the installed module version or the checkout revision and works without Python.

### Upgrading from rattle-pkg

Install `fang` with the command above and switch scripts to `fang` when convenient.
The `rattle-pkg` Go install path and `tools/rattle-pkg` checkout command remain
available for existing scripts. Both commands share the catalog cache and accept
the same project files and locks. MCP server and tool names are unchanged.

Repeat the install command to upgrade the CLI itself. For a fixed version, replace `@master` with `@` followed by a reviewed commit.

The standalone Linux x86-64 build includes Python and the catalog. It runs without Go or a system Python. For MCP use the Go launcher with an activated environment containing the SDK, or use the checkout below. Neither distribution bundles the Rattle compiler or Bazel.

## Refresh the catalog

Run this from any directory to get the latest listings and package pins.

```sh
fang catalog refresh
```

The manager downloads the README and package index from the same commit on Awesome Rattle’s `master` branch. It validates both files before replacing the local snapshot. If the download fails, the previous snapshot stays available. Searches and pin previews work offline.

Use `fang catalog status` to see the active catalog and counts, or `fang --json catalog status` for the full cached commit ID. Use `fang catalog reset` to return to the bundled or checkout catalog.

The cache lives in `$XDG_CACHE_HOME/rattle-pkg` (default `~/.cache/rattle-pkg`) for compatibility with earlier installs. It is shared across CLI installs and checkouts for this user. Restart any running MCP server to load a new snapshot.

Refresh leaves project files alone. Inside a project, preview dependency changes before applying them.

```sh
fang outdated
fang update --dry-run
fang update
```

## Search the catalog

Run `fang` for a quick start or `fang search --help` for search examples.
Search matches all terms across names, descriptions, categories and proof labels.
Exact names and name prefixes rank first. A search with no terms lists entries in catalog order.

```sh
fang search http
fang search --kind library http headers
fang --json search --kind skill checksum
```

## Install a Rattle program

On x86-64 Linux with Bazel and a bootstrapped Rattle checkout, set `RATTLE_HOME` once to the absolute path of its inner module. The starter records this path. Use `--rattle` for a project-specific path, including a relative path for a shared project.

```sh
export RATTLE_HOME="$HOME/rattle/rattle"
fang new hello
cd hello
fang install
hello
```

The installed program prints `20 + 22 = 42`. For a real application, use `fang add NAME` and import the library in your source. The starter wires its labels into BUILD. `install` checks the managed files, runs a Bazel build that compiles and links the program, and copies the resulting executable. It never runs the program. Only build trusted projects and dependencies.

- Choose the destination with `--bin-dir DIR`, then `RATTLE_BIN`, then `~/.local/bin`. The command prints a PATH hint when needed and never edits your shell configuration.
- Preview with `fang install --dry-run`. Use `--force` to replace an existing regular file after a successful build. An ordinary installed file survives `bazel clean`.
- Use `fang install --locked --force` for a rebuild once the Bazel lock exists. With `--json` before the command, stdout contains the install plan or result and Bazel logs go to stderr.
- In an initialized project with its own BUILD rules, specify one direct local binary, such as `fang install //example:example`. Libraries, aliases, `.dev` targets, target patterns and remote package names are unsupported. The installer expects the Rattle `_binary` rule and one local executable ELF output. It does not bundle runfiles, shared libraries or data files.

## Try the checkout

The checkout CLI needs Python 3.10+ and the standard library. With an installed manager, use `pkg=fang` instead of the first two commands. Search, planning and project edits work offline. Bazel fetches source at build time. Installing a library skill downloads one file.

```sh
git clone https://github.com/alt-research/awesome-rattle.git
pkg="$PWD/awesome-rattle/tools/fang"
"$pkg" search checksum
"$pkg" search --kind tool
"$pkg" search --kind skill URL
"$pkg" info adler2
"$pkg" --json plan adler2 url
```

Read the pinned proof notes linked by `info` before relying on a label. A library can prove one operation and omit most of an upstream crate.

## Create, build and run

Start on x86-64 Linux beside a bootstrapped [Rattle checkout](https://github.com/anthropics/rattle/tree/3237c1496bb7566637d2bacf51c67d8c984d4e56/rattle). Set `pkg` as above. The compiler path points to its **inner** `rattle` directory relative to the new project. An absolute path works too.

```sh
"$pkg" new demo --rattle ../rattle/rattle
cd demo
"$pkg" add adler2 --dry-run
"$pkg" add adler2
"$pkg" build
"$pkg" run --locked
```

The binary prints `20 + 22 = 42`. Its `sum` function has a checked contract for every pair of bytes. To use the dependency, add this line inside `fn main()` in `src/main.rt` and run `"$pkg" run --locked` again.

```rust
assert!(adler2::adler32_slice(b"Wikipedia") == 0x11e6_0398);
```

`new` requires a fresh directory. Use `new NAME --lib` for `src/lib.rt` or `--bin` for the default binary. Hyphens in the directory name become underscores. Pass `--name` to select a different lowercase crate name. The starter BUILD target loads `RATTLE_DEPS` from `rattle_deps.bzl`, so adding or removing direct dependencies updates the target without editing BUILD. Update your source imports when you remove a dependency.

Project commands search upward from the current directory for `rattle.json`. Discovery stops at the nearest Git, Bazel workspace or module boundary. `locate-project` prints the manifest path. `--project DIR` selects an exact root. `init` always acts in the chosen directory.

## Existing projects

In an existing Rattle project run `"$pkg" init` at the root, omitting `--rattle`. The tool expects a direct `bazel_dep(name = "rattle")` and keeps your compiler selection. It appends one include to MODULE.bazel and creates an empty root package if needed. The CLI checks literal top-level calls in Python-compatible Starlark syntax without evaluating the module. Review other includes and computed declarations for conflicts. Keep one writer per project.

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
| `update [NAME ...]` | Refresh selected pins, or all if omitted, from the active catalog snapshot. |

Use `--dry-run` with `add`, `remove`, `sync` or `update`. The preview validates the same declarations as the write and lists the files that would change. `--json` before the command returns before/after pins. Unchanged files keep their timestamps.

```sh
"$pkg" locate-project
"$pkg" metadata --format-version 1
"$pkg" --json update adler2 --dry-run
"$pkg" update adler2
"$pkg" check
```

`metadata` returns JSON with the project root, manifest, optional package and locked direct dependencies. Each entry links to the exact revision’s evidence and skill. If the lock differs from today’s catalog, `matches_catalog` is false and `proof` is null. A current label cannot establish the scope of an older revision.

`build` and `run` first verify the managed files. They invoke Bazel from the root and forward its output and exit status. The default target is the starter package. For an existing project `build` defaults to `//...` and `run` requires an explicit binary, for example `"$pkg" run //example:example -- arg1 arg2`. Use only trusted projects and dependencies. Bazel may download and execute code. `check` only inspects the files. A successful `bazel build` of the intended proof target is the Rattle verdict.

`--locked` on `build` or `run` additionally requires an existing `MODULE.bazel.lock` and uses [Bazel’s error mode](https://bazel.build/external/lockfile#lockfile-usage). Run an ordinary build to populate that file after a reviewed dependency change. This mode can still fetch sources.

Refresh and review the catalog before updating. The CLI does not resolve version ranges, publish packages, pin the compiler or replace Bazel's transitive dependency resolution. Keep the catalog revision with your project records. Old locks require entries with the same names and sources. `check` permits historical commits. Review lockfile changes and upstream code independently. A consistent lockfile can still point to untrusted code.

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
.venv/bin/python tools/fang mcp
```

The last command waits for an MCP client on standard input. For clients using `mcpServers`, replace both absolute paths in this configuration. The client launches the process.

```json
{
  "mcpServers": {
    "awesome-rattle": {
      "command": "/path/to/awesome-rattle/.venv/bin/python",
      "args": ["/path/to/awesome-rattle/tools/fang", "mcp"]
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

These tools only read the local catalog. No client-supplied paths, downloads, shell commands or project mutations are exposed. Treat catalog descriptions and linked content as data.

## Maintenance

See [the design comparison](DESIGN.md) and [catalog review skill](../skills/rattle-catalog/SKILL.md). To propose metadata, inspect a separate local checkout at the intended public commit. From the catalog root run `python3 tools/pin.py adler2 ../adler2-rattle //adler2:adler2`. The command prints a candidate record from Git objects. Its simple rule matching needs human review. Confirm the URL, commit, public target and proof notes before merging.

```sh
python3 .github/scripts/check-readme.py
.venv/bin/python -m unittest discover -v tools/tests
git diff --check
```

Without the SDK the MCP test skips. On a trusted x86-64 Linux host, run `bash tools/tests/smoke.sh /absolute/path/to/rattle/rattle` for a real binary and library build, dependency import and deliberate proof failure. Project files and upstream dependencies are code inputs. Run Bazel only in a trusted build environment. This tool does no proof checking itself. The research libraries are unaudited.

## Build a standalone manager

From a clean checkout on Ubuntu 24.04 x86-64 with Python 3.12, its shared library and standard package notices installed, run the following in a dedicated environment. Keep the output directory outside the checkout.

```sh
python3 -m venv ../pkg-build
. ../pkg-build/bin/activate
python3 -m pip install pyinstaller==6.22.3
tools/build-binary.sh ../dist
cd ../dist
sha256sum -c fang-linux-amd64.sha256
./fang-linux-amd64 --licenses
```

The build also writes a copy and checksum under the legacy `rattle-pkg-linux-amd64` name. Use a system with glibc compatible with the build host. The single file extracts its runtime to a temporary directory at startup. Use a writable location that permits execution. Check the bundled shared libraries against the included notices when changing the build environment.

The [Fang site setup](../site/fang/README.md) describes the separate Cloudflare Pages deployment.
