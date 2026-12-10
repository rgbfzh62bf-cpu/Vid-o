# correspondance temps réf (reel) -> temps voix user, par mots appariés. -> ana/warp.json + ana/my_words.json
import json,re,unicodedata,difflib
def n(w):
    w=unicodedata.normalize('NFD',w.lower()); w=''.join(c for c in w if unicodedata.category(c)!='Mn'); return re.sub(r'[^a-z0-9%]','',w)
r=json.load(open('work/transcript.json')); r=r if isinstance(r,list) else r['words']
R=[(n(x.get('text') or x.get('word')),x['start']-0.8) for x in r]; R=[x for x in R if x[0] and 0.2<x[1]<63.6]
M=[]
for l in open('work/vc/words.txt'):
    s,e,w=l.split(None,2); M.append((n(w),float(s),float(e),w.strip()))
Mm=[x for x in M if x[1]<67.4]
sm=difflib.SequenceMatcher(None,[x[0] for x in R],[x[0] for x in Mm],autojunk=False)
P=[]
for b in sm.get_matching_blocks():
    for q in range(b.size): P.append((round(R[b.a+q][1],3),round(Mm[b.b+q][1],3)))
P=[(0.0,0.0)]+P
json.dump(P,open('ana/warp.json','w')); json.dump([[w,s,e] for _,s,e,w in M],open('ana/my_words.json','w'),ensure_ascii=False)
print(len(P),'paires ; ex',P[::12])
