# blocs de parole (pauses >= 0,45 s) -> transcription par bloc -> raw/islands.json [s,e,texte,regard_ok]
import json, wave, numpy as np, subprocess
from faster_whisper import WhisperModel
R='/home/user/Vid-o/top10-gras/raw/'
w=wave.open(R+'a.wav'); a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
hop=160; e=np.sqrt(np.convolve(a**2,np.ones(hop)/hop,'same')[::hop]); db=20*np.log10(e+1e-9); th=np.percentile(db,10)+8
snd=db>=th; I=[];i=0;n=len(snd)
while i<n:
    if snd[i]:
        j=i
        while True:
            while j<n and snd[j]: j+=1
            k=j
            while k<n and not snd[k]: k+=1
            if k<n and (k-j)<45: j=k
            else: break
        if (j-i)>=30: I.append((i/100,j/100))
        i=j
    else: i+=1
off=np.load(R+'off.npy')
m=WhisperModel('medium',device='cpu',compute_type='int8',cpu_threads=4)
out=[]
for s,t in I:
    x=a[int(s*16000):int(t*16000)]
    txt=' '.join(z.text.strip() for z in m.transcribe(np.pad(x,(8000,8000)),language='fr',condition_on_previous_text=False,vad_filter=False)[0])
    o=off[int(s*10):int(np.ceil(t*10))]
    out.append([round(s,2),round(t,2),txt,round(float(o.mean()),2) if len(o) else 0])
    print(f'{s:7.2f}-{t:7.2f} off{out[-1][3]:.2f} | {txt}',flush=True)
json.dump(out,open(R+'islands.json','w'),ensure_ascii=False)
