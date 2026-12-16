import json, csv, os, re, glob, collections, statistics as st
import cv2
R="Work/diagrams/creator-analysis/raw"; O="Work/diagrams/creator-analysis/metrics"; os.makedirs(O,exist_ok=True)
def rows(p): return list(csv.DictReader(open(p)))
for d in sorted(glob.glob(R+"/*")):
    vid=os.path.basename(d)
    if not (os.path.exists(d+"/.visual_done") and os.path.exists(d+"/audio.json")): continue
    cuts=rows(d+"/cuts.csv"); m=rows(d+"/motion.csv"); a=json.load(open(d+"/audio.json")); pal=rows(d+"/palette.csv"); ocr=json.load(open(d+"/ocr.json"))
    L=[float(c["length"]) for c in cuts]; dur=a["duration"]
    types=collections.Counter()
    for r in m:
        face=float(r["face_area"]); words=int(r["words"])
        if face>0.035: t="face cam full"
        elif words>=8: t="screen or text heavy"
        elif words>=1: t="graphic with little text"
        else: t="b-roll or no text"
        types[t]+=1
    zooms=[float(r["scale_250ms"]) for r in m if float(r["inliers"])>0.6 and 0.008<abs(float(r["scale_250ms"])-1)<0.12]
    # punch-in cuts: face size jumps between adjacent seconds
    fa=[float(r["face_area"]) for r in m]
    punch=sum(1 for x,y in zip(fa,fa[1:]) if x>0.035 and y>0.035 and abs(y/x-1)>0.2)
    cols=collections.Counter()
    for r in pal:
        for i in range(1,6):
            h=r[f"hex{i}"]; q="#%02x%02x%02x"%tuple(min(255,(int(h[j:j+2],16)//32)*32+16) for j in (1,3,5)); cols[q]+=float(r[f"share{i}"])
    sfx=a["nonspeech_onsets"]; starts=[float(c["start"]) for c in cuts[1:]]
    near=sum(1 for t in sfx if any(abs(t-s)<0.4 for s in starts))
    json.dump({"video":vid,"duration_s":round(dur),"shots":len(L),"cuts_per_min":round((len(L)-1)/(dur/60),2),
      "shot_length_s":{"median":round(st.median(L),2),"p25":round(sorted(L)[len(L)//4],2),"p75":round(sorted(L)[3*len(L)//4],2),"max":round(max(L),1)},
      "shot_type_share_by_time":{k:round(v/len(m),3) for k,v in types.most_common()},
      "zoom":{"seconds_with_scale_change":len(zooms),"share":round(len(zooms)/len(m),3),"median_scale_change_per_250ms":round(st.median([abs(z-1) for z in zooms]),4) if zooms else 0,"punch_in_jumps":punch},
      "speech":{"wpm_overall":a["wpm"],"wpm_while_speaking":a["speech_wpm"]},
      "audio":{"voice_db":a["voice_db_median"],"gap_db":a["gap_db_median"],"quietest_gap_db":a["gap_db_p10"],"tempo_estimate_bpm":round(a["tempo_bpm"]),"strong_onsets_outside_speech":len(sfx),"of_which_within_0.4s_of_cut":near},
      "top_colours":[[k,round(v/len(pal),3)] for k,v in cols.most_common(8)]},open(f"{O}/{vid}.json","w"),indent=1)
    print(vid, "cpm",round((len(L)-1)/(dur/60),2),"med",round(st.median(L),2),"wpm",a["wpm"],"face",round(types["face cam full"]/len(m),2),"gapdb",a["gap_db_median"],"voice",a["voice_db_median"],"onsets",len(sfx))
