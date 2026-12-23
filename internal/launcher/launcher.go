// Package launcher runs the bundled Fang CLI with a compatible Python.
package launcher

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
prog = sys.argv.pop(1)
if sys.version_info < (3, 10):
    sys.exit(f"{prog}: Python 3.10 or newer is required")
sys.path.insert(0, sys.argv.pop(1))
from rattle_pkg.cli import main
raise SystemExit(main(prog=prog))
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

func run(prog string, args []string, stdout, stderr io.Writer) error {
	if len(args) == 1 && args[0] == "--version" {
		_, err := fmt.Fprintln(stdout, prog, buildVersion())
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

	dir, err := os.MkdirTemp("", "fang-*")
	if err != nil {
		return err
	}
	defer os.RemoveAll(dir)
	if err := os.CopyFS(dir, catalog.Snapshot); err != nil {
		return err
	}

	argv := []string{"-I", "-B", "-c", launch, prog, filepath.Join(dir, "tools")}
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

// Main runs Fang and reports errors under the selected command name.
func Main(prog string) {
	err := run(prog, os.Args[1:], os.Stdout, os.Stderr)
	if err == nil {
		return
	}
	if exit, ok := err.(*exec.ExitError); ok {
		if status, ok := exit.Sys().(syscall.WaitStatus); ok && status.Signaled() {
			os.Exit(128 + int(status.Signal()))
		}
		os.Exit(exit.ExitCode())
	}
	fmt.Fprintln(os.Stderr, prog+":", err)
	os.Exit(1)
}
