#!/usr/bin/env bash
# Back up all short/long-form analysis work (text, frames, videos, scratch files)
# into the rahul-workspace repo as zip parts under 45 MB, pushed in small batches.
# Usage:  bash backup-content.sh          -> shows sizes only (dry run)
#         bash backup-content.sh --push   -> builds parts, commits and pushes
set -euo pipefail

REPO="$HOME/Work/Workspace"
STAMP="$(date +%Y%m%d-%H%M)"
OUT="$REPO/.backup/content/$STAMP"
STAGE="$(mktemp -d)"
PART_SIZE="45m"
BATCH=8   # parts per commit/push

# Folders to back up (missing ones are skipped)
SOURCES=(
  "$REPO/Work/content-creation/references"
  "$REPO/.machine/Building/shorts-library"
)
# Agent scratch folders under /tmp vanish on reboot, so copy them too
mapfile -t SCRATCH < <(find /tmp/claude-1000 -maxdepth 4 -type d -name scratchpad 2>/dev/null || true)

cd "$REPO"
echo "== Sizes =="
for s in "${SOURCES[@]}" "${SCRATCH[@]}"; do
  [ -d "$s" ] && du -sh "$s"
done
echo "Video/audio total:"
find "${SOURCES[@]}" -type f \( -iname '*.mp4' -o -iname '*.webm' -o -iname '*.mkv' -o -iname '*.m4a' -o -iname '*.mp3' -o -iname '*.wav' \) -print0 2>/dev/null \
  | du -ch --files0-from=- 2>/dev/null | tail -1 || true

if [ "${1:-}" != "--push" ]; then
  echo; echo "Dry run only. Re-run with --push to build and push."; exit 0
fi

mkdir -p "$OUT"

# 1. Source URLs, so videos can be re-downloaded if needed
grep -rhoE 'https?://(www\.)?(youtube\.com/(watch\?v=|shorts/)|youtu\.be/|instagram\.com/reel/)[A-Za-z0-9_?=&/-]+' \
  "${SOURCES[@]}" 2>/dev/null | sort -u > "$OUT/source-urls.txt" || true

# 2. One zip per source folder, then split into parts
i=0
for s in "${SOURCES[@]}" "${SCRATCH[@]}"; do
  [ -d "$s" ] || continue
  i=$((i+1))
  name="$(printf '%02d' "$i")-$(echo "$s" | sed 's#^/##; s#[/ ]#_#g')"
  echo "Zipping $s"
  (cd "$(dirname "$s")" && zip -qr -0 "$STAGE/$name.zip" "$(basename "$s")" -x '*/.git/*' '*/node_modules/*' '*/__pycache__/*')
  split -b "$PART_SIZE" -d -a 3 "$STAGE/$name.zip" "$OUT/$name.zip.part-"
  echo "$name.zip  <=  $s" >> "$OUT/MANIFEST.txt"
  rm "$STAGE/$name.zip"
done

# 3. Checksums and restore instructions
(cd "$OUT" && sha256sum *.part-* > SHA256SUMS)
cat > "$OUT/RESTORE.md" <<EOF
# Restore
cd .backup/content/$STAMP
sha256sum -c SHA256SUMS
for z in \$(ls *.part-000 | sed 's/.part-000//'); do cat \$z.part-* > /tmp/\$z; unzip -q /tmp/\$z -d restored/; done
See MANIFEST.txt for where each zip came from. Videos can also be re-downloaded from source-urls.txt with yt-dlp.
EOF

# 4. Commit and push in batches (smaller pushes fail less)
git config http.postBuffer 524288000
git add -f "$OUT/MANIFEST.txt" "$OUT/RESTORE.md" "$OUT/SHA256SUMS" "$OUT/source-urls.txt"
git commit -q -m "backup: content analysis $STAMP (manifest)" && git push
mapfile -t PARTS < <(ls "$OUT"/*.part-* | sort)
for ((n=0; n<${#PARTS[@]}; n+=BATCH)); do
  git add -f "${PARTS[@]:n:BATCH}"
  git commit -q -m "backup: content analysis $STAMP (parts $((n+1))-$((n+BATCH)) of ${#PARTS[@]})"
  git push || { echo "Push failed at batch starting $((n+1)). Re-run 'git push' to resume."; exit 1; }
done

rm -rf "$STAGE"
echo "Done: ${#PARTS[@]} parts pushed to .backup/content/$STAMP"
