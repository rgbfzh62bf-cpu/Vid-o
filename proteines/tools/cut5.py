# Îlots choisis (raw/islands.json, transcrits un par un) -> coupe des pauses internes -> plan.json
import os as _o; B=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)))+'/'
import json as _j; CFG=_j.load(open(B+'project.json'))
import json, wave, numpy as np
R=B+'raw/'
I={d['i']:d for d in json.load(open(R+'islands.json'))}
PICK=CFG['pick']
w=wave.open(R+'a16.wav'); a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
hop=160; e=np.sqrt(np.convolve(a**2,np.ones(hop)/hop,'same')[::hop]); db=20*np.log10(e+1e-9); th=np.percentile(db,10)+11
P0,P1,GAP,KEEP=0.10,0.14,0.25,0.10
out=[];T=0
for n,i in enumerate(PICK):
    s0,s1=I[i]['s'],I[i]['e']; sp=db[int(s0*100):int(s1*100)]>=th
    parts=[];st=s0;j=0;L=len(sp)
    while j<L:
        if not sp[j]:
            k=j
            while k<L and not sp[k]: k+=1
            if (k-j)/100>=GAP and j>0 and k<L: parts.append((st,s0+j/100)); st=s0+k/100
            j=k
        else: j+=1
    parts.append((st,s1))
    for m,(p,q) in enumerate(parts):
        a0=p-(P0 if m==0 else KEEP/2); a1=q+(P1 if m==len(parts)-1 else KEEP/2)
        if n==len(PICK)-1 and m==len(parts)-1: a1+=CFG.get('tail',2.4)   # fin : on laisse tourner sous le carton (pas d'image figée)
        out.append({'id':f'i{i}_{m}','src':CFG['src'],'src_in':round(a0,3),'src_out':round(a1,3),'start':round(T,3)}); T+=a1-a0; out[-1]['end']=round(T,3)
json.dump(out,open(B+'plan.json','w'),indent=1)
print('plans',len(out),'total',round(T,2))
