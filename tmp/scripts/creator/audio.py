import sys, os, json, fcntl, glob, subprocess, re
import numpy as np, librosa
from faster_whisper import WhisperModel
root=sys.argv[1]; model=WhisperModel("base.en",device="cpu",compute_type="int8",cpu_threads=4)
for vid in sys.argv[2:]:
    vid_id=re.search(r"\[([^\]]+)\]\.mp4$",vid).group(1); out=f"{root}/{vid_id}"; os.makedirs(out,exist_ok=True)
    lock=open(out+"/.audio.lock","w")
    try: fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
    except BlockingIOError: continue
    if os.path.exists(out+"/audio.json"): continue
    wav=out+"/audio.wav"
    subprocess.run(["ffmpeg","-v","error","-y","-i",vid,"-ac","1","-ar","16000",wav],check=True)
    y,sr=librosa.load(wav,sr=16000)
    segs,_=model.transcribe(y,word_timestamps=True,vad_filter=True,beam_size=1)
    tr=[{"start":s.start,"end":s.end,"text":s.text.strip(),"words":[[w.word.strip(),round(w.start,2),round(w.end,2)] for w in s.words]} for s in segs]
    json.dump(tr,open(out+"/transcript.json","w"))
    hop=512; rms=librosa.feature.rms(y=y,hop_length=hop)[0]; t=librosa.frames_to_time(np.arange(len(rms)),sr=sr,hop_length=hop)
    env=librosa.onset.onset_strength(y=y,sr=sr,hop_length=hop)
    on=librosa.onset.onset_detect(onset_envelope=env,sr=sr,hop_length=hop,units="time")
    words=[w for s in tr for w in s["words"]]
    voiced=np.zeros(len(t),bool)
    for _,a,b in words: voiced[np.searchsorted(t,a-.1):np.searchsorted(t,b+.1)]=True
    db=20*np.log10(rms+1e-6)
    gap=db[~voiced]; v=db[voiced]
    # strong onsets outside speech: candidate sound effects
    idx=librosa.time_to_frames(on,sr=sr,hop_length=hop); idx=idx[idx<len(env)]
    thr=np.percentile(env,97)
    cand=[round(float(t[i]),2) for i in idx if not voiced[i] and env[i]>thr]
    mins=len(y)/sr/60
    json.dump({"duration":len(y)/sr,"words":len(words),"wpm":round(len(words)/mins,1),
      "speech_wpm":round(len(words)/(voiced.sum()*hop/sr/60),1),
      "voice_db_median":round(float(np.median(v)),1),"gap_db_median":round(float(np.median(gap)),1),
      "gap_db_p10":round(float(np.percentile(gap,10)),1),
      "tempo_bpm":float(np.atleast_1d(librosa.feature.tempo(onset_envelope=env,sr=sr,hop_length=hop))[0]),
      "loudness_per_sec":[round(float(db[(t>=s)&(t<s+1)].mean()),1) for s in range(int(len(y)/sr))],
      "nonspeech_onsets":cand},open(out+"/audio.json","w"))
    os.remove(wav); print(vid_id,"audio done",flush=True)
