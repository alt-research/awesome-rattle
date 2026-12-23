package launcher

import (
	"fmt"
	"os"
	"os/exec"
	"strings"
)

const versionProbe = `import sys; print(".".join(map(str, sys.version_info[:3])))`

func checkPython(path string) error {
	output, err := exec.Command(path, "-I", "-B", "-c", versionProbe).Output()
	if err != nil {
		return fmt.Errorf("%s failed its Python version check: %w", path, err)
	}
	version := strings.TrimSpace(string(output))
	var major, minor int
	if _, err := fmt.Sscanf(version, "%d.%d", &major, &minor); err != nil {
		return fmt.Errorf("%s did not report a Python version", path)
	}
	if major < 3 || (major == 3 && minor < 10) {
		return fmt.Errorf("found Python %s at %s", version, path)
	}
	return nil
}

func findPython() (string, error) {
	if override := os.Getenv("RATTLE_PYTHON"); override != "" {
		path, err := exec.LookPath(override)
		if err == nil {
			err = checkPython(path)
		}
		if err != nil {
			return "", fmt.Errorf("RATTLE_PYTHON=%q must select Python 3.10 or newer: %w", override, err)
		}
		return path, nil
	}

	// Prefer the active environment, which may provide the optional MCP SDK.
	candidates := []string{"python3", "python3.15", "python3.14", "python3.13", "python3.12", "python3.11", "python3.10"}
	var firstProblem error
	for _, candidate := range candidates {
		path, err := exec.LookPath(candidate)
		if err != nil {
			continue
		}
		err = checkPython(path)
		if err == nil {
			return path, nil
		}
		if firstProblem == nil {
			firstProblem = err
		}
	}
	if firstProblem != nil {
		return "", fmt.Errorf("Python 3.10 or newer is required (%v). Set RATTLE_PYTHON to a compatible interpreter", firstProblem)
	}
	return "", fmt.Errorf("Python 3.10 or newer is required. Install Python or set RATTLE_PYTHON to a compatible interpreter")
}
