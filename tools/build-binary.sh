#!/bin/sh
# Build the offline CLI from a clean checkout and a dedicated Python environment.
set -eu
[ "$(uname -sm)" = "Linux x86_64" ] || { echo "Expected x86-64 Linux" >&2; exit 1; }
[ "$#" = 1 ] || { echo "Usage: $0 OUTPUT_DIR" >&2; exit 1; }
mkdir -p "$1"
out=$(cd "$1" && pwd)
cd "$(dirname "$0")/.."
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
name=fang-linux-amd64
legacy_name=rattle-pkg-linux-amd64
# Record licenses for the Ubuntu 24.04 runtime libraries in the release.
# Recheck this list with pyi-archive_viewer when changing build environments.
notices=$work/NOTICES.txt
cat LICENSE > "$notices"
for pkg in python3.12 libssl3t64 libexpat1 zlib1g liblzma5 libbz2-1.0; do
    dpkg-query -W "$pkg" >> "$notices"
    cat "/usr/share/doc/$pkg/copyright" >> "$notices"
done
cat /usr/share/common-licenses/Apache-2.0 >> "$notices"
python3 -c 'from importlib.metadata import distribution
print(distribution("pyinstaller").read_text("licenses/COPYING.txt").strip())' >> "$notices"
python3 -m PyInstaller --onefile --noupx --name "$name" \
    --distpath "$out" --specpath "$work" --workpath "$work/build" \
    --add-data "$PWD/README.md:." --add-data "$PWD/tools/packages.json:tools" \
    --add-data "$notices:." --exclude-module rattle_pkg.server "$PWD/tools/fang"
cd "$out"
"./$name" --json search --kind library >/dev/null
"./$name" --licenses | cmp - "$notices"
sha256sum "$name" > "$name.sha256"
cp "$name" "$legacy_name"
sha256sum "$legacy_name" > "$legacy_name.sha256"
