# Prises choisies -> plan.json : coupes serrées (pauses > .25 s ramenées à ~.12 s), bornes étendues aux attaques douces
import json,wave,numpy as np
R='/home/user/Vid-o/complements/'
w=wave.open(R+'raw/rush.wav');a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
h=480;n=len(a)//h;d=20*np.log10(np.sqrt((a[:n*h].reshape(n,h)**2).mean(1))+1e-9)
T=[('intro',26.5,33.9),('n5',43.2,47.3),('b5a',56.3,61.7),('b5b',114.7,121.1),('n4',136.4,138.8),('b4a',143.9,148.5),('b4b',154.6,157.9),('b4c',164.4,168.8),('b4d',176.6,178.9),('tr',206.0,211.1),('n3',217.2,219.3),('n3b',226.8,230.8),('b3a',236.0,239.5),('b3b',252.7,256.8),('b3c',273.3,277.0),('b3d',301.9,307.9),('n2',320.1,322.4),('b2a',332.2,337.0),('b2b',358.5,363.9),('b2c',384.6,391.6),('n1',404.8,407.7),('b1a',425.1,427.4),('b1b',491.2,499.6),('b1c',521.3,526.0),('b1d',534.1,537.7)]
P=[]
for k,s,e in T:
    i0,i1=int(s*100),int(e*100);v=np.where(d[i0:i1]>-48)[0]+i0;G=[]
    for i in v:
        if G and i-G[-1][1]<25:G[-1][1]=i
        else:G.append([i,i])
    G=[g for g in G if g[1]-g[0]>=6]
    for j,(p,q) in enumerate(G):
        lo=G[j-1][1]+3 if j else i0; hi=G[j+1][0]-3 if j+1<len(G) else i1
        while p>lo and d[p-1]>-64:p-=1
        while q<hi and d[q+1]>-64:q+=1
        P.append(dict(id=f'{k}_{j}',base=k,src_in=round(max(p/100-.05,lo/100),2),src_out=round(min((q+1)/100+.06,hi/100+.02),2)))
json.dump(P,open(R+'plan.json','w'),indent=0);print(len(P),round(sum(p['src_out']-p['src_in'] for p in P),1))
