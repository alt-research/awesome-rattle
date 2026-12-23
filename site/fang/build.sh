#!/bin/sh
# Build only the Fang site for a separate Cloudflare Pages project.
set -eu
[ "$#" -eq 1 ] || { echo "Usage: $0 OUTPUT_DIR" >&2; exit 1; }

site=$(cd "$(dirname "$0")" && pwd)
assets="$site/../../tools/assets"
mkdir -p "$1"
out=$(cd "$1" && pwd)
cp "$site/index.html" "$site/404.html" "$site/style.css" "$site/copy.js" \
   "$site/llms.txt" "$site/robots.txt" "$site/sitemap.xml" "$out/"
cp "$assets/fang-horizontal-reverse.svg" "$assets/fang-icon-primary.svg" \
   "$assets/fang-favicon.svg" "$assets/fang-social.png" "$out/"
