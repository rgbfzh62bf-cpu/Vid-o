# Îlots choisis (raw/islands.json, transcrits un par un) -> coupe des pauses internes -> plan.json
import json, wave, numpy as np
B='/home/user/Vid-o/proteines/'; R=B+'raw/'
I={d['i']:d for d in json.load(open(R+'islands.json'))}
PICK=[3,4, 9, 11, 14,16, 18, 27,28,24,30,31, 32,33, 34,35,36, 39,40]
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
        if n==len(PICK)-1 and m==len(parts)-1: a1+=2.4   # fin : on laisse tourner sous le carton (pas d'image figée)
        out.append({'id':f'i{i}_{m}','src':'IMG_1703.MOV','src_in':round(a0,3),'src_out':round(a1,3),'start':round(T,3)}); T+=a1-a0; out[-1]['end']=round(T,3)
json.dump(out,open(B+'plan.json','w'),indent=1)
print('plans',len(out),'total',round(T,2))
