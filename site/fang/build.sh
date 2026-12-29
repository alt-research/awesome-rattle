#!/bin/sh
# Build only the Fang site for a separate Cloudflare Pages project.
set -eu
[ "$#" -eq 1 ] || { echo "Usage: $0 OUTPUT_DIR" >&2; exit 1; }

site=$(cd "$(dirname "$0")" && pwd)
assets="$site/../../tools/assets"
mkdir -p "$1/fonts"
out=$(cd "$1" && pwd)
cp "$site/commands.js" "$site/package.svg" "$site/_headers" \
   "$site/llms.txt" "$site/robots.txt" "$site/sitemap.xml" "$out/"
cp "$site/../fonts/"* "$out/fonts/"
cp "$site/../navigation.js" "$site/../dropdown.js" "$assets/fang-social.png" \
   "$assets/fang-horizontal-primary.svg" "$assets/fang-horizontal-reverse.svg" \
   "$assets/fang-icon-primary.svg" "$assets/fang-favicon.svg" "$out/"
cat "$site/../styles.css" "$site/style.css" > "$out/style.css"

# Match the catalog's 12-character SHA-256 version across the deployed CSS and JS.
digest=$(cat "$out/style.css" "$out/navigation.js" "$out/dropdown.js" "$out/commands.js" | sha256sum)
asset_version=$(printf '%.12s' "$digest")
for page in index.html 404.html; do
  sed "s/__ASSET_VERSION__/$asset_version/g" "$site/$page" > "$out/$page"
done
