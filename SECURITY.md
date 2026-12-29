# Reporting a security vulnerability

Use [GitHub private vulnerability reporting](https://github.com/alt-research/awesome-rattle/security/advisories/new) for issues in Fang, the package index, or the Awesome Rattle site. Include the Fang version, the active catalog revision from `fang --json catalog status`, and the affected command or file. Remove credentials and personal data from any logs.

Report vulnerabilities in cataloged libraries to their upstream maintainers. Use the private channel above if a Fang pin or catalog listing needs a security-related change.

Fang uses GitHub’s commit signature verification before accepting a live catalog update. A catalog pin identifies a dependency revision. A build still relies on trusted project files, dependencies, Bazel, and the selected Rattle toolchain.
