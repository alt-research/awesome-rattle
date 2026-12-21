---
name: rattle-packages
description: Find Rattle packages, inspect proof scope, and manage pinned Bazel dependencies and library skills using the Awesome Rattle catalog.
---

Use `tools/rattle-pkg` in an [Awesome Rattle checkout](https://github.com/alt-research/awesome-rattle). Set `pkg` to the absolute path of that executable. If only the MCP server is connected, use `rattle_search`, `rattle_info`, `rattle_plan` and `rattle_skill` for read-only work.

1. Search by purpose with `"$pkg" --json search --kind library QUERY`. Check the candidate's `info NAME` and read the linked SOUNDNESS notes for the selected revision. Match the exact API and property to the task. Catalog labels can describe a subset of the crate. Mention any missing behavior.
2. Preview pins and build labels with `"$pkg" plan NAME ...`. For an existing project check its MODULE.bazel for overlapping dependencies and overrides. Keep the root Rattle toolchain selection intact.
3. For requested changes, use `"$pkg" --project DIR init` once, then `"$pkg" --project DIR add NAME ...`. New projects can pass `--rattle PATH` to init. The path points to the compiler's inner rattle directory relative to DIR. Put each printed label in the consuming target's deps.
4. Use `check` to catch drift. Review manual manifest edits before `sync`, which rewrites the generated declarations. Use `update NAME` for a requested revision refresh. Compare old and new contracts before accepting changes.
5. Review the project diff, including the lock and generated files. Build affected targets with Bazel in a supported environment when permitted. Report the build result separately from the catalog label and lock consistency.

For library skills, `skill NAME` shows the pinned file and expected digest. Review the content before an authorized `skill NAME --install DIR`. The directory is the parent of the new skill folder.

For managed dependencies skip any manual clone, bazel_dep or local_path_override steps in a library skill. Keep the generated dependency and use its API and proof guidance.
