# Plan de coupe : prises choisies (fenêtres approx.), bornes recalées sur l'énergie, pauses internes > 0.22 s coupées -> plan.json
import json, wave, numpy as np
D='/home/user/Vid-o/proteines/'
w=wave.open(D+'raw/a16.wav'); a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
hop=160; e=np.sqrt(np.convolve(a**2,np.ones(hop)/hop,'same')[::hop]); db=20*np.log10(e+1e-9); th=np.percentile(db,10)+14
S=[('hook',4.2,8.5),('stat',52.3,58.6),('mini',66.8,71.6),('reseaux',91.1,98.6),('meta',149.2,156.3),('kg',171.4,174.5),
   ('poulet',181.9,186.1),('cabillaud',204.2,207.7),('fromage',214.4,217.2),('reste',225.7,228.0),('laisse',242.9,245.7),
   ('cta1',260.8,264.2),('cta2',278.0,283.8)]
P0,P1,GAP,KEEP=0.04,0.07,0.22,0.06
out=[];T=0;cuts=0
for sid,w0,w1 in S:
    i0,i1=int(w0*100),int(w1*100); v=np.where(db[i0:i1]>=th)[0]
    s0=w0+v[0]/100; s1=w0+(v[-1]+1)/100
    i0,i1=int(s0*100),int(s1*100); sil=db[i0:i1]<th
    parts=[];st=s0;j=0;n=len(sil)
    while j<n:
        if sil[j]:
            k=j
            while k<n and sil[k]: k+=1
            if (k-j)/100>=GAP and j>0 and k<n:
                parts.append((st,s0+j/100+KEEP/2)); st=s0+k/100-KEEP/2; cuts+=1
            j=k
        else: j+=1
    parts.append((st,s1))
    for m,(p,q) in enumerate(parts):
        a0=p-(P0 if m==0 else 0); a1=q+(P1 if m==len(parts)-1 else 0)
        out.append({'id':f'{sid}_{m}','src':'IMG_1732.MOV','src_in':round(a0,3),'src_out':round(a1,3),'start':round(T,3)}); T+=a1-a0; out[-1]['end']=round(T,3)
json.dump(out,open(D+'plan.json','w'),indent=1)
print('pauses coupées',cuts,'plans',len(out),'total',round(T,2))
for o in out: print(o['id'],o['src_in'],o['src_out'],o['start'])
