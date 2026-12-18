#!/bin/bash
cd "$(dirname "$0")"
# agency recruiters first (hiring for other companies), then posts of recruiters and GTM Engineering managers
python3 call.py /v1/leads q=GTM 'job_title=Recruitment Consultant' limit=20
python3 call.py /v1/leads q=GTM 'job_title=Talent Partner' limit=20
python3 call.py /v1/leads q=GTM 'job_title=Headhunter' limit=20
python3 call.py /v1/leads q=GTM 'job_title=Recruitment Founder' limit=20
python3 call.py /v1/leads q=GTM 'job_title=Executive Search Consultant' limit=20
python3 posts.py michal-kaplunovsky-00412a9a sandyono chloe-pereiro-881132b8 kim-shipman-7112217 brooklynnance danielle-park14 dominique-luke coletteturner6 julissa-schindler tonyinnouvong pulkit-vadhera-8923127a rajsharmambacpa sergey-cujba-467a10b9 bryanfishkin r-laranjeiro stella-y-yang-16532720 danielsemenuk gurteksingh kelliemoland tejaspardeshi22 jaimejcheng nikola-arsenijevic-9876b3231 george-ky keunbo-hur gemma-louise-jones
