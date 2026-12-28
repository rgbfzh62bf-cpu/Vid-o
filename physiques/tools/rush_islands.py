# Rush -> chaque îlot de voix (séparé par 0,25 s de blanc) transcrit SEUL : les prises ratées et doublons ressortent.
import json,wave,numpy as np
from concurrent.futures import ProcessPoolExecutor as P
w=wave.open('raw/a16.wav');a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
e=np.sqrt(np.convolve(a**2,np.ones(160)/160,'same')[::160]);db=20*np.log10(e+1e-9);fl=np.percentile(db,10);th=max(fl+10,-50)
I=[]
for i in np.where(db>th)[0]:
    if I and i-I[-1][1]<25:I[-1][1]=int(i)
    else:I.append([int(i),int(i)])
I=[(p/100,q/100) for p,q in I if q-p>8]
def go(k):
    from faster_whisper import WhisperModel
    m=WhisperModel('medium',device='cpu',compute_type='int8',cpu_threads=2);o=[]
    for s,t in I[k::2]:
        x=np.concatenate([np.zeros(4800,np.float32),a[max(0,int((s-.08)*16000)):int((t+.1)*16000)],np.zeros(4800,np.float32)])
        g,_=m.transcribe(x,language='fr',beam_size=3,condition_on_previous_text=False,word_timestamps=True)
        o.append((s,t,[(q.word.strip(),round(float(q.start)+s-.38,2)) for r in g for q in r.words]))
    return o
if __name__=='__main__':
    print('plancher',round(float(fl),1),'seuil',round(float(th),1),'voix p95',round(float(np.percentile(db,95)),1))
    with P(2) as x: R=sorted(sum(x.map(go,[0,1]),[]))
    json.dump(R,open('raw/islands.json','w'),ensure_ascii=False)
    for s,t,W in R: print(s,t,' '.join(f'{w}@{b}' for w,b in W))
