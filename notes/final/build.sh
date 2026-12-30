#!/bin/sh
# Build the fixed-pagination references, retaining logs under the checkout's .build directory.
set -eu
cd "$(dirname "$0")"
work=../../.build/final
out=../../output/pdf
mkdir -p "$work" "$out"
if [ "${1:-}" = "parity" ]; then
  set -- PHY5410_Parity
elif [ "${1:-}" = "supplements" ]; then
  set -- PHY5410_Basis PHY5410_Ch5_Quick PHY5410_Ch5_Actions PHY5410_Ch5_Q4 PHY5410_Ch5_Q4_5_9
else
  set -- PHY5410_Final PHY5410_Quick PHY5410_Ch5_Operators PHY5410_Parity
fi
for base
do
  for pass in 1 2
  do
    xelatex -interaction=nonstopmode -file-line-error -halt-on-error -output-directory="$work" "$base.tex" > "$work/$base.console" || { tail -30 "$work/$base.console"; exit 1; }
  done
  if grep -E 'PAGINATION ALERT|Overfull|Missing character|undefined references' "$work/$base.log"; then exit 1; fi
  case "$base" in
    PHY5410_Final) pages=42 ;;
    PHY5410_Parity|PHY5410_Ch5_Q4_5_9) pages=10 ;;
    PHY5410_Basis|PHY5410_Ch5_Actions|PHY5410_Ch5_Q4) pages=6 ;;
    PHY5410_Ch5_Quick) pages=1 ;;
    *) pages=4 ;;
  esac
  grep -E "\($pages pages?[,)]" "$work/$base.log"
done
for base
do
  cp "$work/$base.pdf" "$out/$base.pdf"
done
