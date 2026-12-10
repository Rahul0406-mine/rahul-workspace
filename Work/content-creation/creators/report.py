import json,collections
r=[json.loads(l) for l in open('creators.jsonl')]
def N(x):
    x=float(x or 0)
    return f"{x/1e6:.1f}M" if x>=1e6 else (f"{x/1e3:.0f}k" if x>=1e4 else f"{x:,.0f}")
def esc(s): return str(s or '').replace('|','/').replace('\n',' ')
SEG=[('losing-clients','Losing clients about as fast as winning them'),('capacity','Cannot take on more clients'),('selling-stops','Selling stops without the founder'),('new-buyers','Not enough new buyers coming in')]
L=[]
w=L.append
c=collections.Counter(x['origin'] for x in r)
plat=collections.Counter(p for x in r for p in x['platforms'])
w("# Creator list: GTM and founder audience, LinkedIn, X and Substack (2026-12-09)\n")
w("Merges the earlier GTM lists with creators found in the X and Substack library and the Taplio logs. Data: `Work/content-creation/creators/creators.jsonl` (rebuild with `build.py`). Chat `.machine/chats/2026-12-09-creator-list-merge/`, plan `plan-creator-list-merge.md`, task PARK-219.\n")
w("## 1. Conclusions\n")
seg_n={k:sum(1 for x in r if k in x['segments']) for k,_ in SEG}
w(f"- {len(r)} creators in total: {c['earlier']} only from the earlier lists, {c['earlier+logs']} in both, {c['logs']} found only in the logs. Platform tags overlap (one creator can sit on several): {', '.join(f'{k} {v}' for k,v in plat.most_common())}.")
w("- The earlier lists serve the job hunt (follow GTM engineers). The logs serve the founder audience work (who writes about the four segments' pains) and format study. The two groups barely overlap: only 17 creators appear in both, so the hunt list and the founder-audience list are separate lists.")
w(f"- Creators matched to a segment by a search that surfaced them: losing clients {seg_n['losing-clients']}, cannot take more clients {seg_n['capacity']}, selling stops {seg_n['selling-stops']}, new buyers {seg_n['new-buyers']}. A match means a search for that pain returned them, not that they are the best voice on it.")
w("- Reach numbers exist only for X Articles (views, bookmarks), LinkedIn posts (likes, followers) and the 149 top Substack publications. Substack creators found by segment search have a link and a title but no reach number yet (an open gap, section 6).")
w("- No creator in this list is verified beyond the listing. Evidence tier for log rows: observed (the number was on a platform page on 2026-12-09, nothing checked outside it). Earlier rows keep their tiers: self claim, cited or inference.\n")
w("## 2. How creators were selected\n")
w("Tests fixed before the counts were read. Earlier creators are kept whatever the numbers say. New creators from the logs enter only if they pass the test for their platform; the number that passed is whatever it was.\n")
w("| Platform | Test | Examined | Passed (new or merged) |\n|---|---|---|---|")
w("| LinkedIn (Taplio logs) | One logged post with 1,000 or more likes, or two or more posts with 100 or more likes | 511 authors | 125 new, 10 merged into earlier creators |")
w("| X (Articles) | One Article with 1,000,000 or more views, or an Article with 100,000 or more views that a segment search returned | 612 authors | 149 new, 10 merged into earlier creators (2 of those, Fivos Aresti and Dan Rosenthal, are below the test and kept as earlier creators) |")
w("| Substack top posts | Two or more of the logged top posts with 500 or more likes | 149 publications | 44 new, 2 merged |")
w("| Substack segment search | Any publication a segment search returned (no reach test possible) | 118 publications | 118 new |\n")
def line(x,cols):
    return "| "+" | ".join(esc(c) for c in cols)+" |"
w("## 3. Founder audience, by segment\n")
w("Creators whose content a segment search returned. Sorted by the reach number where one exists.\n")
for k,t in SEG:
    xs=[x for x in r if k in x['segments']]
    w(f"### {t} ({len(xs)})\n")
    w("| Id | Creator | Platform | Reach number | Best item | Evidence |\n|---|---|---|---|---|---|")
    def key(x):
        n=x['numbers']; return -(n.get('x_best_views') or n.get('li_best_likes') or n.get('ss_best_likes') or 0)
    for x in sorted(xs,key=key):
        n=x['numbers']
        if 'x_best_views' in n: reach=f"{N(n['x_best_views'])} views, {N(n['x_best_bookmarks'])} bookmarks"; best=f"[{esc(n['x_best_title'])[:70]}]({n['x_best_url']})"
        elif 'li_best_likes' in n: reach=f"{N(n['li_best_likes'])} likes, {N(n['li_followers'])} followers"; best=f"[post]({n['li_best_url']})"
        elif 'ss_best_hit_url' in n: reach="none yet"; best=f"[{esc(n['ss_best_hit_title'])[:70]}]({n['ss_best_hit_url']})"
        else: reach="none"; best=''
        h=x['handle'] or ''
        w(line(x,[x['id'],x['name']+(f" ({h})" if h else ''),'/'.join(x['platforms']),reach,best,'observed']))
    w("")
