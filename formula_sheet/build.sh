#!/bin/sh
# Run from any directory. Add --reader to rebuild the full local reference.
set -eu
cd "$(dirname "$0")"
case "$#" in
    0) ;;
    1) if [ "$1" != --reader ]; then echo "Usage: sh build.sh [--reader]" >&2; exit 2; fi ;;
    *) echo "Usage: sh build.sh [--reader]" >&2; exit 2 ;;
esac
work=../.build/desk
mkdir -p "$work" ../output/pdf
latexmk -xelatex -interaction=nonstopmode -halt-on-error -outdir="$work" PHY5410_Desk.tex
if grep -E 'Overfull |Missing character|[Uu]ndefined references' "$work/PHY5410_Desk.log"; then
    echo "Check the layout or references in $work/PHY5410_Desk.log." >&2
    exit 1
fi
grep -Fq '(8 pages' "$work/PHY5410_Desk.log" || { echo "Expected 8 pages." >&2; exit 1; }
cp "$work/PHY5410_Desk.pdf" ../output/pdf/PHY5410_Desk.pdf
if [ "$#" -eq 1 ]; then
    if python3 -c 'import pymupdf' 2>/dev/null; then
        python3 bundle.py
    else
        uv run --offline --with pymupdf python bundle.py
    fi
fi
