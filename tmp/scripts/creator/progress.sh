#!/bin/bash
cd /home/rahulk/Work/Workspace
R=Work/diagrams/creator-analysis/raw
tot=0; got=0; nv=0; na=0; n=0
printf '%-13s %6s %8s %6s\n' VIDEO FRAMES PICTURE SOUND
for f in Videos/*.mp4; do
  id=$(sed -E 's/.*\[([^]]+)\]\.mp4/\1/' <<<"$f")
  d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$f"); d=${d%.*}
  fr=$(ls $R/$id/frames_1s 2>/dev/null | wc -l); pct=$(( fr*100/d )); ((pct>100)) && pct=100
  # picture = 70% of the work (saving frames 30, reading text and colours 70); sound = 30%
  if [ -e $R/$id/.visual_done ]; then v=100; p=done; ((nv++)); else v=$(( pct*30/100 )); p=$([ $fr -gt 0 ] && echo running || echo waiting); fi
  if [ -e $R/$id/audio.json ]; then a=100; s=done; ((na++)); else a=0; s=waiting; fi
  printf '%-13s %5s%% %8s %6s\n' $id $pct $p $s
  tot=$((tot+d)); got=$((got + d*(v*70+a*30)/100)); ((n++))
done
echo
echo "Overall: $((got/tot))%   Picture done: $nv/$n   Sound done: $na/$n"
pgrep -f 'creator/run.sh' >/dev/null && echo "Status: running" || echo "Status: not running ($(tail -1 tmp/scripts/creator/run.log))"
