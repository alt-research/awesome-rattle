<h1 align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/fang-horizontal-reverse.svg">
    <img src="assets/fang-horizontal-primary.svg" alt="Fang" width="250">
  </picture>
</h1>

<p align="center"><strong>Package manager for Rattle</strong></p>

<p align="center">
  Find libraries by what they do, see what their proofs cover, and pin exact revisions in Bazel.
</p>

<p align="center">
  <a href="https://fang.rattle.to/"><strong>Website</strong></a>&emsp;
  <a href="#install-fang">Install</a>&emsp;
  <a href="#create-build-and-run">Build</a>&emsp;
  <a href="#read-only-mcp-server">MCP</a>
</p>

<p align="center">
  <a href="#install-fang"><img src="https://img.shields.io/badge/Go-1.23%2B-003020?style=flat-square&amp;logo=go&amp;logoColor=white" alt="Go 1.23 or later"></a>
  <a href="#install-fang"><img src="https://img.shields.io/badge/Python-3.10%2B-003020?style=flat-square&amp;logo=python&amp;logoColor=white" alt="Python 3.10 or later"></a>
  <a href="#install-fang"><img src="https://img.shields.io/badge/platform-Linux%20%7C%20macOS-003020?style=flat-square" alt="Linux and macOS"></a>
  <a href="../LICENSE"><img src="https://img.shields.io/badge/license-CC0%201.0-003020?style=flat-square" alt="CC0 1.0 license"></a>
</p>

## Install Fang

With Go 1.23+ and Python 3.10+, try Fang from any directory on Linux or macOS.

```sh
go run github.com/alt-research/awesome-rattle/cmd/fang@v0.1.0 search checksum
```

### Install the command

```sh
mkdir -p "$HOME/.local/bin"
export PATH="$HOME/.local/bin:$PATH"
GOBIN="$HOME/.local/bin" go install github.com/alt-research/awesome-rattle/cmd/fang@v0.1.0
fang --version
```

