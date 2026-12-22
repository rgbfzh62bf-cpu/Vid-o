# Plan de coupe : prises choisies (fenêtres approx.), bornes recalées sur l'énergie, pauses internes > 0.22 s coupées -> plan.json
import json, wave, numpy as np
D='/home/user/Vid-o/glucides/'
w=wave.open(D+'raw/a16.wav'); a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
hop=160; e=np.sqrt(np.convolve(a**2,np.ones(hop)/hop,'same')[::hop]); db=20*np.log10(e+1e-9); th=np.percentile(db,10)+14
S=[('hook',22.2,26.4),('feculent',30.0,34.6),('chercheurs',48.6,55.2),('classement',67.5,72.6),('reseaux',93.6,99.0),
   ('etudes',138.55,143.3),('jusqua',168.3,173.5),('debut',179.4,182.0),('gramme',201.2,206.2),('reserve',217.4,221.4),
   ('balance',233.3,237.6),('probleme',244.1,248.9),('cta1',253.9,258.75),('cta2',265.7,270.5)]
P0,P1,GAP,KEEP=0.04,0.07,0.6,0.3   # FORMAT FIGÉ (user 15/12) : dans une phrase, seuls les LONGS blancs (>=0.6 s) sont coupés (ramenés à 0.3 s)
# À ADAPTER : prises dont on garde la fin de phrase posée (s de silence naturel gardé après le dernier mot), ex. après un chiffre clé (user 15/12)
TAIL={'classement':0.2}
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
        a0=p-(P0 if m==0 else 0); a1=q+(P1+TAIL.get(sid,0) if m==len(parts)-1 else 0)
        out.append({'id':f'{sid}_{m}','src':'IMG_1907.MOV','src_in':round(a0,3),'src_out':round(a1,3),'start':round(T,3)}); T+=a1-a0; out[-1]['end']=round(T,3)
json.dump(out,open(D+'plan.json','w'),indent=1)
print('pauses coupées',cuts,'plans',len(out),'total',round(T,2))
for o in out: print(o['id'],o['src_in'],o['src_out'],o['start'])
