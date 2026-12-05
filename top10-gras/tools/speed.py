# débit constant : vitesse par phrase (groupe) = 1.15 × débit médian / débit de la phrase (syllabes/s), bornée -> 'sp' dans plan.json
import json,re,numpy as np
B='/home/user/Vid-o/top10-gras/'
P=json.load(open(B+'plan.json')); S=json.load(open(B+'raw/said.json'))
def syl(t):
    t=t.lower().replace('numéro','nu mé ro').replace('10','dix').replace('18h','dix huit heures')
    t=re.sub(r'\d','un',t); t=re.sub(r'e\b','',t)
    return len(re.findall(r'[aeiouyéèêàâîïôûùœ]+',t))
WS=json.load(open(B+'raw/words_src.json'))   # mots (temps rush) : débit mesuré entre 1er et dernier mot, pauses coupées exclues
G={}
for p in P:
    g=re.match(r'p\d+[a-z]?',p['id']).group(0); G.setdefault(g,[]).append(p)
def kept(a,b,ps): return sum(max(0,min(b,p['src_out'])-max(a,p['src_in'])) for p in ps)
R={g:syl(S[g])/kept(WS[g][0][0],WS[g][-1][1],ps) for g,ps in G.items()}; m=float(np.median(list(R.values())))
SPG={g:round(1.15*float(np.clip((m/r)**0.7,0.9,1.2)),3) for g,r in R.items()}   # correction partielle (comptage syllabes approximatif)
for p in P: p['sp']=SPG[re.match(r'p\d+[a-z]?',p['id']).group(0)]
T=0
for p in P: p['f0']=round(T,4); T+=(p['src_out']-p['src_in'])/p['sp']; p['f1']=round(T,4)
json.dump(P,open(B+'plan.json','w'),indent=1)
print('médian',round(m,2),'durée finale',round(T,2)); print(SPG)
