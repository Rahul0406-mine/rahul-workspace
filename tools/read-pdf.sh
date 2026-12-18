#!/usr/bin/env bash
# read-pdf.sh: cheapest-first PDF reading for Claude. Installs nothing.
# Usage: read-pdf.sh <file.pdf> [--pages N-M] [--mode auto|text|tables|images]
# Output: ~/Work/Workspace/tools/pdf-out/<pdfname>/
set -uo pipefail
f=""; pages=""; mode="auto"
while [ $# -gt 0 ]; do
  case "$1" in
    --pages) pages="${2:-}"; shift 2;;
    --mode) mode="${2:-}"; shift 2;;
    -h|--help) sed -n 2,4p "$0"; exit 0;;
    *) f="$1"; shift;;
  esac
done
[ -f "$f" ] || { echo "Usage: read-pdf.sh <file.pdf> [--pages N-M] [--mode auto|text|tables|images]"; exit 1; }
case "$mode" in auto|text|tables|images) ;; *) echo "bad --mode: $mode"; exit 1;; esac
for t in pdftotext pdfinfo pdfimages pdftoppm; do
  command -v "$t" >/dev/null || { echo "Missing tool: $t (poppler-utils). Not installing; ask Rahul."; exit 1; }
done
name="$(basename "${f%.*}")"
out="$(dirname "$(readlink -f "$0")")/pdf-out/$name"; mkdir -p "$out"
total=$(pdfinfo "$f" | awk '/^Pages:/{print $2}')
first=1; last=$total
if [ -n "$pages" ]; then first="${pages%-*}"; last="${pages#*-}"; fi
case "$first$last" in *[!0-9]*|"") echo "bad --pages, use N-M"; exit 1;; esac
[ "$last" -gt "$total" ] && last=$total
n=$((last-first+1))

pdftotext -layout -f "$first" -l "$last" "$f" "$out/text.txt"
words=$(wc -w < "$out/text.txt"); ttok=$((words*14/10))
imgs=$(pdfimages -list -f "$first" -l "$last" "$f" 2>/dev/null | awk 'NR>2' | wc -l)

low=""
for p in $(seq "$first" "$last"); do
  w=$(pdftotext -f "$p" -l "$p" "$f" - | wc -w)
  [ "$w" -lt 20 ] && low="$low $p"
done

ran="text"; rendered=""
if [ "$mode" = images ]; then
  for p in $(seq "$first" "$last"); do pdftoppm -r 100 -jpeg -f "$p" -l "$p" "$f" "$out/page"; done
  rendered="all $n pages"; ran="images"
elif [ "$mode" = auto ] && [ -n "$low" ]; then
  for p in $low; do pdftoppm -r 100 -jpeg -f "$p" -l "$p" "$f" "$out/page"; done
  rendered="scan-like pages:$low"; ran="text + images for scanned pages"
fi
if [ "$mode" = tables ]; then
  ran="text (table mode retired; layout text used)"; echo "Note: table mode is retired, using pdftotext -layout."
fi

ipages=$(ls "$out"/page*.jpg 2>/dev/null | wc -l)
echo "== read-pdf summary =="
echo "file: $f | pages $first-$last of $total | mode: $ran"
echo "words: $words | images in PDF: $imgs | low-text pages:${low:- none}"
echo "text: $out/text.txt (~$ttok tokens)"
[ -n "$rendered" ] && echo "images: $ipages jpg in $out ($rendered, ~$((ipages*1400)) tokens)"
echo "all $n pages as images would be ~$((n*1400)) tokens"
if [ -n "$low" ] && [ "$mode" != images ]; then s="Scanned pages: read the rendered jpgs (no OCR available)."
elif [ "$imgs" -gt 0 ] && [ "$mode" = auto ]; then s="Read text.txt; has $imgs images, rerun with --mode images --pages N-M only if a chart or diagram matters."
elif [ "$mode" = auto ]; then s="Read text.txt. Check tables by eye."
else s="Read the files above."; fi
echo "suggestion: $s"
