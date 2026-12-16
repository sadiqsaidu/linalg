#!/usr/bin/env bash
# Build the student workbook and the solutions manual with pdfLaTeX + BibTeX.
# Usage:  scripts/build_book.sh            (both documents)
#         scripts/build_book.sh workbook   (student workbook only)
#         scripts/build_book.sh solutions  (solutions manual only)
# Output: build/workbook.pdf and build/solutions.pdf
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
OUT="$ROOT/build"
TMP="$OUT/tmp"
mkdir -p "$TMP"
command -v latexmk >/dev/null || { echo "latexmk not found (install TeX Live: see README)"; exit 1; }

build() {  # $1 = main tex file (without .tex), $2 = output pdf name
  echo "==> building $1.tex"
  (cd "$ROOT/book" && latexmk -pdf -interaction=nonstopmode -halt-on-error \
      -outdir="$TMP" "$1.tex" > "$TMP/$1.build.log" 2>&1) || {
    echo "LaTeX build of $1.tex FAILED; last lines of the log:"; tail -40 "$TMP/$1.log"; exit 1; }
  cp "$TMP/$1.pdf" "$OUT/$2"
  echo "    -> build/$2"
  if grep -q "There were undefined references" "$TMP/$1.log"; then
    echo "WARNING: undefined references in $1"; fi
}

case "${1:-all}" in
  workbook)  build main workbook.pdf ;;
  solutions) build solutions_main solutions.pdf ;;
  all)       build main workbook.pdf; build solutions_main solutions.pdf ;;
  *) echo "unknown target $1"; exit 2 ;;
esac
