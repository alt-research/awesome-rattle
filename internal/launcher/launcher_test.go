package launcher

import (
	"bytes"
	"encoding/json"
	"os"
	"os/exec"
	"path/filepath"
	"strings"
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
	t.Setenv("XDG_CACHE_HOME", t.TempDir())
	t.Setenv("PYTHONPATH", root)
	t.Setenv("RATTLE_PYTHON", "")

	var stdout, stderr bytes.Buffer
	if err := run("fang", []string{"--json", "info", "adler2"}, &stdout, &stderr); err != nil {
		t.Fatalf("%v: %s", err, &stderr)
	}
	var info struct{ Name, Revision string }
	if err := json.Unmarshal(stdout.Bytes(), &info); err != nil || info.Name != "adler2-rattle" || len(info.Revision) != 40 {
		t.Fatalf("bad embedded catalog response: %s", &stdout)
	}
	err = run("fang", []string{"invalid-command"}, &stdout, &stderr)
	if exit, ok := err.(*exec.ExitError); !ok || exit.ExitCode() != 2 {
		t.Fatalf("expected argparse exit 2, got %v: %s", err, &stderr)
	}
	if files, err := os.ReadDir(tmp); err != nil || len(files) != 0 {
		t.Fatalf("temporary files remain: %v (%v)", files, err)
	}
}

func stubPython(t *testing.T, dir, name, version string) string {
	t.Helper()
	path := filepath.Join(dir, name)
	if err := os.WriteFile(path, []byte("#!/bin/sh\nprintf '%s\\n' '"+version+"'\n"), 0700); err != nil {
		t.Fatal(err)
	}
	return path
}

func TestFindPython(t *testing.T) {
	dir := t.TempDir()
	t.Setenv("PATH", dir)
	t.Setenv("RATTLE_PYTHON", "")
	primary := stubPython(t, dir, "python3", "3.9.6")

	if _, err := findPython(); err == nil || !strings.Contains(err.Error(), "3.9.6") || !strings.Contains(err.Error(), "RATTLE_PYTHON") {
		t.Fatalf("expected an actionable error for Python 3.9.6, got %v", err)
	}

	fallback := stubPython(t, dir, "python3.13", "3.13.1")
	if got, err := findPython(); err != nil || got != fallback {
		t.Fatalf("expected compatible fallback %q, got %q (%v)", fallback, got, err)
	}

	t.Setenv("RATTLE_PYTHON", primary)
	if _, err := findPython(); err == nil || !strings.Contains(err.Error(), "RATTLE_PYTHON") {
		t.Fatalf("expected an error for the explicit incompatible interpreter, got %v", err)
	}

	stubPython(t, dir, "python3", "3.12.8")
	t.Setenv("RATTLE_PYTHON", "")
	if got, err := findPython(); err != nil || got != primary {
		t.Fatalf("expected active python3 %q, got %q (%v)", primary, got, err)
	}

	t.Setenv("RATTLE_PYTHON", fallback)
	if got, err := findPython(); err != nil || got != fallback {
		t.Fatalf("expected explicit override %q, got %q (%v)", fallback, got, err)
	}
}

func TestVersionWithoutPython(t *testing.T) {
	t.Setenv("PATH", t.TempDir())
	t.Setenv("RATTLE_PYTHON", "")
	for _, prog := range []string{"fang", "rattle-pkg"} {
		t.Run(prog, func(t *testing.T) {
			var stdout, stderr bytes.Buffer
			if err := run(prog, []string{"--version"}, &stdout, &stderr); err != nil {
				t.Fatalf("version check required Python: %v", err)
			}
			if !strings.HasPrefix(stdout.String(), prog+" ") || stderr.Len() != 0 {
				t.Fatalf("unexpected version output: %q (%q)", stdout.String(), stderr.String())
			}
		})
	}
}
