# ana/words.json (voix user alignée, tools/align.py) -> ana/anchors.json (clés de build.py). Décalages = avance du texte sur la voix dans la réf.
import json,re,unicodedata,sys
W=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'ana/words.json'))
def n(w):
    w=unicodedata.normalize('NFD',w.lower()); w=''.join(c for c in w if unicodedata.category(c)!='Mn'); return re.sub(r'[^a-z0-9%]','',w)
def S(l,k,i=1):
    c=0
    for x in W:
        if x['line']==l and n(x['w']).startswith(n(k)):
            c+=1
            if c==i: return x['s']
    raise SystemExit(f'ancre ? {l} {k}')
def first(l): return [x for x in W if x['line']==l][0]['s']
def last(l): return [x for x in W if x['line']==l][-1]['e']
A={'hook':0.0,'impossible':S(1,'impossible')-0.15,'stand_in':S(1,"d'avoir")-0.15,'muscles':S(1,'musclees')-0.36,'puissantes':S(1,'puissantes')-0.5,
'poids1':S(1,'poids')-0.27,'quest':S(1,'corps')-0.1,'trompe':first(2)-0.05,'trompe2':S(2,'tu')-0.1,
'salle_in':first(3)-0.1,'salle_txt':S(3,'salle')-0.65,'charges':S(3,'charges')-0.7,'solides_in':S(3,'jambes')-0.4,'solides_txt':S(3,'solides')-0.15,
'scale':first(4)-0.05,'poids2':S(4,'poids')-0.3,'shrink':S(4,'suffit')-0.07,'arrow':S(4,'construire')-0.3,'musc2':S(4,'musclees')-0.3,'correct':S(4,'dessinees')-0.3,
'three':first(5)-0.1,'n1':first(6)-0.15,'complet':S(7,'complet')-0.6,'efficace':S(7,'efficace')-0.25,'pistol':last(7)-0.7,
'quad':S(8,'quadriceps')-0.7,'fess':S(8,'fessiers')-0.7,'isch':S(8,'ischios')-0.65,'moll':S(8,'mollets')-0.8,'chev':S(8,'chevilles')-0.6,
'total':S(9,'totalite')-0.05,'compl':S(10,'compliques')-0.6,'force':S(10,'force')-0.6,'equi':S(10,"d'equilibre")-0.6,
'n2':first(11)-0.2,'sq_static':S(12,'bosser')-0.2,'inter':S(13,'interessant')-0.45,'jump_static':S(13,'cibler')-0.2,'moll2':S(13,'mollets')-0.3,
'explo':S(13,'explosivite')-0.1,'puiss':S(13,'puissance')-0.2,
'n3':first(14)-0.05,'wall_small':S(15,'squats')-1.85,'arrow2':S(15,'squats')-1.1,'naurez':S(15,"n'auras")-0.35,'litt':S(15,'litteralement')-0.2,
'plusde':S(15,'plus')-0.1,'jambes':S(15,'jambes')-0.2,'wall_big':first(16),'iso':S(16,'isometrique')-0.3,'red':S(16,'muscles')-1.0,'hyper':S(16,"l'hypertrophie")-0.75,
'cta':first(17)-0.1,'pct':S(17,'100')-0.3,'perso':S(17,'personnalises')-0.35,'exact':S(17,'adaptes')-0.5,'bio':S(17,'tout')-0.9,'endout':last(17)+0.15,'end':last(17)+0.8}
A['lines']=A['sq_static']+0.5
A={k:round(max(0,v),3) for k,v in A.items()}
# ordre croissant garanti
ks=list(A); 
for i in range(1,len(ks)):
    if A[ks[i]]<A[ks[i-1]] and ks[i] not in ('lines',): print('attention ordre',ks[i-1],ks[i])
json.dump(A,open(sys.argv[2] if len(sys.argv)>2 else 'ana/anchors.json','w'),indent=0); print(len(A),'ancres, fin',A['end'])
