// Package catalog bundles the same sources and pins as the checkout CLI.
package catalog

import "embed"

// Snapshot contains only the files needed by rattle-pkg at runtime.
//
//go:embed README.md tools/packages.json tools/rattle_pkg/*.py
var Snapshot embed.FS
