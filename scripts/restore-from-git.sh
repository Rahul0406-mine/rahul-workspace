#!/usr/bin/env bash
# =============================================================================
# FIXED (only Rahul changes this section)
# - Tasks given to vicky do only the bare minimum that needs vicky, then commit
#   and push everything to the repo, however big, so cloud sessions can carry on
#   while vicky's 5-hour plan window is out. (Rahul, Dec 20)
# - This must work even when Claude plan usage is out: plain bash, no Claude
#   needed. (Rahul, Dec 20)
# =============================================================================
#
# restore-from-git.sh: put back a backup made by scripts/push-to-git.sh (or the
# older backup-content.sh). Checks every part, rejoins each zip, unzips it.
#
# Usage:
#   bash scripts/restore-from-git.sh BACKUP_FOLDER [TARGET_FOLDER]
#     BACKUP_FOLDER  for example .backup/content/20261220-0216
#     TARGET_FOLDER  where to unzip (default: BACKUP_FOLDER/restored)
#   Options: --only NAME   restore only the zip whose name starts with NAME (may repeat)
#            --force       unzip over existing files (default: never overwrite)
#
# In a cloud session with a partial clone, fetch the parts first, for example:
#   git sparse-checkout add BACKUP_FOLDER   (or git checkout origin/main -- BACKUP_FOLDER)
#
# Exit codes: 0 everything restored, 1 usage error, 3 some part or zip failed.

set -euo pipefail

usage() { sed -n '/^# Usage:/,/^# Exit codes/p' "$0" | sed 's/^# \{0,1\}//'; }

FORCE=0
ONLY=()
ARGS=()
while [ $# -gt 0 ]; do
  case "$1" in
    --force) FORCE=1 ;;
    --only) ONLY+=("${2:?--only needs a value}"); shift ;;
    -h|--help) usage; exit 0 ;;
    -*) echo "Unknown option: $1" >&2; usage >&2; exit 1 ;;
    *) ARGS+=("$1") ;;
  esac
  shift
done
[ ${#ARGS[@]} -ge 1 ] && [ ${#ARGS[@]} -le 2 ] || { usage >&2; exit 1; }
for tool in unzip sha256sum; do command -v "$tool" >/dev/null || { echo "Missing tool: $tool" >&2; exit 1; }; done

SRC="$(cd "${ARGS[0]}" 2>/dev/null && pwd)" || { echo "No such folder: ${ARGS[0]}" >&2; exit 1; }
TARGET="${ARGS[1]:-$SRC/restored}"
mkdir -p "$TARGET"
TARGET="$(cd "$TARGET" && pwd)"
WORK="$(mktemp -d)"
trap 'rm -rf "$WORK"' EXIT

FAILED=()
cd "$SRC"

# 1. Checksums
if [ -f SHA256SUMS ]; then
  echo "== Checking parts against SHA256SUMS"
  if ! sha256sum -c --quiet SHA256SUMS; then
    while read -r line; do FAILED+=("checksum: $line"); done < <(sha256sum -c SHA256SUMS 2>/dev/null | grep -v ': OK$' || true)
  fi
  # Parts listed but missing on disk (for example not fetched in a partial clone)
  while read -r _ f; do [ -f "$f" ] || FAILED+=("missing part: $f"); done < SHA256SUMS
else
  echo "WARNING: no SHA256SUMS here; parts cannot be checked." >&2
fi

# 2. Rejoin and unzip, one zip at a time
shopt -s nullglob
firsts=( *.zip.part-000 )
[ ${#firsts[@]} -gt 0 ] || { echo "No *.zip.part-000 files in $SRC" >&2; exit 3; }
for first in "${firsts[@]}"; do
  z="${first%.part-000}"
  if [ ${#ONLY[@]} -gt 0 ]; then
    keep=0; for o in "${ONLY[@]}"; do [[ "$z" == "$o"* ]] && keep=1; done
    [ $keep -eq 1 ] || continue
  fi
  bad=0
  for f in "${FAILED[@]+"${FAILED[@]}"}"; do [[ "$f" == *"$z.part-"* ]] && bad=1; done
  if [ $bad -eq 1 ]; then echo "SKIP $z: a part failed the check"; continue; fi
  parts=( "$z".part-* )
  echo "== $z (${#parts[@]} parts)"
  cat "${parts[@]}" > "$WORK/$z"
  if ! unzip -tq "$WORK/$z" >/dev/null 2>&1; then
    FAILED+=("zip test failed: $z"); rm -f "$WORK/$z"; continue
  fi
  if [ $FORCE -eq 1 ]; then unzip -q -o "$WORK/$z" -d "$TARGET"; else unzip -q -n "$WORK/$z" -d "$TARGET"; fi \
    || FAILED+=("unzip failed: $z")
  rm -f "$WORK/$z"
done

echo
if [ -f MANIFEST.txt ]; then echo "Source folders (from MANIFEST.txt):"; grep -v '^#' MANIFEST.txt | sed 's/^/  /'; fi
if [ ${#FAILED[@]} -gt 0 ]; then
  echo "RESTORE INCOMPLETE. Problems:"
  printf '  %s\n' "${FAILED[@]}"
  [ -f source-urls.txt ] && echo "Videos can be re-downloaded from source-urls.txt with yt-dlp."
  exit 3
fi
echo "RESTORE OK: unzipped into $TARGET"
