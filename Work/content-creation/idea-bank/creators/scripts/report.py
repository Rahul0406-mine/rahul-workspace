import json,csv,sys
r=json.load(open('scored.json'))
PICK={'@ericnowoslawski':'Seed. Signal tests, list building and subject-line data with real numbers; ~280 GTM videos.',
'@MichLieben':'Full live builds of cold email systems in Claude Code plus live teardowns of real businesses.',
'@coldemailchris':'Volume outbound with real numbers (942K emails a month), a free 6-lesson course and infrastructure.',
'@Tim-Yakubson':'Seed. 6-hour Clay course, GTM engineer roadmap, deliverability and tool courses; ~220 GTM videos.',
'@BlueprintGTM':'Seed. Jordan Crawford\'s data-first messaging and "why AI outbound fails" thinking; the opinion layer the others lack.',
'@TaylorAHaren':'Offer design and copy from a 12.2M-email analysis; views run above his subscriber count, so best for hooks.',
'@matthewlucero':'Setup-to-scale cold email method: 1h Clay guide, 3h Smartlead course, live campaign fixes.',
'@Alexzartarian':'Hour-long interviews with operators (Smartlead founder, Nick Abraham, Richard Illingworth): many voices in one archive.',
'@atishay-jain-hyperke':'Signal-based outbound for SaaS with numbers from 100+ clients and a full Claude Code cold email system.',
'@hlibstorchak':'GTM OS in Claude Code, Clay vs Claude Code, signal campaigns: closest to your one-person GTM system.',
'@MitchellKeller_':'2h50 Claude Code course for GTM engineers, data tools tested on ~9K records. Quiet in the last 30 days.',
'@deepline-gtm':'Named GTM engineers at Ramp, Notion and Vercel show their real internal systems; deepest "GTM as code" library.'}
ADD={'@Patrick-TheKiln':'4 videos, all deep (1h22 GTM engineering walkthrough). Pull whole.',
'@nathanlippi':'11 long interviews with top GTM engineers (Everett Berry, Yash Tekriwal, Joe Rhew). Pull whole.',
'@gtmstrategist':'Seed. Only ~60 GTM videos and a small channel; pull whole for the positioning and strategy layer.',
'@sabonagy':'Narrowest infrastructure voice (SMTP, inbox matching, blacklists). Pull only if infra topics come out thin.',
'@exitfivemedia':'Best positioning and B2B marketing source on YouTube; covers the gap the outbound channels leave.'}
def fmt(n):
  if n is None: return ''
  n=float(n); return f"{n/1e6:.2f}M" if n>=1e6 else (f"{n/1e3:.1f}K" if n>=1e3 else f"{int(n)}")
def esc(s): return str(s if s is not None else '').replace('|','/').replace('\n',' ')
ver=[x for x in r if x['score'] is not None]
rest=[x for x in r if x['score'] is None]
L=[];w=L.append
w("# YouTube GTM creators: scored list and deep-pull set (2026-12-22)\n")
w(open('fixed.md').read())
w("## 1. What this list says\n")
act=sum(1 for x in ver if (x.get('posts_last_30d') or 0)>0)
w(f"- {len(r)} YouTube rows in total: {len(ver)} channels read and scored, {len(rest)} that are seeds with no channel, near-empty channels or unverified leads (section 7).")
w(f"- {act} of the {len(ver)} scored channels uploaded in the last 30 days (since 2026-11-22).")
w("- The deep GTM practitioners on YouTube are small: most of the 12 picks have 600 to 20K subscribers. The big channels (Nick Saraev 687K, Nate Herk 1.19M, Patrick Dang 443K, Jordan Platten 400K, Alex Berman 174K) have drifted to general AI or money content, so their GTM share is under 25% or their recent uploads are thin.")
w("- Cold email and Claude Code for GTM are crowded. RevOps and positioning are thin on YouTube: every RevOps channel found is under 2K subscribers with tens of views per video, and Exit Five is the only solid positioning source. That gap is either an open lane for you or a sign those topics live on X and in newsletters.")
w("- Vendor channels (Instantly, Smartlead, Salesforge, Apollo, lemlist) have big subscriber counts but low views per video (often under 5% of subscribers) and a lot of product how-to. Smartlead and Instantly have some real teardowns; the rest are low value for an idea bank.\n")
w("## 2. Proposed deep-pull set (12 channels, about 2,100 GTM videos)\n")
w("Picked on depth and how much of the channel is really GTM, then activity and engagement, not subscriber count. Each pick covers a different part of the GTM map (section 3).\n")
w("| # | Channel | Subs | Uploads, last 30 days | GTM videos (est.) | Why |\n|---|---|---|---|---|---|")
tot=0
for i,(h,why) in enumerate(PICK.items(),1):
  x=next(y for y in r if (y.get('handle') or '').lower()==h.lower())
  tot+=x.get('gtm_relevant_count_est') or 0
  w(f"| {i} | [{esc(x['name'])}](https://www.youtube.com/{x['handle']}) | {fmt(x.get('followers'))} | {esc(x.get('posts_last_30d'))} | {esc(x.get('gtm_relevant_count_est'))} | {why} |")
