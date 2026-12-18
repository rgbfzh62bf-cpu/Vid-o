# Rush -> plan.json : 1 plan par phrase (bonne prise), pauses internes coupées, amorce 0.04 s / queue 0.15 s (comme la réf), fin +0.5 s
import json, wave, numpy as np
B='/home/user/Vid-o/kill-make/'; R=B+'raw/'; SRC='IMG_1813.MOV'
w=wave.open(R+'b2.wav'); a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
hop=160; e=np.sqrt(np.convolve(a**2,np.ones(hop)/hop,'same')[::hop]); db=20*np.log10(e+1e-9)
lo=np.percentile(db,10)+8
# (id, [îles de parole], temps source du mot-clé où la ligne apparaît)
S=[('g1',[(3.84,5.29)],4.22),('d1',[(8.34,9.90)],8.80),('g2',[(15.10,17.16)],15.43),('d2',[(20.51,23.06)],21.42),
   ('g3',[(29.63,32.19)],29.96),('d3',[(40.26,43.65)],40.61),('g4',[(50.39,52.37)],51.16),('d4',[(54.88,56.22)],55.48),
   ('g5',[(65.37,66.91)],66.00),('d5',[(70.88,73.18)],71.48),('g6',[(77.20,79.27)],78.13),('d6',[(96.64,99.49)],97.33),
   ('g7',[(105.71,108.03)],106.38),('d7',[(111.30,113.21)],111.97),('e0',[(116.13,117.27)],None),('e1',[(118.69,119.50)],None)]
LEAD,TAIL,HOLD,KEEP=0.04,0.15,0.50,0.06
def ext(s0,s1):
    i=int(s0*100); j=i
    while j>i-35 and db[j-1]>lo: j-=1
    k=int(s1*100); m=k
    while m<k+35 and db[m]>lo: m+=1
    return j/100,m/100
plan=[];T=0
for n,(sid,isl,kw) in enumerate(S):
    parts=[ext(*p) for p in isl]; last=n==len(S)-1
    for q,(st,en) in enumerate(parts):
        a0=st-(LEAD if q==0 else KEEP/2); a1=en+((HOLD if last else TAIL) if q==len(parts)-1 else KEEP/2)
        N=round((a1-a0)*30); a1=a0+N/30
        show=None
        if q==0 and kw is None: show=None
        seg={'id':f'{sid}_{q}','sent':sid,'src':SRC,'src_in':round(a0,3),'src_out':round(a1,3),'start':round(T,3)}
        if kw is not None and a0<=kw<a1: seg['show']=round(T+kw-a0,3)
        T+=N/30; seg['end']=round(T,3); plan.append(seg)
# regard hors caméra au début de g7 : image démarre à 105.74, son 0.08 s plus tôt (J-cut sur le plan précédent)
for k,p in enumerate(plan):
    if p['sent']=='g7':
        d=round(105.74-p['src_in'],3); p['src_in']=105.74; p['a_lead']=0.08
        N=round((p['src_out']-p['src_in'])*30); p['src_out']=round(p['src_in']+N/30,3)
        if p.get('show') is not None: p['show']=round(p['show']-d,3)
        sh=p['end']-p['start']-N/30
        p['end']=round(p['start']+N/30,3)
        for q in plan[k+1:]:
            q['start']=round(q['start']-sh,3); q['end']=round(q['end']-sh,3)
            if q.get('show') is not None: q['show']=round(q['show']-sh,3)
json.dump(plan,open(B+'plan.json','w'),indent=1)
for p in plan: print(p['id'],p['src_in'],p['src_out'],p['start'],p.get('show'))
print('total',round(T,3))
