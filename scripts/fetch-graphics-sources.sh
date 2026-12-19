#!/usr/bin/env bash
# =============================================================================
# FIXED (only Rahul changes this section)
# - Tasks given to vicky do only the bare minimum that needs vicky, then commit
#   and push everything to the repo, however big, so cloud sessions can carry on
#   while vicky's 5-hour plan window is out. (Rahul, Dec 20)
# - For a vicky task that needs resources cloud sessions can't reach, vicky first
#   curates the resources, compresses and pushes them to git, confirms that step
#   is done, and only then starts the work. (Rahul, Dec 20)
# - All downloads run in parallel, at the same time. (Rahul, Dec 20)
# - No browser cookies, no logins, no API keys. (shorts-study / longform-study skills)
# =============================================================================
#
# fetch-graphics-sources.sh: download the videos the cloud needs for the motion and
# static graphics libraries (AI LABS, Jordan Pulmano, Tim Yakubson) and for the
# long-form vs short-form style comparison, then compress, split, checksum and push
# them with scripts/push-to-git.sh, and confirm the remote has the commit.
#
# What it fetches (cloud sessions can't reach YouTube, so vicky does this):
#   A. 720p video of the 15 long-form videos already studied (the saved copies are 240p,
#      too small to read on-screen graphics): AI LABS x7, Jordan Pulmano x4, Tim Yakubson x4.
#      Saved as long-form/media/<id>/video-720.<ext> next to the existing 240p video.mp4.
#   B. The newest Shorts of AI LABS, Jordan Pulmano and Tim Yakubson (none are saved yet),
#      1080p with audio, captions and info, in shorts/youtube/<id>/ like extract.py does.
#   C. The newest long-form videos of Greg Isenberg, Nate Herk, Nick Saraev and Harry Long
#      (only their shorts are saved), 720p with captions and info, in long-form/media/<id>/.
#   The Shorts and long-form lists are read from each channel at run time.
#
# Usage (from a worktree of branch content/graphics-library-2026-12-20, see RUN below):
#   bash scripts/fetch-graphics-sources.sh                 dry run: list what would be fetched
#   bash scripts/fetch-graphics-sources.sh --push          download all in parallel, then push
#   Options:
#     --shorts N        Shorts per creator for B (default 8)
#     --long N          long-form videos per creator for C (default 3)
#     --only A|B|C      fetch one group only (may repeat)
#     --allow-main      allow pushing from main (refused by default: ~2 GB of parts)
#     -h, --help
#
# RUN on vicky:
#   cd ~/Work/Workspace
#   git fetch origin content/graphics-library-2026-12-20
#   git worktree add -b media/graphics-sources-2026-12-20 ../gfx-fetch origin/content/graphics-library-2026-12-20
#   cd ../gfx-fetch
#   bash scripts/fetch-graphics-sources.sh            # dry run
#   bash scripts/fetch-graphics-sources.sh --push     # real run
#
# Exit codes: 0 all fetched and PUSH CONFIRMED (or dry run ok), 1 usage or missing tool,
#             2 push failed or not confirmed, 4 pushed but some videos failed (listed by id).

set -uo pipefail

usage() { sed -n '/^# Usage/,/^# Exit codes/p' "$0" | sed 's/^# \{0,1\}//'; }

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO="$(cd "$SCRIPT_DIR/.." && pwd)"
REF="$REPO/Work/content-creation/references"
STAMP="$(date +%Y%m%d-%H%M)"
RUN_DIR="$REF/_fetch/graphics-sources-$STAMP"   # list, per-video logs, report (pushed too)

PUSH=0; N_SHORTS=8; N_LONG=3; ALLOW_MAIN=0; SEL=()
while [ $# -gt 0 ]; do
  case "$1" in
    --push) PUSH=1 ;;
    --shorts) N_SHORTS="${2:?--shorts needs a number}"; shift ;;
    --long) N_LONG="${2:?--long needs a number}"; shift ;;
    --only) SEL+=("${2:?--only needs A, B or C}"); shift ;;
    --allow-main) ALLOW_MAIN=1 ;;
    -h|--help) usage; exit 0 ;;
    *) echo "Unknown option: $1" >&2; usage >&2; exit 1 ;;
  esac
  shift
