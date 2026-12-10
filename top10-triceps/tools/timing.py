# plan.json + words.json -> E, C, Q, END dans overlay.html ; durée dans index.html
import json, re
B='/home/user/Vid-o/top10-triceps/'
P=json.load(open(B+'plan.json')); W=json.load(open(B+'raw/words.json'))
TK=json.load(open(B+'takes.json')); WEND={round(a,2):b for a,b,_ in W}
def in_take(t): return any(ws-0.3<=t<=WEND[we]+0.05 for _,ws,we in TK)
def out(t):
    if not in_take(t): return None
    for p in P:
        if p['src_in']-0.02<=t<p['src_out']: return round(p['start']+max(0,t-p['src_in']),2)
    for p in P:  # mot dont le début tombe dans une pause coupée : coller au plan voisin
        if 0<=p['src_in']-t<2.0: return p['start']
    return None
def take_start(k): return min(p['start'] for p in P if p['take']==k)
def word_at(k,i):  # i-ème mot gardé de la prise k
    ws=[(s,w) for s,e,w in W if any(p['take']==k and p['src_in']-0.02<=s<p['src_out'] for p in P)]
    return out(ws[i][0])
# pop = nom de l'exo (3e mot de la prise "Numéro X, le/la ..."), rangement = juste avant la prise suivante
NEXT={10:'n9',9:'n8',8:'tr1',7:'n6',6:'cta1',5:'n4',4:'top3',3:'n2',2:'n1a',1:'end1'}
E=[]
for r in range(10,0,-1):
    pop=word_at(f'n{r}',2) if r!=1 else word_at('n1f',2)
    E.append([r,pop,round(take_start(NEXT[r])-0.35,2)])
# sous-titres : mots gardés, groupes ≤3 mots, coupe sur ponctuation
FIX={"l'altère,":"l'haltère,","altère,":"haltère,","'altère,":"'haltère,","pris":"prise","serré,":"serrée,","diamants,":"diamant,","bancs,":"banc,","dépend":"dépanne","là.":"-la."}
T=[]
for st,e,w in W:
    t=out(st)
    if t is None: continue
    w=FIX.get(w.strip(),w.strip())
    if T and w[0] in "'-": T[-1][0]+=w
    else: T.append([w,t])
C=[];g=[];gs=None
for w,t in T:
    if not g: gs=t
    g.append(w)
    if len(g)>=3 or w[-1] in ',.?!:':
        C.append([' '.join(g).replace(' -la','-la'),gs]); g=[]
if g: C.append([' '.join(g),gs])
last=P[-1]['end']; END=round(last+0.05,2)
Q=[take_start('n1a'),round(take_start('n1f'),2)]
f=B+'compositions/overlay.html'; s=open(f).read()
s=re.sub(r'var E = \[.*?\];','var E = '+json.dumps(E)+';',s,flags=re.S)
s=re.sub(r'var C = \[.*?\];','var C = '+json.dumps(C,ensure_ascii=False)+';',s,flags=re.S)
s=re.sub(r'var CAP_END = [^,]+, Q = \[[^\]]*\], END = [^;]+;',f'var CAP_END = {END}, Q = {json.dumps(Q)}, END = {END};',s)
open(f,'w').write(s)
D=round(last+1.5,2); i=open(B+'index.html').read(); i=re.sub(r'data-duration="[\d.]+"',f'data-duration="{D}"',i); open(B+'index.html','w').write(i)
print('E',E); print('groupes',len(C),'END',END,'durée',D); print(C[:8])
