import json,glob,re,sys
posts={}
for f in glob.glob('/home/rahulk/Work/Workspace/Work/job-hunt/hiring-demand/raw/taplio-author-*.json')+glob.glob('raw/v1-inspirations-*.json'):
    for p in json.load(open(f)).get('data') or []: posts[p['url'].split('activity:')[-1].strip('/')]=p
com={}
for f in glob.glob('raw/v1-engagement-*.json'):
    for c in json.load(open(f)).get('data') or []: com[c['comment_urn']]=c
def pid(c): return c['post_urn'].split(':')[-1]
