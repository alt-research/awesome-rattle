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