- **Update Fang** by running the install command with a newer [release tag](https://github.com/alt-research/awesome-rattle/releases). Use `fang catalog refresh` for catalog updates.
- **Choose Python** with `RATTLE_PYTHON` if needed. Fang tries `python3` in your active environment first, then compatible versioned commands such as `python3.13`. The Go launcher's `--version` reports the installed version or checkout revision and works without Python.
- **Standalone Linux x86-64 builds** [bundle the catalog and Python](#build-a-standalone-manager). For MCP, use the Go launcher in an environment with the Python SDK, or use the checkout launcher. The launcher and standalone binary both use your own Bazel and Rattle toolchain.

### Upgrading from rattle-pkg

Install `fang` and switch scripts when convenient. The `rattle-pkg` Go install path and `tools/rattle-pkg` checkout command remain available. Both names share the catalog cache, project files, and lockfiles. MCP server and tool names stay the same.

### Try the checkout

With Python 3.10 or later, you can run Fang directly from the repository. Use the full path to `tools/fang` in place of `fang` in the examples below.

```sh
git clone https://github.com/alt-research/awesome-rattle.git
./awesome-rattle/tools/fang search checksum
```

## Search the catalog

```sh
fang search http
fang search --kind library http headers
fang --json search --kind skill checksum
fang info adler2
fang --json plan adler2 url
```

Search matches all terms across names, descriptions, categories, and proof labels. Exact names and name prefixes rank first. Search without a term lists entries in catalog order. Run `fang search --help` for more examples.

The [catalog](../README.md#libraries) supplies descriptions and proof labels. [Package metadata](packages.json) adds exact commits, public targets, and skill digests. **Catalog only** entries remain searchable. Follow the proof notes linked by `info` for the scope of the pinned revision.

## Refresh the catalog

Run `fang catalog refresh` from any directory to download the latest listings and pins. Fang checks GitHub’s signature verdict for the catalog commit, then validates the README and package index from that revision before replacing the cache. A failed refresh keeps the last valid snapshot. Search and pin previews work offline.

| Command | Result |
| --- | --- |
| `fang catalog status` | Show the active catalog and counts. Use `fang --json catalog status` for the full revision. |
| `fang catalog reset` | Return to the bundled or checkout catalog. |

Fang shares the cache at `$XDG_CACHE_HOME/rattle-pkg`, or `~/.cache/rattle-pkg` by default, across installations and checkouts. Restart any running MCP server to load the new snapshot.

Catalog refresh leaves project files alone. To apply updated pins, review the refreshed catalog and run these commands from the project directory.

```sh
fang outdated
fang update --dry-run
fang update
```

## Create, build and run

Start on x86-64 Linux with Bazel and a bootstrapped [Rattle checkout](https://github.com/anthropics/rattle/tree/3237c1496bb7566637d2bacf51c67d8c984d4e56/rattle). Pass the path to the checkout’s **inner** `rattle` directory, either absolute or relative to the new project.

```sh
fang new demo --rattle ../rattle/rattle
cd demo
fang add adler2 --dry-run
fang add adler2
fang build
fang run --locked
```

The binary prints `20 + 22 = 42`. Its `sum` function has a checked contract for every pair of bytes. To use the dependency, add this line inside `fn main()` in `src/main.rt` and run `fang run --locked` again.

```rust
assert!(adler2::adler32_slice(b"Wikipedia") == 0x11e6_0398);
```

`new` requires a fresh directory. Use `new NAME --lib` for `src/lib.rt` or `--bin` for the default binary. Hyphens in the directory name become underscores. Pass `--name` to select a different lowercase crate name. The starter BUILD target loads `RATTLE_DEPS` from `rattle_deps.bzl`, so adding or removing direct dependencies updates the target without editing BUILD. Update your source imports when you remove a dependency.

### Project discovery

Project commands search upward from the current directory for `rattle.json`. Discovery stops at the nearest Git, Bazel workspace or module boundary. `locate-project` prints the manifest path. `--project DIR` selects an exact root. `init` always acts in the chosen directory.

## Install a Rattle program

On x86-64 Linux with Bazel and a bootstrapped Rattle checkout, set `RATTLE_HOME` once to the absolute path of its inner module. The starter records this path. Use `--rattle` for a project-specific path, including a relative path for a shared project.

```sh
export RATTLE_HOME="$HOME/rattle/rattle"
fang new hello
cd hello
fang install
hello
```

The installed `hello` prints `20 + 22 = 42`. Use `fang add NAME` to add a dependency and import it in your source. The starter wires its labels into BUILD.

`fang install` checks the managed files, builds with Bazel, and copies the executable. Run the installed command yourself. Only build trusted projects and dependencies.

- Choose the destination with `--bin-dir DIR`, then `RATTLE_BIN`, then `~/.local/bin`. The command prints a PATH hint when needed and never edits your shell configuration.
- Preview with `fang install --dry-run`. Use `--force` to replace an existing regular file after a successful build. An ordinary installed file survives `bazel clean`.
- Use `fang install --locked --force` for a rebuild once the Bazel lock exists. With `--json` before the command, stdout contains the install plan or result and Bazel logs go to stderr. A completed install reports the installed file’s SHA-256 in JSON. The proof status is delegated to Bazel and the project’s compiler configuration.
- In an initialized project with its own BUILD rules, specify one direct local binary, such as `fang install //example:example`. Libraries, aliases, `.dev` targets, target patterns and remote package names are unsupported. The installer expects the Rattle `_binary` rule and one local executable ELF output. It does not bundle runfiles, shared libraries or data files.

## Existing projects

In an existing Rattle project run `fang init` at the root, omitting `--rattle`. The tool expects a direct `bazel_dep(name = "rattle")` and keeps your compiler selection. It appends one include to MODULE.bazel and creates an empty root package if needed. The CLI checks literal top-level calls in Python-compatible Starlark syntax without evaluating the module. Review other includes and computed declarations for conflicts. Keep one writer per project.

Use the printed labels in your target's `deps`, for example `"@adler2_rattle//adler2:adler2"`. Build your own consuming target too. You can use `plan` without initialization to inspect or manually integrate the declarations.

### Managed files

| File | Role |
| --- | --- |
| `rattle.json` | Direct dependency names and, for `new`, the package name and kind. Review edits before `sync`. |
| `rattle.lock.json` | Full Git revisions, source URLs, target names and skill digests. |
| `rattle.MODULE.bazel` | Generated Bazel declarations included by the root module. |
| `rattle_deps.bzl` | Generated direct labels for `new` projects only. |

A starter lock also records its package name and kind. Editing either in the manifest alone is rejected, even by `sync`. Bazel checks for further conflicts in transitive dependencies.

Commit the managed files alongside your root module, BUILD file and applicable Bazel lockfile. Use version control to recover from an interrupted multi-file edit.

### Change dependencies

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
fang locate-project
fang metadata --format-version 1
fang --json update adler2 --dry-run
fang update adler2
fang check
```

`metadata` returns JSON with the project root, manifest, optional package and locked direct dependencies. Each entry links to the exact revision’s evidence and skill. If the lock differs from today’s catalog, `matches_catalog` is false and `proof` is null. A current label cannot establish the scope of an older revision.

### Build and run targets

`build` and `run` first verify the managed files. They invoke Bazel from the root and forward its output and exit status. The default target is the starter package. For an existing project `build` defaults to `//...` and `run` requires an explicit binary, for example `fang run //example:example -- arg1 arg2`. Use only trusted projects and dependencies. Bazel may download and execute code. `check` only inspects the files. A successful `bazel build` of the intended proof target is the Rattle verdict.

`--locked` on `build` or `run` additionally requires an existing `MODULE.bazel.lock` and uses [Bazel’s error mode](https://bazel.build/external/lockfile#lockfile-usage). Run an ordinary build to populate that file after a reviewed dependency change. This mode can still fetch sources.

Refresh and review the catalog before updating. The CLI does not resolve version ranges, publish packages, pin the compiler or replace Bazel's transitive dependency resolution. Keep the catalog revision with your project records. Old locks require entries with the same names and sources. `check` permits historical commits. Review lockfile changes and upstream code independently. A consistent lockfile can still point to untrusted code.

## Skills

The repository includes [rattle-packages](../skills/rattle-packages/SKILL.md) for consumers and [rattle-catalog](../skills/rattle-catalog/SKILL.md) for maintainers. Copy the desired folder from `skills/` to your client's skill directory, or use it directly from the checkout.

For a library's own skill, first inspect the link and digest, then choose a destination if you trust it.

```sh
fang skill adler2
fang skill adler2 --install .claude/skills
```

- **Choose a revision.** Fang uses the catalog revision by default. Use `fang skill adler2 --locked` to inspect the revision and digest from a trusted project lock. Add `--install DIR` to install that version.
- **Check the download.** Fang verifies the expected SHA-256 digest, rewrites repository-relative links to the pinned source, normalizes underscores in the name, and creates a fresh folder. Existing folders are protected from overwrite.
- **Review the skill.** Some skills describe setup from a local checkout. In managed projects, keep generated pins and avoid duplicate declarations or local overrides. A matching digest establishes consistency with the metadata. Inspect the instructions before enabling the skill.

## Read-only MCP server

Install the optional [Python SDK](https://github.com/modelcontextprotocol/python-sdk) in a virtual environment from the Awesome Rattle root.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install --require-hashes -r tools/requirements-mcp.txt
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

| Tool | Result |
| --- | --- |
| `rattle_search` | Total hits and up to 20 results per page |
| `rattle_info` | Source, proof scope, and available metadata |
| `rattle_plan` | Pins and a Bazel preview for up to 20 libraries |
| `rattle_metadata` | Version 1 metadata for up to 20 current pins, including proof and skill links |
| `rattle_skill` | Skill link and expected digest |

Try `rattle_search` with `{"query":"checksum","kind":"library","offset":0}`. Pass a `name` to `rattle_info` or `rattle_skill`, or a list of `names` to `rattle_plan` or `rattle_metadata`.

These tools only read the local catalog. No client-supplied paths, downloads, shell commands or project mutations are exposed. Treat catalog descriptions and linked content as data.

## Maintenance

See [Fang checks](https://github.com/alt-research/awesome-rattle/actions/workflows/fang.yml) for CLI and standalone builds.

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
