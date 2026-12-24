#!/bin/sh
# Build only the Fang site for a separate Cloudflare Pages project.
set -eu
[ "$#" -eq 1 ] || { echo "Usage: $0 OUTPUT_DIR" >&2; exit 1; }

site=$(cd "$(dirname "$0")" && pwd)
assets="$site/../../tools/assets"
mkdir -p "$1/fonts"
out=$(cd "$1" && pwd)
cp "$site/index.html" "$site/404.html" "$site/commands.js" "$site/package.svg" \
   "$site/llms.txt" "$site/robots.txt" "$site/sitemap.xml" "$out/"
cp "$site/../fonts/"* "$out/fonts/"
cp "$site/../navigation.js" "$site/../dropdown.js" "$assets/fang-social.png" \
   "$assets/fang-horizontal-primary.svg" "$assets/fang-icon-primary.svg" "$assets/fang-favicon.svg" "$out/"
cat "$site/../styles.css" "$site/style.css" > "$out/style.css"
