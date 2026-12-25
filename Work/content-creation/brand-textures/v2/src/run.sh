echo "$*" | tr ' ' '\n' | timeout 280 xargs -P4 -n2 python3 cats.py 2>&1 | grep -v Warn | tail -60
