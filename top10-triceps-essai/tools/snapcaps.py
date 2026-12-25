# recale les sous-titres sur l'attaque réelle de la voix, sans jamais sortir du bloc (raccord) du sous-titre
#  - 1er sous-titre d'un bloc : 1re trame > -45 dB du bloc, -0,02 s
#  - autres : attaque silence->voix confirmée par whisper (même mot à ±0,25 s), dans le même bloc
import re,json,wave,numpy as np,html,unicodedata
p='compositions/overlay.html'; s=open(p).read()
R=json.load(open('raw/recut.json'))['r']
w=wave.open('raw/fin16.wav');a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
e=np.sqrt(np.convolve(a**2,np.ones(160)/160,'same')[::160]);db=20*np.log10(e+1e-9)
on=[k/100 for k in range(10,len(db)) if db[k]>=-45 and db[k-6:k].max()<-45]
W=json.load(open('raw/finwords.json')); n=lambda x: unicodedata.normalize('NFD',x.lower()).encode('ascii','ignore').decode().strip(".,;:!?'\" -")
blk=lambda t: next(r for r in R if r['start']-1e-3<=t<r['end']-1e-3)
rx=r'(<div id="c(\d+)" class="clip cap" data-start=")([\d.]+)(" data-duration=")([\d.]+)("[^>]*><span>)(.*?)(</span>)'
M=list(re.finditer(rx,s)); T0=[float(m.group(3)) for m in M]; T=T0[:]; END=T0[-1]+float(M[-1].group(5)); log=[]
for i,m in enumerate(M):
    t=T0[i]; b=blk(t); first=i==0 or blk(T0[i-1]) is not b
    if first:
        k=int(round(b['start']*100))
        while db[k]<-45 and k<int(b['start']*100)+40: k+=1
        o=max(b['start'],k/100-0.02)
    else:
        f=n(re.split(r"[ ']",html.unescape(m.group(7)))[0])
        ww=[x for x in W if x[2]==b['base'] and n(re.split(r"[ ']",x[1])[0])==f and abs(x[0]-t)<0.4]
        if not ww: continue
        x=min(ww,key=lambda x:abs(x[0]-t))[0]
        c=[q for q in on if abs(q-x)<=0.12 and abs(q-t)<=0.3 and b['start']<=q<b['end']-0.15]
        if not c: continue
        o=min(c,key=lambda q:abs(q-x))-0.02
    o=max(o,T[i-1]+0.25 if i else 0)
    if abs(o-t)>0.04: T[i]=round(o,3); log.append((round(t,2),round(o,2),html.unescape(m.group(7))))
E=[T[i+1] if i+1<len(M) else END for i in range(len(M))]
out=s
for i,m in reversed(list(enumerate(M))):
    out=out[:m.start()]+m.group(1)+f'{T[i]:.3f}'+m.group(4)+f'{E[i]-T[i]:.3f}'+m.group(6)+m.group(7)+m.group(8)+out[m.end():]
open(p,'w').write(out); [print(x) for x in log]; print('recalés',len(log),'/',len(M),'| durée min',round(min(e2-t2 for e2,t2 in zip(E,T)),2))
