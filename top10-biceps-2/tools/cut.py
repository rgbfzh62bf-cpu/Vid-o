# takes (fenêtres temps sur le rush, mots retenus) -> bornes énergie, pauses internes >=0.22 s coupées, durées en images entières -> plan.json
import json, wave, numpy as np
B='/home/user/Vid-o/top10-biceps-2/'; R=B+'raw/'; SRC='IMG_1896.MOV'
w=wave.open(R+'b16.wav'); a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
e=np.sqrt(np.convolve(a**2,np.ones(160)/160,'same')[::160]); db=20*np.log10(e+1e-9); th=-58  # voix réelle (bruit de pièce ≈ -75/-85 dB, ne compte pas comme parole)
W=json.load(open(R+'words.json'))
G=np.concatenate([np.load(R+'gaze_plan.npy'),np.load(R+'gaze_alt.npy')]); G=G[np.argsort(G[:,0])]
def OFF(t):
    r=G[np.argmin(np.abs(G[:,0]-t))]; return r[4]<0.45 and (r[1]>0.18 or r[3]>0.5 or abs(r[5]-0.512)>0.05 or abs(r[6]-0.426)>0.1)
SIL=lambda t: db[int(t*100)]<th
TK=[('intro',[(7.6,8.3),(11.45,15)]),('n10',[(20,23),(38.1,43.5)]),('n9',[(49,51.5),(66.8,73.5)]),('n8',[(79,81.5),(101.8,107)]),
 ('tr1',[(131.9,140.4,'raw'),(147,150)]),('n7',[(157,160),(168,172)]),('n6',[(177.8,181),(191.8,197)]),('cta1',[(205.8,209.25,'raw'),(216.9,219.7)]),
 ('n5',[(230.8,234),(240.4,244.5)]),('n4',[(258,260),(264.8,268),(287.5,292.5)]),('top3',[(299.3,304)]),
 ('n3',[(313.9,316),(347.4,351.5),(363.8,367)]),('n2',[(373.3,377),(391.1,396.5)]),('n1a',[(408.9,413.5),(421.7,426.5),(457.4,461.6)]),
 ('n1f',[(470.9,473.5)]),('end1',[(483,486.5),(492.8,496),(501.9,505)])]
P0,P1,GAP,KEEP=0.04,0.07,0.25,0.10
out=[];T=0;txt=[]
for sid,wins in TK:
  m=0
  for wd in wins:
    lo,hi=wd[:2]; ws=[x for x in W if lo<=x[0]<=hi]; txt.append(sid+': '+' '.join(x[2] for x in ws))
    if len(wd)>2: s0,s1=lo,hi
    else:
      i0w=W.index(ws[0]); i1w=W.index(ws[-1])
      pe=W[i0w-1][1]+0.03 if i0w>0 else 0; nx=W[i1w+1][0]-0.03 if i1w+1<len(W) else 1e9
      s0=max(ws[0][0]-0.25,pe); s1=min(ws[-1][1]+0.3,nx)  # jamais de débordement sur le mot voisin (prise ratée)
    i0,i1=int(s0*100),int(s1*100); nz=np.nonzero(db[i0:i1]>th)[0]; s0,s1=s0+nz[0]/100,s0+(nz[-1]+1)/100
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
    parts=[list(x) for x in parts]; keep=[]
    for x in parts:
      while x[1]-x[0]>0.1 and OFF(x[0]) and SIL(x[0]): x[0]+=1/30
      while x[1]-x[0]>0.1 and OFF(x[1]-1/30) and SIL(x[1]-1/30): x[1]-=1/30
      t=np.arange(x[0],x[1],1/30)
      if (x[1]-x[0])<0.25 and np.mean([OFF(v) for v in t])>0.5: print('part retirée (regard)',sid,round(x[0],2)); continue
      keep.append(tuple(x))
    parts=keep
    j=0  # aucun plan < 0,4 s : on recolle à travers la pause
    while len(parts)>1 and j<len(parts):
      if parts[j][1]-parts[j][0]<0.4:
        if j+1<len(parts): parts[j:j+2]=[(parts[j][0],parts[j+1][1])]
        else: parts[j-1:j+1]=[(parts[j-1][0],parts[j][1])]; j=max(0,j-1)
      else: j+=1
    for q,(p,r) in enumerate(parts):
      a0=round(p-(P0 if q==0 else 0),3); a1=r+(P1 if q==len(parts)-1 else 0); n=round((a1-a0)*30)
      out.append({'id':f'{sid}_{m}','take':sid,'src':SRC,'src_in':a0,'src_out':round(a0+n/30,4),'frames':n,'start':round(T,4)}); T+=n/30; out[-1]['end']=round(T,4); m+=1
json.dump(out,open(B+'plan.json','w'),indent=1); open(R+'takes_txt.txt','w').write('\n'.join(txt))
print('plans',len(out),'total',round(T,2))
