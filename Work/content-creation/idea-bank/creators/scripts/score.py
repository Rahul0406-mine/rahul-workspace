import json,csv,math
m=json.load(open('merged2.json'))
DEPTH={5:'MichLieben ericnowoslawski coldemailchris Alexzartarian TaylorAHaren atishay-jain-hyperke MitchellKeller_ deepline-gtm hlibstorchak matthewlucero Patrick-TheKiln Tim-Yakubson nickabraham12 nathanlippi sabonagy',
4:'BlueprintGTM gtm-engineer-school smartleadai InstantlyAI leadgenjay michaelsaruggia Cbwritescopy HoaniCtaylor DavidWalkerDobson cargohq RichardCIllingworth AaronxShepherd gtm_engineering_ai NishkarshAgarwal XaviercaffreyGTM JaydenLeilua1 SCULPTbyClay heyreach 30MPC exitfivemedia say2neeraj TheSignal-club AlexVacca chris.bussing goglencoco codyschneiderx',
3:'TimYakubsonUnfiltered gtmstrategist JordanPlatten jasondbay joshbraunsales GTM_now Unifygtm CommonRoomHQ xgrid focalvc TOPLINE-Media salesforge Connor-Murray JoshDueckBiz MichaelGardinerB2B Automatewithmarc wizacom GrowWithClay GTMwithDeepika cs2-gtmops revopscoop gtmena.by.iskalallc',
2:'AlexBerman lemlist apolloio shivamguptab2b avrageyt _sauravgupta revpartners nicksaraev nateherk',1:'patrickdang'}
D={('@'+h).lower():s for s,hs in DEPTH.items() for h in hs.split()}
def act(n):
  if n is None: return None
  return 0 if n==0 else 2 if n==1 else 3 if n<=3 else 4 if n<=7 else 5
def eng(v,f):
  if not v or not f: return None
  x=v/f; return 5 if x>=.5 else 4 if x>=.2 else 3 if x>=.1 else 2 if x>=.05 else 1
def foc(r):
  g,t=r.get('gtm_relevant_count_est'),r.get('total_posts')
  if g is None or not t: return None
  return min(1,g/t)
out=[]
for r in m:
  h=(r.get('handle') or '').lower()
  d=D.get(h); a=act(r.get('posts_last_30d')); e=eng(r.get('typical_views'),r.get('followers')); f=foc(r)
  if d is None or r.get('followers') in (None,0) or (r.get('followers') or 0)<20:
    s=None
  else:
    s=round(0.4*d+0.25*5*(f if f is not None else .5)+0.2*(a if a is not None else 1)+0.15*(e if e is not None else 2),2)
  r.update(depth_score=d,activity_score=a,engagement_score=e,gtm_share=None if f is None else round(f,2),score=s)
  out.append(r)
out.sort(key=lambda r:(r['score'] is None,-(r['score'] or 0)))
json.dump(out,open('scored.json','w'),indent=1)
for i,r in enumerate(out,1):
  if r['score']: print(i,r['score'],r['handle'],r.get('followers'),r.get('posts_last_30d'),r['depth_score'],r['gtm_share'],r['engagement_score'],r.get('type'))
