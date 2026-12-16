#!/bin/bash
cd /home/rahulk/Work/Workspace
R=Work/diagrams/creator-analysis/raw
mkdir -p $R
# Nick first
NICK=$(ls Videos/*5C_l4yBFeq8*.mp4)
id_of(){ sed -E 's/.*\[([^]]+)\]\.mp4/\1/' <<<"$1"; }
tmp/venv-frames/bin/python -I tmp/scripts/creator/visual.py "$NICK" $R/5C_l4yBFeq8
tmp/venv-frames/bin/python -I tmp/scripts/creator/audio.py $R "$NICK" &
A=$!
for f in Videos/*.mp4; do printf '%s\0' "$f"; done | xargs -0 -P 2 -I{} bash -c 'id=$(sed -E "s/.*\[([^]]+)\]\.mp4/\1/" <<<"$1"); tmp/venv-frames/bin/python -I tmp/scripts/creator/visual.py "$1" '"$R"'/$id' _ {}
wait $A
tmp/venv-frames/bin/python -I tmp/scripts/creator/audio.py $R Videos/*.mp4
echo ALL DONE
