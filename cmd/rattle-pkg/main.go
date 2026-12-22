// Command rattle-pkg runs an installed snapshot of the Awesome Rattle CLI.
package main

import (
	"fmt"
	"io"
	"os"
	"os/exec"
	"os/signal"
	"path/filepath"
	"runtime/debug"
	"syscall"

	"github.com/alt-research/awesome-rattle"
)

// Isolated mode excludes the caller's directory, PYTHONPATH and user site.
// An activated virtual environment can still supply the optional MCP SDK.
const launch = `
import sys
if sys.version_info < (3, 10):
    sys.exit("rattle-pkg: Python 3.10 or newer is required")
sys.path.insert(0, sys.argv.pop(1))
from rattle_pkg.cli import main
raise SystemExit(main())
`

func buildVersion() string {
	if info, ok := debug.ReadBuildInfo(); ok {
		if info.Main.Version != "" && info.Main.Version != "(devel)" {
			return info.Main.Version
		}
		var revision, modified string
		for _, setting := range info.Settings {
			switch setting.Key {
			case "vcs.revision":
				revision = setting.Value
			case "vcs.modified":
				modified = setting.Value
			}
		}
		if revision != "" {
			if modified == "true" {
				return revision + " (modified checkout)"
			}
			return revision
		}
	}
	return "(development build)"
}

func run(args []string, stdout, stderr io.Writer) error {
	if len(args) == 1 && args[0] == "--version" {
		_, err := fmt.Fprintln(stdout, "rattle-pkg", buildVersion())
		return err
	}
	python, err := findPython()
	if err != nil {
		return err
	}

	// The CLI reads the catalog relative to its own files. Keep the project
	// working directory and stdin intact, including for stdio MCP sessions.
	signals := make(chan os.Signal, 1)
	signal.Notify(signals, os.Interrupt, syscall.SIGTERM)
	defer close(signals)
	defer signal.Stop(signals)

	dir, err := os.MkdirTemp("", "rattle-pkg-*")
	if err != nil {
		return err
	}
	defer os.RemoveAll(dir)
	if err := os.CopyFS(dir, catalog.Snapshot); err != nil {
		return err
	}

	argv := []string{"-I", "-B", "-c", launch, filepath.Join(dir, "tools")}
	cmd := exec.Command(python, append(argv, args...)...)
	cmd.Stdin, cmd.Stdout, cmd.Stderr = os.Stdin, stdout, stderr
	if err := cmd.Start(); err != nil {
		return err
	}
	go func() {
		for sig := range signals {
			cmd.Process.Signal(sig)
		}
	}()
	return cmd.Wait()
}

func main() {
	err := run(os.Args[1:], os.Stdout, os.Stderr)
	if err == nil {
		return
	}
	if exit, ok := err.(*exec.ExitError); ok {
		if status, ok := exit.Sys().(syscall.WaitStatus); ok && status.Signaled() {
			os.Exit(128 + int(status.Signal()))
		}
		os.Exit(exit.ExitCode())
	}
	fmt.Fprintln(os.Stderr, "rattle-pkg:", err)
	os.Exit(1)
}
