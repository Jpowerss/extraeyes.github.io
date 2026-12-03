#!/bin/sh
# Builds the copy of the site that Cloudflare publishes at extraeyes.app.
#
#     sh _source/cloudflare-build.sh
#
# Workers Builds runs this as the build command, then `npx wrangler deploy` publishes the dist
# folder named in wrangler.jsonc. It publishes the same files GitHub Pages does: everything except
# names that start with "_" or ".", the docs folder, README.md and wrangler.jsonc.
set -eu
cd "$(dirname "$0")/.."

rm -rf dist
mkdir dist
for item in *; do
  case "$item" in
    _* | docs | dist | README.md | wrangler.jsonc | node_modules | package.json | package-lock.json) continue ;;
  esac
  cp -R "$item" dist/
done

# GitHub Pages serves the site under /extraeyes.github.io/, and Cloudflare serves it from the top
# of extraeyes.app, so the 404 page's base address changes here. Once GitHub Pages is switched
# off, set <base href="/"> in 404.html itself and delete these lines.
sed -i.bak 's#<base href="/extraeyes.github.io/">#<base href="/">#' dist/404.html
rm dist/404.html.bak
grep -q '<base href="/">' dist/404.html || { echo "404.html: base address not changed" >&2; exit 1; }

echo "dist is ready: $(find dist -type f | wc -l | tr -d ' ') files"