w(f"\nTotal: about {tot:,} GTM-relevant videos (estimates). Small add-ons, cheap because their archives are short:\n")
for h,why in ADD.items():
  x=next(y for y in r if (y.get('handle') or '').lower()==h.lower())
  w(f"- **{esc(x['name'])}** ({x['handle']}, {fmt(x.get('followers'))} subs): {why}")
w("\nLeft out on purpose: Nick Saraev, Nate Herk, Patrick Dang and Jordan Platten (mostly non-GTM now), Alex Berman (recent uploads are short tool promos), Nick Abraham and Richard Illingworth (strong archives, but no uploads for about 5 months; Alex Zartarian's interviews already carry both voices), vendor channels apart from the add-ons above.\n")
w("## 3. Topic overlap in the deep-pull set\n")
w("| Topic | Channels that cover it | Overlap |\n|---|---|---|")
w("| Cold email infrastructure and deliverability | Matt Lucero, Christian Plascencia, Alex Zartarian, Tim Yakubson (+ Sabo Nagy add-on) | High: 4 sources; enough for a full map |")
w("| Claude Code and AI for GTM | Michel Lieben, Mitchell Keller, Hlib Storchak, Deepline, Eric Nowoslawski, Atishay Jain | Very high: 6 sources; expect repeats after the first 3 |")
w("| Signals and triggers | Eric Nowoslawski, Atishay Jain, Deepline, Hlib Storchak | Medium |")
w("| Offers and copy | Taylor Haren, Eric Nowoslawski (subject lines), Christian Plascencia | Medium |")
w("| Clay and data tools | Tim Yakubson, Eric Nowoslawski, Matt Lucero, Mitchell Keller | Medium |")
w("| GTM engineering as a role and career | Tim Yakubson, Nathan Lippi, Patrick Spychalski | Low |")
w("| Messaging, data-first GTM, opinion | Jordan Crawford | Low: one voice |")
w("| GTM strategy and positioning | Maja Voje, Exit Five (add-ons) | Low: one or two voices |")
w("| RevOps | none in the set; RevOps Co-op is the only active option and it is shallow on screen | Gap |\n")
w("## 4. Can the next step run with zero spend? (YouTube)\n")
w("- **Cloud sessions cannot download from YouTube.** I tested `yt-dlp` from this cloud session on 2026-12-22: the network proxy refuses youtube.com (HTTP 403). WebFetch of youtube.com and of Social Blade also failed.")
w("- **The cloud browser can read YouTube pages without signing in.** Every figure in this list was read that way (channel /videos pages, search pages). That is enough for discovery and metadata, but too slow for 2,000 transcripts.")
w("- **Transcripts have to be pulled on vicky.** The repo already has the free pipeline: `scripts/ingest-video.sh` calls `.claude/skills/longform-study/scripts/fetch.py` (yt-dlp captions, no cookies, no login) for long-form and `shorts-study/scripts/extract.py` (yt-dlp plus faster-whisper) for shorts. It worked for the earlier long-form and 36-shorts studies. I did not run it in this task.")
w("- **Suggested way to run it:** captions only (`--skip-download`, auto-subs), no video files, in batches per channel with pauses to avoid YouTube rate limits, then push the transcripts with `scripts/push-to-git.sh`. Whisper is only needed where a video has no captions.")
w("- Instagram and X feasibility is being checked by the vicky session that is finding those accounts.\n")
w("## 5. How each channel was scored\n")
w("Score out of 5 = 0.40 x depth + 0.25 x GTM share + 0.20 x activity + 0.15 x engagement.\n")
w("- **Depth (1-5):** my judgment from each helper's depth note (real builds, workflows, numbers and teardowns score high; hype or product clips score low). It was judged from titles, lengths and descriptions, not from watching videos.")
w("- **GTM share:** estimated GTM-relevant videos divided by total videos, scaled to 0-5.")
w("- **Activity:** uploads since 2026-11-22: 0 = 0, 1 = 2, 2-3 = 3, 4-7 = 4, 8+ = 5.")
w("- **Engagement:** typical recent views divided by subscribers: 50%+ = 5, 20%+ = 4, 10%+ = 3, 5%+ = 2, below = 1.")
w("- Where a figure was missing, a neutral middle value was used. Typical views and GTM video counts are estimates throughout.\n")
w("## 6. All scored channels\n")
w("| Rank | Channel | Type | Subs | Uploads 30d | Latest upload | Typical views | GTM videos (est.) | Depth | Score | Pick |\n|---|---|---|---|---|---|---|---|---|---|---|")
for i,x in enumerate(ver,1):
  h=(x.get('handle') or '')
  pk='deep pull' if h in PICK else ('add-on' if h in ADD else '')
  w(f"| {i} | [{esc(x['name'])}](https://www.youtube.com/{h}) | {esc(x.get('type'))} | {fmt(x.get('followers'))} | {esc(x.get('posts_last_30d'))} | {esc(x.get('latest_post_date'))[:40]} | {fmt(x.get('typical_views'))} | {esc(x.get('gtm_relevant_count_est'))} | {esc(x.get('depth_score'))} | {x['score']} | {pk} |")
