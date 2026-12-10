# Prises choisies (début mot, début dernier mot) -> bornes énergie + pauses internes >0.22 s coupées -> plan.json
import json, wave, numpy as np, sys
B='/home/user/Vid-o/top10-triceps/'; R=B+'raw/'; SRC='IMG_1629.MOV'
w=wave.open(R+'b16.wav'); a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
hop=160; e=np.sqrt(np.convolve(a**2,np.ones(hop)/hop,'same')[::hop]); db=20*np.log10(e+1e-9); th=np.percentile(db,10)+14
W=json.load(open(R+'words.json')); WE={round(s,2):en for s,en,_ in W}
S=json.load(open(B+'takes.json'))
P0,P1,GAP,KEEP=0.04,0.07,0.22,0.06
out=[];T=0
for sid,ws,we in S:
    s0=ws-0.25; s1=WE[we]+0.3
    i0,i1=int(s0*100),int(s1*100); v=db[i0:i1]>th
    nz=np.nonzero(v)[0]; s0,s1=s0+nz[0]/100, s0+(nz[-1]+1)/100
    i0,i1=int(s0*100),int(s1*100); sil=db[i0:i1]<th
    parts=[];st=s0;j=0;n=len(sil)
    while j<n:
        if sil[j]:
            k=j
            while k<n and sil[k]: k+=1
            if (k-j)/100>=GAP and j>0 and k<n: parts.append((st,s0+j/100+KEEP/2)); st=s0+k/100-KEEP/2
            j=k
        else: j+=1
    parts.append((st,s1))
    for m,(p,q) in enumerate(parts):
        a0=p-(P0 if m==0 else 0); a1=q+(P1 if m==len(parts)-1 else 0)
        a0=round(a0,3); a1=a0+round((a1-a0)*30)/30  # durée = nb entier d'images (synchro exacte)
        out.append({'id':f'{sid}_{m}','take':sid,'src':SRC,'src_in':round(a0,3),'src_out':round(a1,4),'frames':round((a1-a0)*30),'start':round(T,4)}); T+=a1-a0; out[-1]['end']=round(T,4)
json.dump(out,open(B+'plan.json','w'),indent=1)
print('plans',len(out),'total',round(T,2))
