# Mots horodatés précis sur assets/facecam.mp4 : transcription prise par prise + calage sur l'attaque (énergie) -> raw/fwords.json
import json, wave, subprocess, numpy as np
from faster_whisper import WhisperModel
B='/home/user/Vid-o/top10-biceps-2/'
subprocess.run(['ffmpeg','-v','error','-y','-i',B+'assets/facecam.mp4','-ac','1','-ar','16000',B+'raw/fc16.wav'])
w=wave.open(B+'raw/fc16.wav'); a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
P=json.load(open(B+'plan.json')); T={}
for p in P: T.setdefault(p['take'],[p['start'],p['end']]); T[p['take']][1]=p['end']
m=WhisperModel('medium',compute_type='int8',cpu_threads=4)
hop=160; e=np.sqrt(np.convolve(a**2,np.ones(hop)/hop,'same')[::hop]); db=20*np.log10(e+1e-9); th=np.percentile(db,10)+14
def onset(t):  # attaque la plus proche (passage silence->parole) dans ±0.25 s
    i=int(t*100); best=None
    for k in range(max(1,i-25),min(len(db)-1,i+25)):
        if db[k]>=th and db[k-1]<th and (best is None or abs(k-i)<abs(best-i)): best=k
    return best/100 if best is not None else t
out=[]
for k,(s,e2) in T.items():
    s0=max(0,s-0.1); seg=a[int(s0*16000):int((e2+0.1)*16000)]
    r,_=m.transcribe(seg,language='fr',word_timestamps=True,initial_prompt="Exercices biceps : curl inversé, drag curl, spider curl, curl concentration, curl 21, tractions en supination, curl marteau, brachial, pupitre.")
    ws=[(s0+x.start,s0+x.end,x.word.strip(),k) for g in r for x in g.words]
    for i,(st,en,wd,_) in enumerate(ws):
        if i==0: st=onset(st)
        out.append([round(st,3),round(en,3),wd,k])
json.dump(out,open(B+'raw/fwords.json','w'),ensure_ascii=False)
print('mots',len(out))
