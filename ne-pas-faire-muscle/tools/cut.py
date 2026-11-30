# Coupe le rush en plans serrés (bornes calées sur l'énergie audio) -> plan.json
import wave, numpy as np, json, sys
R='/home/user/Vid-o/ne-pas-faire-muscle/raw/'
w=wave.open(R+'a16.wav'); a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
hop=160; e=np.sqrt(np.convolve(a**2,np.ones(hop)/hop,'same')[::hop]); db=20*np.log10(e+1e-9)
floor=np.percentile(db,10); th=floor+14
def onset(t):  # 1re trame parlée dans [t-0.6, t+0.8]
    i0,i1=int((t-0.2)*100),int((t+1.0)*100)
    for i in range(i0,i1):
        if db[i:i+4].min()>th: return i/100
    return t
def offset(t):  # dernière trame parlée dans [t-0.5, t+0.6]
    i0,i1=int((t-0.3)*100),int((t+0.3)*100)
    for i in range(i1,i0,-1):
        if db[i-4:i].min()>th: return i/100
    return t
# (id, début whisper, fin whisper, mots-clés -> (mot, t whisper))
S=[('a1',8.6,10.3,[('k',9.6)]),('a2',12.3,13.96,[('k',12.92)]),
   ('b1',15.5,16.96,[('k',16.24)]),('b2',18.14,20.04,[('k',18.98)]),
   ('c1',22.8,24.62,[('k',23.76)]),('c2',25.2,26.98,[('k',26.1)]),
   ('d1',28.62,30.64,[('k',29.6)]),('d2',31.56,32.98,[('k',32.36)]),
   ('e1',37.96,41.72,[('k',39.18)]),('e2',43.6,45.9,[('k',45.16)]),
   ('f1',56.9,60.4,[('k',57.72)]),('f2',63.68,65.6,[('k',64.7)]),
   ('cta',83.14,89.02,[])]
pad0,pad1=0.10,0.22
out=[];T=0
for sid,s0,s1,ks in S:
    a0=max(onset(s0)-pad0,0); a1=offset(s1)+pad1
    if out and a0<out[-1]['src_out']: a0=out[-1]['src_out']
    seg={'id':sid,'src_in':round(a0,3),'src_out':round(a1,3),'start':round(T,3)}
    seg['keys']=[round(T+(t-a0),3) for _,t in ks]
    T+=a1-a0; seg['end']=round(T,3); out.append(seg)
json.dump(out,open(R+'../plan.json','w'),indent=1)
for s in out: print(s)
print('total',round(T,2))
