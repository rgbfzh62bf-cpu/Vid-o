# îlots gardés (prises choisies) -> plan.json ; pauses internes > 0.22 s coupées (énergie)
import json, wave, numpy as np
B='/home/user/Vid-o/top10-gras/'; R=B+'raw/'
w=wave.open(R+'a.wav'); a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
hop=160; e=np.sqrt(np.convolve(a**2,np.ones(hop)/hop,'same')[::hop]); db=20*np.log10(e+1e-9); th=np.percentile(db,10)+8
S=[('p01',6.93,10.06),('p02',13.40,15.25),('p03',18.20,22.63),('p04',27.55,28.53),('p05',33.59,35.35),('p06',41.85,44.55),('p07',47.65,49.23),
('p08',52.29,54.21),('p09',70.58,75.26),('p10a',85.26,90.31),('p10b',92.80,94.54),('p11',97.13,99.09),('p12a',103.62,111.88),('p12b',119.42,121.10),
('p13',123.95,125.95),('p14a',130.53,132.53),('p14b',136.60,145.68),('p15a',149.03,151.0),('p15b',176.42,179.42),('p15c',240.80,246.94),
('p16',254.42,256.72),('p17a',268.80,271.76),('p17b',289.48,293.59),('p18',299.34,301.37),('p19a',311.42,313.86),('p19b',338.16,342.04),
('p20a',346.66,355.63),('p20b',402.59,404.9),('p20c',410.4,412.93),('p21a',448.21,451.59),('p21b',472.50,477.26),('p22',480.58,482.47),('p23',486.34,493.84),
('p24',497.89,499.93),('p25a',507.47,510.19),('p25b',513.73,515.67),('p27',522.90,529.39),('p28a',538.66,547.22),('p28b',550.69,556.76),('p28c',559.76,566.35),
('p29',568.63,571.79),('p30a',575.51,580.83),('p30b',586.15,589.63)]
P0,P1,GAP,KEEP=0.06,0.10,0.12,0.05
TAIL,HEAD=0.09,0.04  # fin de mot gardée après le début du silence / avant reprise
TR=json.load(open(R+'tr.json')); WD=[(w[0],w[1]) for x in TR for w in x['w']]
def inword(t0,t1):
    return any(a+0.02<t1 and t0<b-0.02 for a,b in WD)
out=[];T=0
def snd(t): i=int(t*100); return db[i]>=th
for sid,s0,s1 in S:
    e=s1                      # prolonge la fin jusqu'à la vraie fin du son (max +0,5 s)
    while e<s1+0.5 and any(snd(e+x) for x in (0,0.01,0.02,0.03,0.04,0.05)): e+=0.01
    s1=e
    b=s0
    while b>s0-0.12 and any(snd(b-x) for x in (0.01,0.02,0.03,0.04,0.05)): b-=0.01
    s0=b
    i0,i1=int(s0*100),int(s1*100); sil=db[i0:i1]<th
    parts=[];st=s0;j=0;n=len(sil)
    while j<n:
        if sil[j]:
            k=j
            while k<n and sil[k]: k+=1
            if (k-j)/100>=GAP and j>0 and k<n : parts.append((st,s0+j/100+TAIL)); st=s0+k/100-HEAD
            j=k
        else: j+=1
    parts.append((st,s1))
    M=[]
    for x in parts:            # un bout trop court (fin de mot) reste collé au précédent : pas de coupe avant lui
        if M and x[1]-x[0]<0.15: M[-1]=(M[-1][0],x[1])
        else: M.append(x)
    parts=M
    for m,(p,q) in enumerate(parts):
        a0=p-(P0 if m==0 else 0); a1=q+(P1 if m==len(parts)-1 else 0)
        out.append({'id':f'{sid}_{m}','src_in':round(a0,3),'src_out':round(a1,3),'start':round(T,3)}); T+=a1-a0; out[-1]['end']=round(T,3)
json.dump(out,open(B+'plan.json','w'),indent=1)
print('plans',len(out),'total',round(T,2))
