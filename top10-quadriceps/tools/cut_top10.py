# Rush top 10 -> plan.json : 1 îlot par phrase (bornes whisper affinées à l'énergie).
# RÈGLES FLUIDITÉ (validées 16/12, tous les top 10) :
#  - jamais de coupe dans une phrase pour une pause < 0,6 s (respiration naturelle gardée)
#  - pause >= 0,6 s dans une phrase : raccourcie à 0,3 s, pas supprimée
#  - entre deux phrases : 0,10-0,12 s avant + 0,15 s après la voix (blanc ~0,25 s, fluide) ; blanc de début > 0,2 s resserré
#  - fragment < 0,25 s (clic, souffle) supprimé
#  - ensuite : contrôle visuel 1re/dernière image de chaque plan (regard caméra) + écoute whisper du montage
import json, wave, numpy as np, sys, os
B=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'; R=B+'raw/'; SRC=sys.argv[1] if len(sys.argv)>1 else 'IMG_1756.MOV'
w=wave.open(R+'a.wav'); a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
hop=160; e=np.sqrt(np.convolve(a**2,np.ones(hop)/hop,'same')[::hop]); db=20*np.log10(e+1e-9); th=np.percentile(db,10)+14
# (id, début whisper, fin whisper, pause interne max gardée)
S=[('hook',2.84,7.95,0),
   ('n10a',13.54,17.35,0),('n10b',22.50,25.05,0),('n10c',51.48,54.50,0),
   ('n9a',59.04,61.00,0),('n9b',67.54,71.10,0),('n9c',76.90,79.20,0),
   ('n8a',95.32,96.95,0),('n8b',110.10,114.60,0),
   ('tr1',125.46,129.20,0),('tr2',136.50,138.90,0),
   ('n7a',146.26,148.40,0),('n7b',181.80,186.65,0),
   ('n6a',195.18,196.95,0),('n6b',223.48,228.35,0),
   ('cta1a',236.26,237.45,0),('cta1b',242.52,245.25,0),('cta1c',262.48,266.00,0),
   ('n5a',274.60,276.40,0),('n5b',307.84,312.45,0),
   ('n4a',318.62,321.10,0),('n4b',342.50,344.50,0),('n4c',352.30,354.95,0),
   ('top3a',367.77,372.10,0),('top3b',380.83,381.95,0),('top3c',386.67,389.40,0),
   ('cta2',417.33,423.65,0),
   ('n3a',442.05,444.05,0),('n3b',470.30,475.65,0),
   ('n2a',482.21,484.05,0),('n2b',489.19,491.05,0),('n2c',516.09,519.55,0),('n2d',527.35,528.95,0),
   ('n1a',535.69,536.50,0),('n1b',539.57,541.10,0),('n1c',542.00,550.05,0),('n1d',612.55,619.95,0),
   ('n1e',623.97,626.20,0)]
P0,P1,GAP,KEEP,MINP=0.10,0.15,0.60,0.30,0.25
def speech(t): return db[int(t*100)]>=th
out=[];T=0
FIX={'n1e':(None,627.05),'n10b':(22.58,25.38),'top3c':(386.62,None),'n2d':(527.57,None),'n1b':(539.40,None)}
FORCE={'cta2':417.50,'n2c':516.18}   # début imposé tel quel (mot doux que le seuil rate : « Et »)   # bornes forcées (début, fin) : n°1 tenu jusqu'à la fin, regard caméra
for sid,s0,s1,hold in S:
    w0=s0; s0-=0.3; s1+=0.4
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
    parts.append((st,s1)); parts=[q for q in parts if q[1]-q[0]>=MINP]
    for m,(p,q) in enumerate(parts):
        a0=p-(P0 if m==0 else 0); a1=q+(P1 if m==len(parts)-1 else 0)
        if m==0 and p-w0<0.3: a0=min(a0,w0-0.05)   # ne jamais rogner l'attaque du 1er mot (« Numéro »)
        f=FIX.get(sid,(None,None))
        # BLANCS ENTRE PHRASES (règle user 16/12, tous les top 10) : on coupe tout blanc et toute respiration entre deux phrases.
        # bornes = voix nette (> -30 dB) + consonnes collées (> -48 dB, sans trou) ; 0,08 s avant / 0,12 s après -> ~0,17 s une fois accéléré.
        if m==0:
            j=next((j for j in range(int(a0*100),int(a1*100)) if db[j]>-30),int(a0*100))
            k=j   # attaques douces (« s », « ç », « f ») : on remonte à -60 dB en tolérant des creux de 40 ms (pas les respirations isolées)
            while k>int(a0*100)-40:
                if db[k-1]>-60: k-=1; j=k
                elif any(db[k-1-q]>-60 for q in range(1,5)): k-=1
                else: break
            a0=max(j/100-0.08,f[0] or 0)
            if sid in FORCE: a0=FORCE[sid]
        if m==len(parts)-1 and not f[1]:
            j=next((j for j in range(int(a1*100),int(a0*100),-1) if db[j]>-30),int(a1*100))
            k=j   # fins douces (« -sses », « -ffe ») : on suit la queue du mot à -56 dB en tolérant des creux de 60 ms
            while k<int(a1*100)+40:
                if db[k+1]>-56: k+=1; j=k
                elif any(db[k+1+q]>-56 for q in range(1,7)): k+=1
                else: break
            a1=j/100+0.12
        elif m==len(parts)-1 and f[1]: a1=f[1]
        out.append({'id':f'{sid}_{m}','src':SRC,'src_in':round(a0,3),'src_out':round(a1,3),'start':round(T,3)}); T+=a1-a0; out[-1]['end']=round(T,3)
json.dump(out,open(B+'plan.json','w'),indent=1)
for o in out: print(o['id'],o['src_in'],o['src_out'],o['start'])
print('total',round(T,2))
