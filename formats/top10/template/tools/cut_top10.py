# Rush top 10 -> plan.json : 1 îlot par phrase (bornes whisper affinées à l'énergie), blancs internes coupés.
import json, wave, numpy as np, sys, os
B=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'; R=B+'raw/'; SRC=sys.argv[1] if len(sys.argv)>1 else 'IMG_1728.MOV'
w=wave.open(R+'a.wav'); a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
hop=160; e=np.sqrt(np.convolve(a**2,np.ones(hop)/hop,'same')[::hop]); db=20*np.log10(e+1e-9); th=np.percentile(db,10)+14
# (id, début whisper, fin whisper, pause interne max gardée)
S=[('hook',10.16,13.48,0),('n10',16.96,19.18,0),('n9',22.14,23.92,0),('n8',27.10,29.22,0),('n7',31.88,34.18,0),
   ('n6',38.26,40.44,0),('n5',43.74,45.90,0),('n4',48.68,50.88,0),('n3',53.90,55.66,0),('n2',58.82,61.34,0),
   ('n1',64.56,69.98,0.55),('cta',75.36,78.10,0)]
P0,P1,GAP,KEEP=0.05,0.08,0.22,0.06
def speech(t): return db[int(t*100)]>=th
out=[];T=0
for sid,s0,s1,hold in S:
    s0-=0.3; s1+=0.4
    while s0<s1 and not speech(s0): s0+=0.01
    while s1>s0 and not speech(s1): s1-=0.01
    i0,i1=int(s0*100),int(s1*100); sil=db[i0:i1]<th
    parts=[];st=s0;j=0;n=len(sil);g=max(GAP,hold)
    while j<n:
        if sil[j]:
            k=j
            while k<n and sil[k]: k+=1
            if (k-j)/100>=g and j>0 and k<n:
                keep=hold if hold else KEEP
                parts.append((st,s0+j/100+keep/2)); st=s0+k/100-keep/2
            j=k
        else: j+=1
    parts.append((st,s1))
    for m,(p,q) in enumerate(parts):
        a0=p-(P0 if m==0 else 0); a1=q+(P1 if m==len(parts)-1 else 0)
        out.append({'id':f'{sid}_{m}','src':SRC,'src_in':round(a0,3),'src_out':round(a1,3),'start':round(T,3)}); T+=a1-a0; out[-1]['end']=round(T,3)
json.dump(out,open(B+'plan.json','w'),indent=1)
for o in out: print(o['id'],o['src_in'],o['src_out'],o['start'])
print('total',round(T,2))
