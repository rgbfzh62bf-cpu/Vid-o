# Prises choisies (indices de mots whisper raw/transcript.json) -> îlots de parole (énergie) -> plan.json
import json, wave, numpy as np
B='/home/user/Vid-o/proteines/'; R=B+'raw/'
W=json.load(open(R+'transcript.json')); W=W if isinstance(W,list) else W['words']
w=wave.open(R+'a16.wav'); a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
hop=160; e=np.sqrt(np.convolve(a**2,np.ones(hop)/hop,'same')[::hop]); db=20*np.log10(e+1e-9); th=np.percentile(db,10)+11
TAKES=[('accroche',30,44),('chiffre',101,126),('ex70',136,144),('sans',157,188),('toi',198,204),
       ('concret',235,261),('simple',262,273),('whey',274,293),('cta',294,304)]
P0,P1,GAP,KEEP=0.10,0.14,0.25,0.10
out=[];T=0
for sid,i,j in TAKES:
    lo=max(W[i-1]['end']-0.1 if i>0 else 0, W[i]['start']-0.6); hi=min(W[j+1]['start'] if j+1<len(W) else len(db)/100, W[j]['end']+0.4)
    i0,i1=int(lo*100),int(hi*100); sp=db[i0:i1]>=th; n=len(sp)
    # îlots de parole (on ignore les bruits < 0.06 s)
    isl=[];k=0
    while k<n:
        if sp[k]:
            m=k
            while m<n and sp[m]: m+=1
            if m-k>=6: isl.append([lo+k/100,lo+m/100])
            k=m
        else: k+=1
    parts=[isl[0]]
    for p in isl[1:]:
        if p[0]-parts[-1][1]<GAP: parts[-1][1]=p[1]
        else: parts.append(p)
    for m,(p,q) in enumerate(parts):
        a0=max(lo,p-(P0 if m==0 else KEEP/2)); a1=min(hi,q+(P1 if m==len(parts)-1 else KEEP/2))
        out.append({'id':f'{sid}_{m}','src':'IMG_1703.MOV','src_in':round(a0,3),'src_out':round(a1,3),'start':round(T,3)}); T+=a1-a0; out[-1]['end']=round(T,3)
    print(sid,round(lo,2),round(hi,2),len(parts),'parts')
json.dump(out,open(B+'plan.json','w'),indent=1)
print('plans',len(out),'total',round(T,2))