w("\nFull notes per channel (topics, formats, depth and engagement notes, sources) are in the CSV beside this file.\n")
w("## 7. Seeds with no channel, near-empty channels and unverified leads\n")
for x in rest:
  w(f"- **{esc(x['name'])}** {esc(x.get('handle'))}: {esc(x.get('notes') or x.get('depth_note'))[:200]}")
w("\n## 8. Sources and caveats\n")
w("- All figures were read on 2026-12-22 from youtube.com pages in a cloud browser without signing in, by four parallel searches (named channels, general search, tool and Claude Code search, outbound search). Duplicates were merged on handle; where two readings differed, the fuller row was kept and the other is in the CSV column `alt_reading`.")
w("- Relative dates (\"3 days ago\") were read as shown, so \"uploads in the last 30 days\" can be off by a video or two.")
w("- Seeds Noemie Jacquemin, Louis Van Wyk and Alex Fine have no YouTube channel; Louis Van Wyk likely appears on ColdIQ's channels. Kyle Poyar, Kevin Dorsey, Jesse Ouellette and Brandon Charleston also had none.")
w("- The working raw data is `youtube-creators-2026-12-22.json` beside this file; the scripts that merged and scored it are in `scripts/`.")
open(sys.argv[1],'w').write('\n'.join(L)+'\n')
cols=['score','name','platform','handle','url','type','followers','followers_text','total_posts','posts_last_30d','cadence','latest_post_date','typical_views','gtm_relevant_count_est','gtm_share','depth_score','activity_score','engagement_score','main_topics','formats','depth_note','engagement_note','estimate_fields','source','read_on','seed','found_by','alt_reading','notes']
with open(sys.argv[2],'w',newline='') as f:
  cw=csv.writer(f); cw.writerow(cols+['pick'])
  for x in r:
    h=x.get('handle') or ''
    cw.writerow([ '; '.join(map(str,x.get(c))) if isinstance(x.get(c),list) else (json.dumps(x.get(c)) if isinstance(x.get(c),dict) else x.get(c)) for c in cols]+['deep pull' if h in PICK else 'add-on' if h in ADD else ''])
print('ok',len(ver),len(rest),tot)
