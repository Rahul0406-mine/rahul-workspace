python3 - <<'P' > /tmp/jobs.txt
from cats import *
for k,(n,f,h,s) in CATS.items():
    for q in ['plain']+s.split(): print(f'{k}-{q}')
P
split -n l/3 /tmp/jobs.txt /tmp/jb_
