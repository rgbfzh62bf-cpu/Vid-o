# plan_v3 -> plan.json : silences internes (énergie < -55 dB) >= 0.2 s réduits à 0.12 s ; bords de prise : images hors caméra rognées si dans le silence ; durées en images entières
import json, wave, numpy as np
B='/home/user/Vid-o/top10-triceps/'
P=json.load(open(B+'raw/plan_v3.json'))
w=wave.open(B+'raw/b16.wav'); a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
e=np.sqrt(np.convolve(a**2,np.ones(160)/160,'same')[::160]); db=20*np.log10(e+1e-9); TH=-55
g=np.load(B+'raw/gaze_src.npy')
sc=np.maximum.reduce([np.abs(g[:,5]-0.503)/0.045, np.abs(g[:,6]-0.434)/0.09, g[:,1]/0.25, g[:,3]/0.5, np.abs(g[:,7]+1.9)/9, np.abs(g[:,8]-5.5)/9, g[:,4]/0.45])
off=lambda t: sc[np.argmin(np.abs(g[:,0]-t))]>1.4
sil=lambda t: db[int(t*100)]<TH
out=[];T=0;nc=0;tr=0
takes={}
for p in P: takes.setdefault(p['take'],[]).append(p)
for k,L in takes.items():
    parts=[]
    for p in L:
        x0,x1=p['src_in'],p['src_out']; i0,i1=int(x0*100),int(x1*100); s=db[i0:i1]<TH
        st=x0; j=0; n=len(s)
        while j<n:
            if s[j]:
                q=j
                while q<n and s[q]: q+=1
                if (q-j)/100>=0.2 and j>0 and q<n: parts.append([st,x0+j/100+0.06]); st=x0+q/100-0.06; nc+=1
                j=q
            else: j+=1
        parts.append([st,x1])
    # bords de prise : rogner images hors caméra tant qu'on est dans le silence
    while parts[0][1]-parts[0][0]>0.1 and off(parts[0][0]) and sil(parts[0][0]): parts[0][0]+=1/30; tr+=1
    while parts[-1][1]-parts[-1][0]>0.1 and off(parts[-1][1]-1/30) and sil(parts[-1][1]-1/30): parts[-1][1]-=1/30; tr+=1
    for m,(x,y) in enumerate(parts):
        x=round(x,3); n=round((y-x)*30)
        if n<=0: continue
        out.append({'id':f'{k}_{m}','take':k,'src':'IMG_1629.MOV','src_in':x,'src_out':round(x+n/30,4),'frames':n,'start':round(T,4)}); T+=n/30; out[-1]['end']=round(T,4)
json.dump(out,open(B+'plan.json','w'),indent=1)
print('silences réduits',nc,'| images rognées',tr,'| plans',len(out),'| total',round(T,2))
