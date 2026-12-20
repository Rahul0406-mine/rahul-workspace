#!/usr/bin/env bash
# =============================================================================
# FIXED (only Rahul changes this section)
# - Tasks given to vicky do only the bare minimum that needs vicky, then commit
#   and push everything to the repo, however big, so cloud sessions can carry on
#   while vicky's 5-hour plan window is out. (Rahul, Dec 20)
# - For a vicky task that needs resources cloud sessions can't reach, vicky first
#   curates the resources, compresses and pushes them to git, confirms that step
#   is done, and only then starts the work. (Rahul, Dec 20)
# - This script must work even when Claude plan usage is out: plain bash, no
#   Claude needed. (Rahul, Dec 20)
# =============================================================================
#
# push-to-git.sh: curate, zip, split and push any folders into the repo, then
# confirm the remote has the commit.
#
# Usage:
#   bash scripts/push-to-git.sh [options] FOLDER [FOLDER ...]      dry run (default)
#   bash scripts/push-to-git.sh --push [options] FOLDER [FOLDER ...]
#
# Options:
#   --push              Build parts, commit and push. Without it, only report sizes.
#   --label NAME        Backup folder name under .backup/ (default: from first folder name)
#   --repo DIR          Repo to push into (default: the repo this script lives in)
#   --part-size SIZE    Part size for split (default: 45m; GitHub refuses files over 100 MB
#                       and scripts/check-staged.sh refuses over 50 MB)
#   --batch N           Parts per commit and push (default: 8)
#   --exclude PATTERN   Extra path pattern to skip (find -path style, may repeat),
#                       for example --exclude '*/media/*.mp4'
#   -h, --help          Show this help
#
# What is skipped (curation): .git, node_modules, Python virtual environments
# (any folder holding pyvenv.cfg, plus .venv*, venv, site-packages), __pycache__,
# tool caches (.cache, .mypy_cache, .pytest_cache, .ruff_cache, .tox, .ipynb_checkpoints),
# *.pyc, .DS_Store, and secret files (.env, .env.*, *.pem, *.key, .mcp.json, id_rsa*).
# On Dec 20 one zip of the old script was a 751 MB Python environment; this is why.
#
# Output in the repo: .backup/<label>/<YYYYMMDD-HHMM>/
#   NN-<name>.zip.part-000 ...   parts of one zip per source folder
#   MANIFEST.txt                 zip name, source folder, file count, sizes
#   SHA256SUMS                   checksum of every part
#   source-urls.txt              video links found in the sources, for re-download
#   RESTORE.md                   how to put it back (or run scripts/restore-from-git.sh)
#
# Exit codes: 0 ok (dry run, or PUSH CONFIRMED), 1 usage or setup error, 2 push failed.

set -euo pipefail

usage() { sed -n '/^# Usage:/,/^# Exit codes/p' "$0" | sed 's/^# \{0,1\}//'; }

PUSH=0
LABEL=""
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO="$(cd "$SCRIPT_DIR/.." && pwd)"
PART_SIZE="45m"
BATCH=8
EXTRA_EXCLUDES=()
SOURCES=()

while [ $# -gt 0 ]; do
  case "$1" in
    --push) PUSH=1 ;;
    --label) LABEL="${2:?--label needs a value}"; shift ;;
    --repo) REPO="$(cd "${2:?--repo needs a value}" && pwd)"; shift ;;
    --part-size) PART_SIZE="${2:?--part-size needs a value}"; shift ;;
    --batch) BATCH="${2:?--batch needs a value}"; shift ;;
    --exclude) EXTRA_EXCLUDES+=("${2:?--exclude needs a value}"); shift ;;
    -h|--help) usage; exit 0 ;;
    --) shift; while [ $# -gt 0 ]; do SOURCES+=("$1"); shift; done; break ;;
    -*) echo "Unknown option: $1" >&2; usage >&2; exit 1 ;;
    *) SOURCES+=("$1") ;;
  esac
  shift
done

