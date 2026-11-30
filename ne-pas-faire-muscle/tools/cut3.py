# V3 : comme cut2 + coupe aussi les pauses internes > 0.22 s (énergie) -> plan.json
import json, wave, numpy as np
R='/home/user/Vid-o/ne-pas-faire-muscle/raw/'
w=wave.open(R+'b16.wav'); a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
hop=160; e=np.sqrt(np.convolve(a**2,np.ones(hop)/hop,'same')[::hop]); db=20*np.log10(e+1e-9); th=np.percentile(db,10)+14
S=[('a1',17.79,19.76),('a2',25.33,26.78),('b1',28.94,30.61),('b2',33.03,34.80),
   ('c1',36.95,38.54),('c2',40.32,41.94),('d1',44.33,46.00),('d2',47.29,48.90),
   ('e1',54.45,57.74),('e2',65.18,67.08),('f1',73.23,76.84),('f2',78.84,80.32),('cta',86.20,91.23)]
P0,P1,GAP,KEEP=0.04,0.07,0.22,0.06
out=[];T=0;cuts=0
for sid,s0,s1 in S:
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
        out.append({'id':f'{sid}_{m}','src':'IMG_1488.MOV','src_in':round(a0,3),'src_out':round(a1,3),'start':round(T,3)}); T+=a1-a0; out[-1]['end']=round(T,3)
json.dump(out,open('/home/user/Vid-o/ne-pas-faire-muscle/plan.json','w'),indent=1)
print('pauses internes coupées',cuts,'plans',len(out),'total',round(T,2))
