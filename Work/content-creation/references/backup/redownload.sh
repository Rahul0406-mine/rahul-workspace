#!/usr/bin/env bash
# Re-download the videos. Run from the repo root: bash Work/content-creation/references/backup/redownload.sh shorts|long-form|creator
# No browser cookies were used originally. Needs yt-dlp, node and ffmpeg.
set -euo pipefail
case "${1:?shorts, long-form or creator}" in
shorts)
  # extract.py runs: yt-dlp --ignore-config --no-playlist --js-runtimes node -S res:1080,vcodec:h264 \
  #   -f 'bv*+ba/b' --merge-output-format mp4 --write-info-json -o <dir>/video.%(ext)s <url>
  # It also redoes transcripts, metrics and sheets. Unzip the data zips first only if you want the originals kept.
  uv run .claude/skills/shorts-study/scripts/extract.py \
  'https://www.instagram.com/reel/DhAYRmuAyt4/' \
  'https://www.instagram.com/reel/DhAncJEg_RI/' \
  'https://www.instagram.com/reel/DhFPY3lA3Xq/' \
  'https://www.instagram.com/reel/DhGAIhSh5Pq/' \
  'https://www.instagram.com/reel/DhIsxr5hCrX/' \
  'https://www.youtube.com/watch?v=0uwWzdWdaWg' \
  'https://www.youtube.com/watch?v=5G9PAIUs5Pk' \
  'https://www.youtube.com/watch?v=AWKnQEPqkmk' \
  'https://www.youtube.com/watch?v=A_bVS6B_Ll8' \
  'https://www.youtube.com/watch?v=BmHPUJnQmi0' \
  'https://www.youtube.com/watch?v=CXk6RzbaDJE' \
  'https://www.youtube.com/watch?v=DirGcMXm4zw' \
  'https://www.youtube.com/watch?v=FwWuO8ZUzV8' \
  'https://www.youtube.com/watch?v=MOhOTv1oG6o' \
  'https://www.youtube.com/watch?v=W7jwa7aD0R0' \
  'https://www.youtube.com/watch?v=WMysexc35qg' \
  'https://www.youtube.com/watch?v=XJZS1CBMNjE' \
  'https://www.youtube.com/watch?v=XubpWLQbqZg' \
  'https://www.youtube.com/watch?v=ZithiWI0IbM' \
  'https://www.youtube.com/watch?v=_gnKuGCk850' \
  'https://www.youtube.com/watch?v=bjdJ51vWMR0' \
  'https://www.youtube.com/watch?v=cUG0TGwE9-4' \
  'https://www.youtube.com/watch?v=cf6WEZUVbEI' \
  'https://www.youtube.com/watch?v=ei66ioxvD6s' \
  'https://www.youtube.com/watch?v=hB5sq4QV6NA' \
  'https://www.youtube.com/watch?v=jkyNtE7BXlc' \
  'https://www.youtube.com/watch?v=lJXEzzYaktY' \
  'https://www.youtube.com/watch?v=oiGL80JVD80' \
  'https://www.youtube.com/watch?v=rITtk9H4d_w' \
  'https://www.youtube.com/watch?v=sQtye43eyTs' \
  'https://www.youtube.com/watch?v=sljH_6ptzrI' \
  'https://www.youtube.com/watch?v=v4Ze_BUV9xw' \
  'https://www.youtube.com/watch?v=xOYO3Zk7M98' \
  'https://www.youtube.com/watch?v=yJK5GueSHmU' \
  'https://www.youtube.com/watch?v=zVlFrK1WRL8' \
  'https://www.youtube.com/watch?v=zmVtWmWrfFY' ;;
long-form)
  # fetch.py runs: yt-dlp --ignore-config --no-playlist --js-runtimes node --write-info-json \
  #   -f 'bv*[height<=240]/b[height<=360]' --merge-output-format mp4 -o <dir>/video.%(ext)s <url>
  python3 .claude/skills/longform-study/scripts/fetch.py 0LqLBHercIo 0niAU07t8cc 10aZXUJWuzU 1mdFSbyKEB4 7LLNao54H9Y 7eSWr0KFySQ 9_FzA-J9S2E A7DCx2ZTEWg AR3DJ_EniCk Ck7wB7pdebQ EUlCb_TGxuI G0EIIXZPgbI HKPEUrd2H1Y RyfZTXiVkgc VWWRnwN_wDE X1M1ceOcGjs Xjldl31O3BA Z9q4S0Phq_Q _rUMZwo_bY0 c5TSRxrDEK8 cqBK8d_AvdY fRW-8keafg8 jHnQycWHW-s lF2SJeaDHFI qiE3QlP8YDc ruE12tnSDI8 uGon_IFPOpc ;;
creator)
  # The original command for these was not recorded; this one reproduces the same file names.
  yt-dlp --ignore-config --no-playlist --js-runtimes node -f 'bv*[height<=1080]+ba/b' \
  --merge-output-format mp4 -o 'Videos/%(title)s [%(id)s].%(ext)s' \
  'https://www.youtube.com/watch?v=hdFfDdPXRVk' \
  'https://www.youtube.com/watch?v=DvKZlIiiQGM' \
  'https://www.youtube.com/watch?v=83fWzQSWB10' \
  'https://www.youtube.com/watch?v=csuqL67z0iE' \
  'https://www.youtube.com/watch?v=5C_l4yBFeq8' \
  'https://www.youtube.com/watch?v=niAKQyv5hZU' \
  'https://www.youtube.com/watch?v=Bkx6G_4zX6M' \
  'https://www.youtube.com/watch?v=pYsK9dfUnYA' \
  'https://www.youtube.com/watch?v=8ZC1G1ezN5o' \
  'https://www.youtube.com/watch?v=Gs7ijBsc4Yk' \
  'https://www.youtube.com/watch?v=jEUHvkhUD_w' \
  'https://www.youtube.com/watch?v=vXNrzWe5cNI' \
  'https://www.youtube.com/watch?v=H2nWsau3ItE' \
  'https://www.youtube.com/watch?v=4HcU5leyATA' \
  'https://www.youtube.com/watch?v=jJIOA4GroBw' ;;
esac
