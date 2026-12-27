#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp submission/YMC12.tex "$tmp/"
(cd "$tmp"
 for i in 1 2 3; do pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode YMC12.tex > "pass$i" || { tail -40 "pass$i"; exit 1; }; done
 if grep -E 'Overfull|Underfull|undefined references|multiply defined|LaTeX Warning|Package .* Warning|Missing character' YMC12.log; then exit 1; fi)
pdftotext submission/YMC12.pdf "$tmp/original"
pdftotext "$tmp/YMC12.pdf" "$tmp/rebuilt"
diff -u "$tmp/original" "$tmp/rebuilt"
echo "PASS YMC12 three passes, extracted PDF text and box checks"
