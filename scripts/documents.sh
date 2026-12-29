#!/bin/bash
# documents.sh <ref>: brings what this repository says about Vect from the private source repository, where it is kept
# under public/ beside the code it is about, and the changelog of the versions that are out. One commit, or none when
# nothing changed. `documents.sh --from <folder>` takes them from a checkout instead and commits nothing.
set -euo pipefail
cd "$(dirname "$0")/.."

work=$(mktemp -d); trap 'rm -rf "$work"' EXIT
if [ "${1:-}" = --from ]; then
  source=$2
else
  ref=${1:-}
  if [[ ! "$ref" =~ ^[A-Za-z0-9][A-Za-z0-9._+/-]*$ ]]; then
    printf 'Expected a tag or a branch, such as v0.3.21 or main\n' >&2
    exit 1
  fi
  gh api "repos/seonglae/vect-src/tarball/$ref" > "$work/source.tar.gz"
  mkdir "$work/source"; source=$work/source
  tar -xzf "$work/source.tar.gz" -C "$source" --strip-components=1
fi
[ -f "$source/public/README.md" ] && [ -f "$source/CHANGELOG.md" ] || { echo "No documents there" >&2; exit 1; }

# What came along last time and is no longer there goes.
(cd "$source/public" && find . -type f | sed 's|^\./||' | LC_ALL=C sort) > "$work/documents"
if [ -f .github/documents ]; then
  LC_ALL=C comm -23 .github/documents "$work/documents" | while IFS= read -r gone; do rm -f -- "$gone"; done
fi
cp -R "$source/public/." .
cp "$work/documents" .github/documents
cp "$source/apps/site/public/vect-app.webp" docs/vect-app.webp
# What is not out yet is nobody's news.
awk '/^## \[Unreleased\]/ { skip = 1; next } /^## \[/ { skip = 0 } !skip' "$source/CHANGELOG.md" > CHANGELOG.md
grep -q '^## \[' CHANGELOG.md || { echo "The changelog has no version in it" >&2; exit 1; }

[ "${1:-}" = --from ] && exit 0
git add -A
if git diff --cached --quiet; then echo "Nothing changed"; exit 0; fi
git config user.name "$(git log -1 --format=%an)"
git config user.email "$(git log -1 --format=%ae)"
git commit -q -m "What this repository says about Vect, as of $ref"
git push