done
[[ "$N_SHORTS" =~ ^[0-9]+$ && "$N_LONG" =~ ^[0-9]+$ ]] || { echo "--shorts and --long take whole numbers" >&2; exit 1; }
[ ${#SEL[@]} -gt 0 ] || SEL=(A B C)
want() { local g; for g in "${SEL[@]}"; do [ "$g" = "$1" ] && return 0; done; return 1; }

# ---- Tools -----------------------------------------------------------------
MISSING=()
for t in yt-dlp ffmpeg ffprobe node git zip split sha256sum; do
  command -v "$t" >/dev/null 2>&1 || MISSING+=("$t")
done
if [ ${#MISSING[@]} -gt 0 ]; then
  echo "Missing tools: ${MISSING[*]}" >&2
  echo "  yt-dlp:  python3 -m pip install -U --user yt-dlp   (or: uv tool install yt-dlp)" >&2
  echo "  ffmpeg/ffprobe/zip: sudo apt install ffmpeg zip    node: yt-dlp needs it for YouTube's JS check" >&2
  exit 1
fi
[ -f "$SCRIPT_DIR/push-to-git.sh" ] || { echo "Missing $SCRIPT_DIR/push-to-git.sh (it ships on this branch)." >&2; exit 1; }
git -C "$REPO" rev-parse --is-inside-work-tree >/dev/null 2>&1 || { echo "Not inside the repo: $REPO" >&2; exit 1; }
echo "== Repo: $REPO   yt-dlp $(yt-dlp --version)"

YTDLP=(yt-dlp --ignore-config --no-playlist --js-runtimes node --no-progress
       --retries 10 --fragment-retries 10 --retry-sleep 5 --socket-timeout 30)

# ---- What to fetch ---------------------------------------------------------
# A: long-form ids already studied (creator|id), re-fetched at 720p
LONG_HD=(
  "ai-labs|0niAU07t8cc" "ai-labs|1mdFSbyKEB4" "ai-labs|A7DCx2ZTEWg" "ai-labs|X1M1ceOcGjs"
  "ai-labs|lF2SJeaDHFI" "ai-labs|ruE12tnSDI8" "ai-labs|uGon_IFPOpc"
  "jordan-pulmano|7LLNao54H9Y" "jordan-pulmano|EUlCb_TGxuI" "jordan-pulmano|cqBK8d_AvdY" "jordan-pulmano|fRW-8keafg8"
  "tim-yakubson|10aZXUJWuzU" "tim-yakubson|7eSWr0KFySQ" "tim-yakubson|G0EIIXZPgbI" "tim-yakubson|RyfZTXiVkgc"
)
# B: channels whose Shorts we need (creator|channel)
SHORTS_FROM=(
  "ai-labs|https://www.youtube.com/@AILABS-393"
  "jordan-pulmano|https://www.youtube.com/@JordanPulmano"
  "tim-yakubson|https://www.youtube.com/@Tim-Yakubson"
)
# C: channels whose long-form videos we need (creator|channel). Edit a handle here if one fails.
LONG_FROM=(
  "greg-isenberg|https://www.youtube.com/@GregIsenberg"
  "nate-herk|https://www.youtube.com/@nateherk"
  "nick-saraev|https://www.youtube.com/@nicksaraev"
  "harry-long|https://www.youtube.com/@harry.the.marketer"
)

mkdir -p "$RUN_DIR/logs" "$RUN_DIR/lists"
LIST="$RUN_DIR/fetch-list.tsv"     # group, creator, id, folder (relative to references/)
printf 'group\tcreator\tid\tfolder\n' > "$LIST"

if want A; then
  for e in "${LONG_HD[@]}"; do
    printf 'A\t%s\t%s\tlong-form/media/%s\n' "${e%%|*}" "${e##*|}" "${e##*|}" >> "$LIST"
  done
fi

# Resolve channel lists, all channels at the same time.
resolve() { # group creator url tab count
  local g="$1" c="$2" url="$3" tab="$4" n="$5" out="$RUN_DIR/lists/$1-$2.txt"
  [ "$n" -gt 0 ] || { : > "$out"; return 0; }
  local filter=()
  [ "$tab" = videos ] && filter=(--match-filter "duration>=180")
  yt-dlp --ignore-config --js-runtimes node --flat-playlist --playlist-end $((n * 3)) \
    "${filter[@]+"${filter[@]}"}" --print "%(id)s" "$url/$tab" \
    > "$out.raw" 2> "$RUN_DIR/logs/list-$g-$c.log"
  grep -E '^[A-Za-z0-9_-]{11}$' "$out.raw" | head -n "$n" > "$out"
  rm -f "$out.raw"
}
PIDS=()
if want B; then for e in "${SHORTS_FROM[@]}"; do resolve B "${e%%|*}" "${e##*|}" shorts "$N_SHORTS" & PIDS+=($!); done; fi
if want C; then for e in "${LONG_FROM[@]}"; do resolve C "${e%%|*}" "${e##*|}" videos "$N_LONG" & PIDS+=($!); done; fi
for p in "${PIDS[@]+"${PIDS[@]}"}"; do wait "$p"; done

LIST_FAIL=()
for f in "$RUN_DIR"/lists/*.txt; do
  [ -e "$f" ] || continue
  b="$(basename "$f" .txt)"; g="${b%%-*}"; c="${b#*-}"
  if [ ! -s "$f" ]; then LIST_FAIL+=("$g $c (see logs/list-$g-$c.log)"); continue; fi
  while read -r id; do
    if [ "$g" = B ]; then printf 'B\t%s\t%s\tshorts/youtube/%s\n' "$c" "$id" "$id" >> "$LIST"
    else printf 'C\t%s\t%s\tlong-form/media/%s\n' "$c" "$id" "$id" >> "$LIST"; fi
  done < "$f"
done

echo "== Plan ($(($(wc -l < "$LIST") - 1)) videos)"
tail -n +2 "$LIST" | awk -F'\t' '{n[$1" "$2]++} END {for (k in n) print "   " k ": " n[k]}' | sort
for l in "${LIST_FAIL[@]+"${LIST_FAIL[@]}"}"; do echo "   could not list: $l" >&2; done

if [ "$PUSH" -ne 1 ]; then
  echo
  echo "Dry run only: nothing downloaded or pushed. The list is in $LIST"
  echo "Real run: bash scripts/fetch-graphics-sources.sh --push"
  exit 0
fi

BRANCH="$(git -C "$REPO" rev-parse --abbrev-ref HEAD)"
if [ "$BRANCH" = main ] && [ "$ALLOW_MAIN" -ne 1 ]; then
  echo "Refusing to push about 2 GB of parts onto main. Use the worktree from the RUN notes at the top," >&2
  echo "or add --allow-main if you really want main." >&2
  exit 1
fi

# ---- Download everything at the same time ----------------------------------
vid720() { # folder -> path of the finished 720p video, if any
  local v
  for v in "$1"/video-720.mp4 "$1"/video-720.mkv "$1"/video-720.webm; do
    [ -s "$v" ] && { printf '%s\n' "$v"; return 0; }
  done
  return 1
}
fetch_one() { # group creator id folder
  local g="$1" id="$3" d="$REF/$4" log="$RUN_DIR/logs/$3.log" url
  mkdir -p "$d"
  {
    echo "== $g $2 $id  start $(date '+%H:%M:%S')"
    case "$g" in
      A)
        url="https://www.youtube.com/watch?v=$id"
        vid720 "$d" >/dev/null && { echo "already have video-720"; exit 0; }
        "${YTDLP[@]}" -f "bv*[height<=720][vcodec^=av01]/bv*[height<=720][vcodec^=vp9]/bv*[height<=720]" \
          -o "$d/video-720.%(ext)s" "$url" ;;
      B)
        url="https://www.youtube.com/shorts/$id"
        [ -s "$d/video.mp4" ] && { echo "already have video.mp4"; exit 0; }
        "${YTDLP[@]}" -S res:1080,vcodec:h264 -f "bv*+ba/b" --merge-output-format mp4 \
          --write-info-json --write-subs --write-auto-subs --sub-langs "en-orig,en" --sub-format json3 \
          -o "$d/video.%(ext)s" "$url" ;;
      C)
        url="https://www.youtube.com/watch?v=$id"
        vid720 "$d" >/dev/null && { echo "already have video-720"; exit 0; }
        "${YTDLP[@]}" -f "bv*[height<=720][vcodec^=av01]+ba[abr<=80]/bv*[height<=720]+ba/b[height<=720]" \
          --merge-output-format mkv \
          --write-info-json --write-subs --write-auto-subs --sub-langs "en-orig,en" --sub-format json3 \
          -o "$d/video-720.%(ext)s" "$url" ;;
    esac
    echo "== exit $?  end $(date '+%H:%M:%S')"
  } > "$log" 2>&1
}

check_one() { # group id folder -> 0 if a playable video is there
  local d="$REF/$3" v
  if [ "$1" = B ]; then v="$d/video.mp4"; else v="$(vid720 "$d")"; fi
  [ -n "$v" ] && [ -s "$v" ] && ffprobe -v error -show_entries format=duration -of csv=p=0 "$v" >/dev/null 2>&1
}

run_all() { # file with lines: group<TAB>creator<TAB>id<TAB>folder
  local pids=() g c id f
  while IFS=$'\t' read -r g c id f; do
    fetch_one "$g" "$c" "$id" "$f" & pids+=($!)
  done < "$1"
  echo "   started ${#pids[@]} downloads at the same time; logs in $RUN_DIR/logs/"
  for p in "${pids[@]+"${pids[@]}"}"; do wait "$p"; done
}

tail -n +2 "$LIST" > "$RUN_DIR/todo.tsv"
echo "== Downloading (round 1)"
run_all "$RUN_DIR/todo.tsv"

: > "$RUN_DIR/retry.tsv"
while IFS=$'\t' read -r g c id f; do
  check_one "$g" "$id" "$f" || printf '%s\t%s\t%s\t%s\n' "$g" "$c" "$id" "$f" >> "$RUN_DIR/retry.tsv"
done < "$RUN_DIR/todo.tsv"
if [ -s "$RUN_DIR/retry.tsv" ]; then
  echo "== Retrying $(wc -l < "$RUN_DIR/retry.tsv") failed downloads once, all together, after 30 s"
  sleep 30
  while IFS=$'\t' read -r g c id f; do mv -f "$RUN_DIR/logs/$id.log" "$RUN_DIR/logs/$id.round1.log" 2>/dev/null; done < "$RUN_DIR/retry.tsv"
  run_all "$RUN_DIR/retry.tsv"
fi

OK_DIRS=(); FAILED=()
{ printf 'group\tcreator\tid\tstatus\n'; } > "$RUN_DIR/report.tsv"
while IFS=$'\t' read -r g c id f; do
  if check_one "$g" "$id" "$f"; then
    OK_DIRS+=("$REF/$f"); printf '%s\t%s\t%s\tok\n' "$g" "$c" "$id" >> "$RUN_DIR/report.tsv"
  else
    FAILED+=("$g $c $id  (log: ${RUN_DIR#"$REPO"/}/logs/$id.log)")
    printf '%s\t%s\t%s\tFAILED\n' "$g" "$c" "$id" >> "$RUN_DIR/report.tsv"
  fi
done < "$RUN_DIR/todo.tsv"
echo "== Downloaded ${#OK_DIRS[@]} of $(wc -l < "$RUN_DIR/todo.tsv")"

# Group A folders already hold the 240p files; push only the new 720p file plus info,
# by copying each A folder's new file into a small mirror. B and C folders are new: push whole.
MIRROR="$REF/_fetch/graphics-sources-$STAMP-a720"
PUSH_DIRS=()
for d in "${OK_DIRS[@]+"${OK_DIRS[@]}"}"; do
  id="$(basename "$d")"
  if awk -F'\t' -v id="$id" '$1 == "A" && $3 == id {f = 1} END {exit !f}' "$RUN_DIR/todo.tsv"; then
    mkdir -p "$MIRROR/long-form/media/$id"
    cp -f "$(vid720 "$d")" "$MIRROR/long-form/media/$id/"
  else
    PUSH_DIRS+=("$d")
  fi
done
[ -d "$MIRROR" ] && PUSH_DIRS+=("$MIRROR")
PUSH_DIRS+=("$RUN_DIR")

# ---- Compress, split, checksum, push, confirm --------------------------------
echo "== Pushing ${#PUSH_DIRS[@]} folders with push-to-git.sh (zip, 45 MB parts, SHA256SUMS)"
PUSH_LOG="$RUN_DIR/push.log"
bash "$SCRIPT_DIR/push-to-git.sh" --push --label graphics-sources --part-size 45m "${PUSH_DIRS[@]}" 2>&1 | tee "$PUSH_LOG"
PUSH_RC=${PIPESTATUS[0]}

echo
echo "================ SUMMARY ================"
echo "Downloaded: ${#OK_DIRS[@]}   Failed: ${#FAILED[@]}"
for x in "${FAILED[@]+"${FAILED[@]}"}"; do echo "  FAILED $x"; done
for l in "${LIST_FAIL[@]+"${LIST_FAIL[@]}"}"; do echo "  COULD NOT LIST $l"; done
if [ "$PUSH_RC" -ne 0 ] || ! grep -q '^PUSH CONFIRMED' "$PUSH_LOG"; then
  echo "PUSH NOT CONFIRMED (push-to-git.sh exit $PUSH_RC). Nothing is final until it says PUSH CONFIRMED."
  exit 2
fi
grep '^PUSH CONFIRMED' "$PUSH_LOG"
echo "Branch on GitHub: $(git -C "$REPO" rev-parse --abbrev-ref HEAD). Tell Claude it landed."
[ ${#FAILED[@]} -eq 0 ] && [ ${#LIST_FAIL[@]} -eq 0 ] || exit 4
exit 0
