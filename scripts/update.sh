#!/usr/bin/env bash
# SPDX-License-Identifier: MIT
# Rebuild the catalog against a checkout of google-deepmind/formal-papers.
#
# Usage: scripts/update.sh /path/to/formal-papers [Field ...]
#
# With no fields named, every top-level directory of PaperLib is rebuilt except Meta (Lean tooling, not
# mathematics). Needs git and python3 (standard library only; written and run with Python 3.13). Reads the
# checkout as text; nothing is compiled.
#
# For each field it replaces fields/<Field>/ and docs/<Field>/. It then rewrites the repository-wide files:
# RESULTS.md, MEGATHEOREMS.md, ANALYSIS.md, data/, docs/index.html and the generated blocks of README.md.
set -euo pipefail

UP="${1:?usage: scripts/update.sh /path/to/formal-papers [Field ...]}"
shift
HERE="$(cd "$(dirname "$0")/.." && pwd)"

if [ ! -d "$UP/PaperLib" ] || [ ! -d "$UP/annotations/PaperLib" ]; then
  echo "error: $UP does not look like a formal-papers checkout (PaperLib or annotations/PaperLib is missing)" >&2
  exit 1
fi

if [ "$#" -gt 0 ]; then
  FIELDS=("$@")
else
  FIELDS=()
  for d in "$UP"/PaperLib/*/; do
    f="$(basename "$d")"
    [ "$f" = "Meta" ] || FIELDS+=("$f")
  done
fi

SHA="$(git -C "$UP" rev-parse HEAD)"
DATE="$(git -C "$UP" log -1 --format=%cs)"
WORK="$(mktemp -d)"
trap 'rm -rf "$WORK"' EXIT

echo "Indexing formal-papers at $SHA ($DATE): ${#FIELDS[@]} field(s)"
for F in "${FIELDS[@]}"; do
  if [ ! -d "$UP/PaperLib/$F" ]; then
    echo "error: no such field: PaperLib/$F" >&2
    exit 1
  fi
  echo "== $F"
  python3 "$HERE/scripts/extract.py" "$UP" "$WORK/$F.jsonl" "$F" >/dev/null
  python3 "$HERE/scripts/build.py" "$WORK/$F.jsonl" "$WORK/$F" "$SHA" "$DATE" "$F" | grep -E '^(front table|named results)' || true
  python3 "$HERE/scripts/assemble.py" "$HERE/scripts/index.template.html" "$WORK/$F/site/meta.json" "$WORK/$F/site/index.html" >/dev/null
  rm -rf "$HERE/fields/$F" "$HERE/docs/$F"
  mkdir -p "$HERE/fields/$F" "$HERE/docs/$F"
  cp -r "$WORK/$F/repo/results" "$WORK/$F/repo/data" "$HERE/fields/$F/"
  cp "$WORK/$F/repo/README.md" "$WORK/$F/repo/RESULTS.md" "$WORK/$F/repo/MEGATHEOREMS.md" "$HERE/fields/$F/"
  cp -r "$WORK/$F/site/data" "$HERE/docs/$F/data"
  cp "$WORK/$F/site/index.html" "$HERE/docs/$F/index.html"
  rm -rf "$WORK/$F.jsonl" "$WORK/$F"
done
touch "$HERE/docs/.nojekyll"

python3 "$HERE/scripts/aggregate.py" "$SHA" "$DATE"
python3 "$HERE/scripts/analyze.py" "$SHA" "$DATE"

echo
echo "Done. Rebuilt against $SHA ($DATE)."
echo "The prose of README.md and INSTRUCTIONS.md, and NOTICE, may still name the previous commit and its counts."
echo "Update them by hand, then run: python3 scripts/check.py $UP"
