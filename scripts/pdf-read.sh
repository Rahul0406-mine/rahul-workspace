#!/usr/bin/env bash
# pdf-read.sh: cheapest-first PDF reading for Claude.
# Usage: pdf-read.sh FILE.pdf [OUTDIR]   (default OUTDIR: /tmp/pdf-read/<name>)
# Env: DOCLING=1 forces Docling (tables). DPI=100 sets image resolution.
# Installs nothing. Writes only inside OUTDIR.
set -euo pipefail
f="${1:?usage: pdf-read.sh FILE.pdf [OUTDIR]}"
[ -f "$f" ] || { echo "not a file: $f"; exit 1; }
name="$(basename "${f%.*}")"
out="${2:-/tmp/pdf-read/$name}"; dpi="${DPI:-100}"
mkdir -p "$out"
pages=$(pdfinfo "$f" | awk '/^Pages:/{print $2}')
pdftotext -layout "$f" "$out/text.txt"
words=$(wc -w < "$out/text.txt")
imgpages=$(pdfimages -list "$f" 2>/dev/null | awk 'NR>2{print $1}' | sort -u | wc -l)
# pages with almost no text (likely scans or image-only)
low=""
for p in $(seq 1 "$pages"); do
  w=$(pdftotext -f "$p" -l "$p" "$f" - | wc -w)
  [ "$w" -lt 20 ] && low="$low $p"
done
# table hint: lines with 2+ wide gaps repeated
tabhint=$(grep -cE '\S {3,}\S+ {3,}\S' "$out/text.txt" || true)
echo "file: $f"; echo "pages: $pages | words: $words | pages with images: $imgpages | low-text pages:${low:- none}"
echo "est tokens: text ~$((words*13/10)) | all pages as images ~$((pages*1400))"
[ "$tabhint" -gt 5 ] && table=1 || table=0
if [ "${DOCLING:-0}" = 1 ] || [ "$table" = 1 ]; then
  d=~/docling-test/bin/activate
  if [ -f "$d" ]; then
    ( source "$d"; docling "$f" --to md --output "$out" >/dev/null 2>&1 ) && echo "docling: $out/$name.md (tables found; check reading order)" || echo "docling failed, use text.txt"
  else echo "docling venv missing, tables kept as text.txt"; fi
fi
if [ -n "$low" ]; then
  for p in $low; do pdftoppm -r "$dpi" -jpeg -f "$p" -l "$p" "$f" "$out/page"; done
  echo "scan-like pages rendered to $out/page-*.jpg (read these as images; OCR not available)"
fi
echo "text: $out/text.txt"
echo "Rule: use text.txt first. Render only chart/diagram pages: pdftoppm -r $dpi -jpeg -f N -l N \"$f\" $out/page"
