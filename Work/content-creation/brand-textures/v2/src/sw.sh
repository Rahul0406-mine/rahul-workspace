S="$*"; echo $S | tr ' ' '\n' | xargs -P4 -n3 python3 swatch.py 2>&1 | tail -50; cd /home/claude/prev; montage $(for s in $S; do echo sw_$s.png; done) -tile 3x -geometry 620x520+4+4 sw.png
