package main

import (
	"bytes"
	"encoding/json"
	"os"
	"os/exec"
	"path/filepath"
	"testing"
)

func TestInstalledCLI(t *testing.T) {
	// Deliberately run outside the checkout with an import trap.
	root := t.TempDir()
	if err := os.WriteFile(filepath.Join(root, "rattle_pkg.py"), []byte("raise SystemExit(77)"), 0600); err != nil {
		t.Fatal(err)
	}
	cwd, err := os.Getwd()
	if err != nil {
		t.Fatal(err)
	}
	if err := os.Chdir(root); err != nil {
		t.Fatal(err)
	}
	defer os.Chdir(cwd)
	tmp := t.TempDir()
	t.Setenv("TMPDIR", tmp)
	t.Setenv("PYTHONPATH", root)

	var stdout, stderr bytes.Buffer
	if err := run([]string{"--json", "info", "adler2"}, &stdout, &stderr); err != nil {
		t.Fatalf("%v: %s", err, &stderr)
	}
	var info struct{ Name, Revision string }
	if err := json.Unmarshal(stdout.Bytes(), &info); err != nil || info.Name != "adler2-rattle" || len(info.Revision) != 40 {
		t.Fatalf("bad embedded catalog response: %s", &stdout)
	}
	err = run([]string{"invalid-command"}, &stdout, &stderr)
	if exit, ok := err.(*exec.ExitError); !ok || exit.ExitCode() != 2 {
		t.Fatalf("expected argparse exit 2, got %v: %s", err, &stderr)
	}
	if files, err := os.ReadDir(tmp); err != nil || len(files) != 0 {
		t.Fatalf("temporary files remain: %v (%v)", files, err)
	}
}
