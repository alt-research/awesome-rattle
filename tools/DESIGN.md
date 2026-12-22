# Choosing a package workflow for Awesome Rattle

The common question in this catalog is whether an existing library proves the property a project needs. The workflow starts with discovery and links the specific revision's proof notes to a dependency preview.

| Project | Relevant design | Choice here |
| --- | --- | --- |
| [Rattle](https://github.com/anthropics/rattle/tree/3237c1496bb7566637d2bacf51c67d8c984d4e56/rattle) | The upstream build uses Bazel and a bootstrapped toolchain. | Keep the compiler under the root project's control. |
| [Cargo](https://doc.rust-lang.org/cargo/guide/cargo-toml-vs-cargo-lock.html) | Separates requested dependencies from resolved versions. | Keep names in a small manifest and exact direct revisions in a separate lock. An explicit update changes existing pins. |
| [Bazel modules](https://bazel.build/external/module) | Root overrides control where Bazel obtains modules. | Generate an included file of direct dependencies and Git overrides. Bazel owns fetching and graph resolution. |
| [rtly](https://github.com/rattlery/rtly) | Provides publishing, signed-log checks, a cache and Bazel integration. | Use rtly when registry publication or its signed log matters. This catalog can point directly at existing public Git commits. |
| [Maraca](https://github.com/apenugon/maraca) | Offers a registry, native build driver and proof-aware lock and comparison tools. | Keep upstream contracts and evidence linked. This index makes no judgment about whether an upgrade preserves a contract. |
| [MCP tools](https://modelcontextprotocol.io/specification/2025-11-25/server/tools) | Clients can discover typed operations and receive structured results. | Share one search and planning implementation across the CLI and stdio. Keep file writes and skill installation in explicit CLI commands. |

The README is the editorial source. The package index is a reviewed overlay. A library can appear in the catalog without installation metadata. A public URL and a commit pin alone do not attest to authorship, safety, license compatibility or the correctness of a proof. Inspect the selected code, build it with the intended compiler and review the exact contracts and assumptions.

The initial implementation supports a single public target per package and one revision per module. It has no accounts, upload endpoint, background service or registry credentials. The stdio server can operate offline. Project builds still need Bazel's dependencies or a populated cache.

## What carries over from Cargo

- [New packages](https://doc.rust-lang.org/cargo/commands/cargo-new.html) start with a binary or library. The Rattle starter includes a total function, a postcondition and its proof setup. Only the starter opts into automatic target wiring. Existing Bazel projects can have many targets with different dependencies.
- [Manifest discovery](https://doc.rust-lang.org/cargo/commands/cargo-locate-project.html) works inside source directories. Here a nested repository or Bazel project bounds the search. Explicit project paths never walk upward.
- [Conservative updates](https://doc.rust-lang.org/cargo/commands/cargo-update.html) preserve unrelated pins. Previewing and committing use the same validation and rendering path. The manager selects reviewed Git revisions from the catalog. Bazel still resolves the transitive graph.
- [Versioned metadata](https://doc.rust-lang.org/cargo/commands/cargo-metadata.html) serves editors and automation. The CLI uses the project lock and reports missing proof labels on historical pins. MCP has no project filesystem access and describes the current catalog only.
- [Locked builds](https://doc.rust-lang.org/cargo/commands/cargo-build.html) matter at two levels. The CLI checks the Rattle lock on every invocation of build or run. The additional locked flag makes Bazel check its own resolution data. Neither file captures the entire compiler environment or certifies a proof.

## Installing commands

[Go install](https://go.dev/ref/mod#go-install) can fetch a command at a revision independently of the caller's project. Here the Go module embeds the CLI sources and both catalog inputs in the same revision. A private temporary directory lets the same Python loader and optional MCP server work from a checkout or an installed snapshot. The standalone Linux distribution freezes the CLI with its interpreter.

For a user's Rattle binary, `install` uses one Bazel build and its [build event stream](https://bazel.build/remote/bep). Following the selected target's output group avoids looking for stale binaries by name or relying on convenience symlinks. The installer stages a copy next to the destination before publishing it. Neither a rule name nor a file signature authenticates a toolchain. Use trusted BUILD files, settings and caches.
