# Rush top 10 -> plan.json : 1 îlot par phrase (bornes whisper affinées à l'énergie).
# RÈGLES FLUIDITÉ (validées 16/12, tous les top 10) :
#  - jamais de coupe dans une phrase pour une pause < 0,6 s (respiration naturelle gardée)
#  - pause >= 0,6 s dans une phrase : raccourcie à 0,3 s, pas supprimée
#  - entre deux phrases : 0,10-0,12 s avant + 0,15 s après la voix (blanc ~0,25 s, fluide) ; blanc de début > 0,2 s resserré
#  - fragment < 0,25 s (clic, souffle) supprimé
#  - ensuite : contrôle visuel 1re/dernière image de chaque plan (regard caméra) + écoute whisper du montage
import json, wave, numpy as np, sys, os
B=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'; R=B+'raw/'; SRC=sys.argv[1] if len(sys.argv)>1 else 'IMG_1629.MOV'
w=wave.open(R+'a.wav'); a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
hop=160; e=np.sqrt(np.convolve(a**2,np.ones(hop)/hop,'same')[::hop]); db=20*np.log10(e+1e-9); th=np.percentile(db,10)+14
# (id, début whisper, fin whisper, pause interne max gardée)
S=[('intro',11.24,16.54,0),
   ('n10',20.00,22.38,0),
   ('n10x',59.04,64.72,0),
   ('n9',73.15,75.33,0),
   ('n9x',83.23,85.17,0),
   ('n9y',91.36,96.14,0),
   ('n8',102.28,104.68,0),
   ('n8x',110.54,113.76,0),
   ('n8y',129.74,132.76,0),
   ('tr1',142.27,146.39,0),
   ('tr2',152.33,155.45,0),
   ('tr3',160.20,163.46,0),
   ('n7',168.83,172.01,0),
   ('n7x',178.02,181.94,0),
   ('n6',187.75,191.07,0),
   ('n6x',196.15,197.61,0),
   ('n6y',208.28,209.08,0),
   ('n6z',217.94,222.18,0),
   ('cta1',227.14,231.68,0),
   ('cta2',237.88,241.70,0),
   ('n5',253.61,256.45,0),
   ('n5x',260.70,263.58,0),
   ('n5y',268.03,271.45,0),
   ('n4',276.46,279.66,0),
   ('n4x',285.68,287.28,0),
   ('n4y',294.86,297.26,0),
   ('n4z',302.08,306.84,0),
   ('end3',503.74,507.10,0),
   ('end4',512.92,515.10,0),
   ('end5',517.92,518.96,0),
   ('top3',322.10,326.26,0),
   ('n3',331.46,333.60,0),
   ('n3x',361.69,365.01,0),
   ('n3t',371.57,372.81,0),
   ('n3u',376.35,378.69,0),
   ('n3v',381.28,383.10,0),
   ('n2',393.10,397.58,0),
   ('n2x',405.44,407.44,0),
   ('n2y',412.53,413.85,0),
   ('n2z',420.03,423.09,0),
   ('n1a',428.56,430.92,0),
   ('n1b',444.85,448.37,0),
   ('n1c',454.75,458.81,0),
   ('n1d',464.67,467.27,0),
   ('n1e',472.46,473.64,0),
   ('n1f',477.98,480.56,0)]
P0,P1,GAP,KEEP,MINP=0.10,0.15,0.60,0.30,0.25
def speech(t): return db[int(t*100)]>=th
out=[];T=0
FIX={}
FORCE={}   # début imposé tel quel (mot doux que le seuil rate : « Et »)   # bornes forcées (début, fin) : n°1 tenu jusqu'à la fin, regard caméra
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
# plans sans voix nette (souffle, tête baissée avant de parler) supprimés
out=[o for o in out if db[int(o['src_in']*100):int(o['src_out']*100)].max()>-30]
T=0
for o in out: d=o['src_out']-o['src_in']; o['start']=round(T,3); T+=d; o['end']=round(T,3)
json.dump(out,open(B+'plan.json','w'),indent=1)
for o in out: print(o['id'],o['src_in'],o['src_out'],o['start'])
print('total',round(T,2))