w("## 4. Format models (broad, not about a segment)\n")
for pl,ttl,fn in [('x','X Articles, by best views',lambda x:-x['numbers'].get('x_best_views',0)),('linkedin','LinkedIn, by best likes',lambda x:-x['numbers'].get('li_best_likes',0)),('substack','Substack top publications, by best post likes',lambda x:-(x['numbers'].get('ss_best_likes') or 0))]:
    xs=[x for x in r if pl in x['platforms'] and 'format' in x['purpose'] and not any(s in x['segments'] for s,_ in SEG) and {'x':'x_best_views','linkedin':'li_best_likes','substack':'ss_best_likes'}[pl] in x['numbers']]
    w(f"### {ttl} ({len(xs)})\n")
    w("| Id | Creator | Reach number | Best item | Earlier list |\n|---|---|---|---|---|")
    for x in sorted(xs,key=fn):
        n=x['numbers']
        if pl=='x': reach=f"{N(n['x_best_views'])} views, {N(n['x_best_bookmarks'])} bookmarks, {n['x_articles_logged']} Articles logged"; best=f"[{esc(n['x_best_title'])[:70]}]({n['x_best_url']})"
        elif pl=='linkedin': reach=f"{N(n['li_best_likes'])} likes, {N(n['li_followers'])} followers, {n['li_posts_logged']} posts logged"; best=f"[post]({n['li_best_url']})"
        else: reach=f"{N(n['ss_best_likes'])} likes, {n['ss_posts_500plus_likes']} posts at 500 or more"; best=f"[post]({n['ss_best_url']})"
        w(line(x,[x['id'],x['name']+(f" ({x['handle']})" if x['handle'] else ''),reach,best,'yes' if x['earlier_lists'] else '']))
    w("")
w("## 5. Earlier lists (job hunt and named creators)\n")
w("Verdicts are the earlier ones (follow list 2026-11-18, judged.yaml, creators.yaml, algorithm note 2026-12-09). Not re-judged here. Lists: F follow list, J judged, C creators.yaml, A algorithm note.\n")
e=[x for x in r if x['origin']!='logs']
w(f"{len(e)} rows. Handles are blank unless an earlier source or a log gave them; none were verified.\n")
w("| Id | Name | Platforms | Earlier verdict | Lists | Note | Seen again in logs |\n|---|---|---|---|---|---|---|")
for x in e:
    w(line(x,[x['id'],x['name']+(f" ({x['handle']})" if x['handle'] else ''),'/'.join(x['platforms']),x['verdict_earlier'],' '.join(x['earlier_lists']),x['note'],'yes' if x['origin']=='earlier+logs' else '']))
w("")
w("## 6. Limits and open items\n")
w("- Substack segment-search publications are named by their web address because the search results carry no publication name. Some are founders' personal pages, some are course sellers; none were read beyond the one hit.")
w("- LinkedIn rows have no profile link: the Taplio logs hold post links, not profile links. Followers are Taplio's rounded figure.")
w("- X handles come from the search listing; the writer name field is sometimes wrong (for example a row named LIVE).")
w("- A segment match for X Articles only means the search phrase returned the Article. Many top hits are general Claude tutorials, not about the pain, so topical fit is unchecked; read the title before trusting the tag.")
w("- Handles and links for the earlier creators were never verified; I left blank every handle no source gave me.")
w("- Segment tags for X come from my mapping of search phrases to segments (for example 'delegate delivery' to cannot take on more clients). A creator can carry several.")
w("- The earlier search listed over 100 more names marked not yet judged (ColdIQ tech stack owners, 65 swan-gtm practitioners, Clay marketplace builders, podcast guests); they are not rows here because there is no evidence beyond the name. Source: `creators.yaml`, section not_yet_judged.")
w("- Do founders with 10 or more clients read these creators? Not tested. This list shows who writes, not who is read by the buyer.")
open('/home/rahulk/Work/Workspace/Brain/MACHINE/knowledge/creator-list-2026-12-09.md','w').write("\n".join(L)+"\n")
print(len(L))
