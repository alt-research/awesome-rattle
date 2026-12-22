#!/usr/bin/env bash
# Optional end-to-end check on a trusted x86-64 Linux Rattle host.
set -euo pipefail
pkg=$(cd "$(dirname "$0")/.." && pwd)/rattle-pkg
compiler=$(cd "${1:?pass the inner Rattle directory}" && pwd)
test -f "$compiler/MODULE.bazel"
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
cd "$work"
export RATTLE_HOME="$compiler" RATTLE_BIN="$work/bin"
"$pkg" new demo
"$pkg" new example-lib --lib --rattle "$compiler"
for dir in demo example-lib; do
    if [[ -n "${RATTLE_TEST_CACHE:-}" ]]; then
        printf 'build --disk_cache=%s --jobs=4\n' "$RATTLE_TEST_CACHE" > "$dir/user.bazelrc"
    fi
done
(
    cd demo/src
    "$pkg" add adler2 --dry-run
    "$pkg" add adler2
    "$pkg" metadata --format-version 1
    sed -i '/fn main() {/a\    assert!(adler2::adler32_slice(b"Wikipedia") == 0x11e6_0398);' main.rt
    "$pkg" build
    "$pkg" run --locked | grep -Fx '20 + 22 = 42'
    "$pkg" install --dry-run
    test ! -e "$RATTLE_BIN/demo"
    "$pkg" install --locked
    sha256sum "$RATTLE_BIN/demo" > "$work/before"
    cp main.rt "$work/original.rt"
    sed -i 's/a as u16 + b as u16/a as u16 + 0/' main.rt
    if "$pkg" install --locked --force > "$work/mutation.log" 2>&1; then
        echo "unexpected success with the wrong sum" >&2
        exit 1
    fi
    grep -m1 'goal returns.*a + b' "$work/mutation.log"
    sha256sum -c "$work/before"
    cp "$work/original.rt" main.rt
    "$pkg" install //:demo --locked --force
    bazel clean --expunge
    "$RATTLE_BIN/demo" | grep -Fx '20 + 22 = 42'
)
(
    cd example-lib
    "$pkg" build
    "$pkg" build --locked
    bazel clean --expunge
)
echo "Binary, dependency, proof refusal and library checks passed"