[ ${#SOURCES[@]} -gt 0 ] || { echo "Give at least one folder." >&2; usage >&2; exit 1; }
[[ "$BATCH" =~ ^[0-9]+$ ]] && [ "$BATCH" -gt 0 ] || { echo "--batch must be a positive number" >&2; exit 1; }
for tool in zip split sha256sum git find du; do
  command -v "$tool" >/dev/null || { echo "Missing tool: $tool" >&2; exit 1; }
done
git -C "$REPO" rev-parse --is-inside-work-tree >/dev/null 2>&1 || { echo "Not a git repo: $REPO" >&2; exit 1; }

# Resolve sources to absolute paths; drop missing ones with a warning.
ABS=()
for s in "${SOURCES[@]}"; do
  if [ -d "$s" ]; then ABS+=("$(cd "$s" && pwd)"); else echo "WARNING: not a folder, skipped: $s" >&2; fi
done
[ ${#ABS[@]} -gt 0 ] || { echo "None of the folders exist." >&2; exit 1; }

if [ -z "$LABEL" ]; then LABEL="$(basename "${ABS[0]}")"; fi
LABEL="$(printf '%s' "$LABEL" | tr -c 'A-Za-z0-9._-' '-' | sed 's/-\{2,\}/-/g; s/^-//; s/-$//')"
[ -n "$LABEL" ] || LABEL="backup"
STAMP="$(date +%Y%m%d-%H%M)"
REL_OUT=".backup/$LABEL/$STAMP"
OUT="$REPO/$REL_OUT"

# Prints the curated file list (NUL separated, paths relative to the folder's parent).
curated_list() {
  local src="$1" parent base
  parent="$(dirname "$src")"; base="$(basename "$src")"
  local prune=( -name .git -o -name node_modules -o -name __pycache__ -o -name site-packages
                -o -name '.venv*' -o -name venv -o -name .cache -o -name .mypy_cache
                -o -name .pytest_cache -o -name .ruff_cache -o -name .tox -o -name .ipynb_checkpoints )
  local p
  for p in "${EXTRA_EXCLUDES[@]+"${EXTRA_EXCLUDES[@]}"}"; do prune+=( -o -path "$p" ); done
  (
    cd "$parent"
    # A folder holding pyvenv.cfg is a Python environment whatever its name.
    find "$base" \( -type d \( "${prune[@]}" -o -exec test -e '{}/pyvenv.cfg' \; \) \) -prune -o \
      -type f ! -name '*.pyc' ! -name .DS_Store ! -name '.env' ! -name '.env.*' \
      ! -name '*.pem' ! -name '*.key' ! -name '.mcp.json' ! -name 'id_rsa*' -print0
  )
}

human() { numfmt --to=iec --suffix=B "$1" 2>/dev/null || echo "${1} bytes"; }

echo "== Repo: $REPO"
echo "== Target: $REL_OUT (part size $PART_SIZE, $BATCH parts per push)"
TOTAL_KEPT=0
for s in "${ABS[@]}"; do
  raw=$(du -sb "$s" | cut -f1)
  kept=0; n=0
  while IFS= read -r -d '' f; do
    sz=$(stat -c %s "$(dirname "$s")/$f"); kept=$((kept + sz)); n=$((n + 1))
  done < <(curated_list "$s")
  TOTAL_KEPT=$((TOTAL_KEPT + kept))
  echo "-- $s"
  echo "   on disk $(human "$raw"), kept after curation $(human "$kept") in $n files, skipped $(human $((raw - kept)))"
  echo "   biggest kept files:"
  ( cd "$(dirname "$s")" && curated_list "$s" | xargs -0 -r stat -c '%s %n' | sort -rn | head -5 \
      | while read -r sz name; do echo "     $(human "$sz")  $name"; done )
done
echo "== Total kept: $(human "$TOTAL_KEPT")"

if [ "$PUSH" -ne 1 ]; then
  echo
  echo "Dry run only. Nothing was zipped, committed or pushed. Re-run with --push to do it."
  exit 0
fi

BRANCH="$(git -C "$REPO" rev-parse --abbrev-ref HEAD)"
[ "$BRANCH" != "HEAD" ] || { echo "Repo is in detached HEAD. Check out a branch first." >&2; exit 1; }
REMOTE="$(git -C "$REPO" config "branch.$BRANCH.remote" || echo origin)"
git -C "$REPO" remote get-url "$REMOTE" >/dev/null 2>&1 || { echo "No git remote '$REMOTE'." >&2; exit 1; }

STAGE="$(mktemp -d)"
trap 'rm -rf "$STAGE"' EXIT
mkdir -p "$OUT"

# 1. Video links, so media can be re-downloaded instead of restored
grep -rhoE 'https?://(www\.)?(youtube\.com/(watch\?v=|shorts/)|youtu\.be/|instagram\.com/(reel|reels|p)/)[A-Za-z0-9_?=&/-]+' \
  "${ABS[@]}" 2>/dev/null | sort -u > "$OUT/source-urls.txt" || true

# 2. One zip per source, then split. Media and archives are stored, not recompressed.
{
  echo "# Backup $LABEL $STAMP from $(hostname) branch $BRANCH"
  echo "# zip name | source folder | files | bytes kept"
} > "$OUT/MANIFEST.txt"
i=0
for s in "${ABS[@]}"; do
  i=$((i + 1))
  name="$(printf '%02d' "$i")-$(basename "$s" | tr -c 'A-Za-z0-9._-' '_')"
  echo "Zipping $s"
  n=0; kept=0
  while IFS= read -r -d '' f; do
    sz=$(stat -c %s "$(dirname "$s")/$f"); kept=$((kept + sz)); n=$((n + 1))
  done < <(curated_list "$s")
  ( cd "$(dirname "$s")" && curated_list "$s" | tr '\0' '\n' \
      | zip -q -n .mp4:.webm:.mkv:.mov:.m4a:.mp3:.wav:.jpg:.jpeg:.png:.webp:.zip:.gz:.7z:.xz \
            "$STAGE/$name.zip" -@ )
  split -b "$PART_SIZE" -d -a 3 "$STAGE/$name.zip" "$OUT/$name.zip.part-"
  echo "$name.zip | $s | $n | $kept" >> "$OUT/MANIFEST.txt"
  rm -f "$STAGE/$name.zip"
done

( cd "$OUT" && sha256sum ./*.part-* | sed 's#  \./#  #' > SHA256SUMS )

cat > "$OUT/RESTORE.md" <<EOF
# Restore $LABEL $STAMP

Easiest: from the repo root run

    bash scripts/restore-from-git.sh $REL_OUT TARGET_FOLDER

By hand:

    cd $REL_OUT
    sha256sum -c SHA256SUMS
    for z in \$(ls *.part-000 | sed 's/\.part-000\$//'); do cat "\$z".part-* > "/tmp/\$z"; unzip -q "/tmp/\$z" -d restored/; done

MANIFEST.txt says which folder each zip came from. Videos can also be re-downloaded from
source-urls.txt with yt-dlp.
EOF

# 3. Commit and push in batches. Only our own files are committed, never other staged changes.
git -C "$REPO" config http.postBuffer 524288000

push_with_retry() {
  local try
  for try in 1 2 3 4; do
    if git -C "$REPO" push "$REMOTE" "$BRANCH"; then return 0; fi
    echo "Push attempt $try failed; waiting $((try * 15)) s before retrying." >&2
    sleep $((try * 15))
  done
  return 1
}

commit_paths() { # message path...
  local msg="$1"; shift
  git -C "$REPO" add -f -- "$@"
  git -C "$REPO" commit -q -m "$msg" --only -- "$@"
}

commit_paths "backup: $LABEL $STAMP (manifest)" \
  "$REL_OUT/MANIFEST.txt" "$REL_OUT/RESTORE.md" "$REL_OUT/SHA256SUMS" "$REL_OUT/source-urls.txt"
push_with_retry || { echo "PUSH FAILED at the manifest commit. Fix the network and run: git -C '$REPO' push $REMOTE $BRANCH" >&2; exit 2; }

mapfile -t PARTS < <(cd "$REPO" && find "$REL_OUT" -maxdepth 1 -name '*.part-*' | sort)
TOTAL=${#PARTS[@]}
for ((n = 0; n < TOTAL; n += BATCH)); do
  last=$((n + BATCH)); [ $last -le "$TOTAL" ] || last=$TOTAL
  commit_paths "backup: $LABEL $STAMP (parts $((n + 1))-$last of $TOTAL)" "${PARTS[@]:n:BATCH}"
  push_with_retry || {
    echo "PUSH FAILED at parts $((n + 1))-$last of $TOTAL. The commits are local." >&2
    echo "Resume with: git -C '$REPO' push $REMOTE $BRANCH" >&2
    exit 2
  }
done

# 4. Confirm: the remote branch must point at our commit and list every file.
LOCAL_HEAD="$(git -C "$REPO" rev-parse HEAD)"
git -C "$REPO" fetch -q "$REMOTE" "$BRANCH"
REMOTE_HEAD="$(git -C "$REPO" rev-parse FETCH_HEAD)"
EXPECTED=$((TOTAL + 4))
FOUND="$(git -C "$REPO" ls-tree -r --name-only "$REMOTE_HEAD" -- "$REL_OUT" | wc -l)"
if [ "$REMOTE_HEAD" = "$LOCAL_HEAD" ] || git -C "$REPO" merge-base --is-ancestor "$LOCAL_HEAD" "$REMOTE_HEAD"; then
  if [ "$FOUND" -eq "$EXPECTED" ]; then
    echo
    echo "PUSH CONFIRMED: $TOTAL parts and 4 index files in $REL_OUT on $REMOTE/$BRANCH at ${LOCAL_HEAD:0:12}."
    exit 0
  fi
  echo "PUSH NOT CONFIRMED: remote has $FOUND of $EXPECTED files under $REL_OUT." >&2
  exit 2
fi
echo "PUSH NOT CONFIRMED: $REMOTE/$BRANCH is at ${REMOTE_HEAD:0:12}, local is ${LOCAL_HEAD:0:12}." >&2
exit 2
