---
name: rattle-catalog
description: Review an Awesome Rattle library listing, add a package pin, or refresh package metadata and proof evidence after an upstream change.
---

Work in the [Awesome Rattle repository](https://github.com/alt-research/awesome-rattle). Read AGENTS.md and CONTRIBUTING.md. Use the README for descriptions and proof labels, and tools/packages.json for reproducible installation metadata.

- Verify the public repository owner, full commit ID, license, compiler requirements, and code at that commit. Read the actual contracts, proof notes and tests. Identify the proved property, tested behavior, and omissions. Record the distinction in the PR. A changed target or a broader README claim warrants another review.
- For an eligible library use `python3 tools/pin.py NAME CHECKOUT //package:target` with a separate checkout at the reviewed commit. Check the printed JSON against the public repository. Copy only that entry into tools/packages.json in sorted order. The script reads Git blobs without running the package. Confirm public visibility of the specific target and inspect the skill text separately.
- Keep a library searchable without a pin if the module, skill, public target, or proof notes are missing. Avoid changing an existing source URL under a locked name. Assess migration for existing projects before removing a pin.
- Run `python3 .github/scripts/check-readme.py`, `python3 -m unittest discover -v tools/tests`, `tools/rattle-pkg plan NAME` for pinned entries, and `git diff --check`. For a new pin, build a consumer using the emitted label on a supported Rattle toolchain. State exactly which revisions and checks succeeded.
