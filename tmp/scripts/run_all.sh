#!/bin/bash
cd /home/rahulk/Work/Workspace
for f in Videos/*.mp4; do
  id=$(echo "$f" | sed -E 's/.*\[([^]]+)\]\.mp4/\1/')
  [ "$id" = 5C_l4yBFeq8 ] && continue
  mkdir -p tmp/frames/$id
  rm -rf tmp/frames/$id/_raw/*.jpg 2>/dev/null
  tmp/venv-frames/bin/python -I tmp/scripts/extract.py "$f" tmp/frames/$id
done > tmp/frames/filter_log.jsonl 2>tmp/frames/filter_err.log
