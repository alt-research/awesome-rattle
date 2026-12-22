---
name: rattle-packages
description: Find Rattle packages, inspect proof scope, and manage pinned Bazel dependencies and library skills using the Awesome Rattle catalog.
---

Use `rattle-pkg` on PATH or `tools/rattle-pkg` in an [Awesome Rattle checkout](https://github.com/alt-research/awesome-rattle). Set `pkg` to that command. Use `"$pkg" catalog status` to inspect the active snapshot. When the user requests a catalog refresh, run `"$pkg" catalog refresh`. Refresh leaves project pins alone. Restart an existing MCP session to load the new snapshot. The standalone Linux CLI omits MCP. If only the MCP server is connected, use `rattle_search`, `rattle_info`, `rattle_plan`, `rattle_skill` and `rattle_metadata` for read-only catalog work. MCP cannot inspect a project lock.

1. Search by purpose with `"$pkg" --json search --kind library QUERY`. Check the candidate's `info NAME` and read the linked SOUNDNESS notes for the selected revision. Match the exact API and property to the task. Catalog labels can describe a subset of the crate. Mention any missing behavior.
2. Preview pins and build labels with `"$pkg" plan NAME ...`. For an existing project check its MODULE.bazel for overlapping dependencies and overrides. Keep the root Rattle toolchain selection intact.
3. Locate an existing project with `"$pkg" locate-project`. To create one, use `"$pkg" new DIR --rattle PATH` with optional `--lib`. PATH points to the inner compiler directory relative to DIR. Omit the flag if `RATTLE_HOME` already points to the absolute inner module. For an existing unmanaged Bazel project, use `"$pkg" --project DIR init` at its root. Preserve custom BUILD rules.
4. Preview changes with `"$pkg" --project DIR add NAME --dry-run`. After reviewing the selected pins, repeat without `--dry-run` for a requested edit. The starter wires dependencies through `rattle_deps.bzl`. For existing targets, add the labels to the appropriate `deps` manually.
5. Use `metadata --format-version 1` for the locked targets and proof links. If `matches_catalog` is false, inspect the historical proof notes. Preview `sync`, `remove NAME` and `update NAME` with `--dry-run`. Review the complete diff and compare old and new contracts before accepting updates.
6. Run `check` for consistency. In a trusted Linux environment use `build` for the Rattle verdict and `run` for binary behavior. Use `--locked` when Bazel's lockfile is also current. Keep build results separate from catalog labels and file consistency.
7. To install a local application, preview `install --dry-run`, then run `install` with optional `--locked` or `--bin-dir DIR`. Use an explicit `//path:name` for an existing project. The checked build links the binary and the installer copies it to `RATTLE_BIN` or `~/.local/bin` by default. Only use `--force` for an intended replacement. Libraries belong in `add`.

For library skills, `skill NAME` shows the pinned file and expected digest. Review the content before an authorized `skill NAME --install DIR`. The directory is the parent of the new skill folder.

For managed dependencies skip any manual clone, bazel_dep or local_path_override steps in a library skill. Keep the generated dependency and use its API and proof guidance.
