c(){ o=$(python3 -I call.py /v1/leads "$@"); set -- $(echo "$o" | head -1); echo "$o" | head -1; if [ "$1" = 200 ]; then python3 -I show.py $2; else echo "$o" | sed -n 2,3p; fi; }
