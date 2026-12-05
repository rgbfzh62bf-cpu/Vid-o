# îlots gardés (prises choisies) -> plan.json ; pauses internes > 0.22 s coupées (énergie)
import json, wave, numpy as np
B='/home/user/Vid-o/top10-gras/'; R=B+'raw/'
w=wave.open(R+'a.wav'); a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
hop=160; e=np.sqrt(np.convolve(a**2,np.ones(hop)/hop,'same')[::hop]); db=20*np.log10(e+1e-9); th=np.percentile(db,10)+8
S=[('p01',9.94,13.13),('p02',15.36,17.32),('p03',22.73,27.29),('p04',31.65,32.70),('p05',35.66,37.53),('p06',46.00,49.03),
('p07',51.68,53.68),('p08',57.53,59.77),('p09',65.86,70.29),('p10',82.87,88.20),('p11',97.75,99.61),('p12a',107.53,110.08),
('p12b',112.92,114.45),('p12c',119.88,122.41),('p13',124.15,126.00),('p14a',130.58,133.54),('p14b',145.52,149.86),
('p15a',163.96,166.07),('p15b',169.74,174.54),('p16',191.55,196.99),('p17',199.90,203.68),('p18a',213.80,216.10),
('p18b',222.61,227.48),('p19',235.52,238.22),('p20a',241.52,244.41),('p20b',254.96,259.45),('p21',274.43,279.50),
('p22',285.02,290.88),('p23',297.18,305.46),('p24',309.12,311.78),('p25',315.39,318.87),('p26',321.50,323.46),
('p27',327.06,329.92),('p28',334.81,336.64),('p29',352.09,356.24),('p30',378.80,383.71),('p32',399.55,404.14),
('p33',406.91,411.05),('p34a',418.48,421.94),('p34b',424.93,427.01)]
P0,P1,GAP,KEEP=0.06,0.10,0.12,0.05
TAIL,HEAD=0.09,0.04  # fin de mot gardée après le début du silence / avant reprise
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
