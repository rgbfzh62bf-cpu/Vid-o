# ana/words.json (voix user alignée) -> ana/anchors.json (clés de build.py)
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
A={'hook':0.0,'title':S(1,'pompes'),'chest':S(1,'ça'),'arrow':S(1,'seulement'),'trompez':S(1,'Grosse'),'erreur':S(1,'erreur'),
'classique':S(2,'Une'),'classique_t':S(2,'classique'),'p55':S(2,'55'),'p30':S(2,'30'),'p15':S(2,'15'),'front':S(3,'Et'),'variantes':S(4,'Voici'),
'n1':first(5)-0.05,'n1_nom':S(5,'pompes'),'n1_red':S(6,'Elles'),'n1_box':S(6,'visent'),'v1_65':S(6,'65'),'v1_25':S(6,'25'),'v1_10':S(6,'10'),'v1_stay':S(7,'La'),
'n2':first(8)-0.05,'n2_nom':S(8,'pompes'),'n2_red':last(8)+0.15,'v2_ins':last(8)+0.25,'v2_55':S(9,'55'),'v2_25':S(9,'25'),'v2_15':S(9,'15'),'v2_stay':S(10,'Parfait'),
'n3':first(11)-0.05,'n3_nom':S(11,'pompes'),'n3_red':last(11)+0.15,'v3_ins':last(11)+0.25,'v3_45':S(12,'45'),'v3_25':S(12,'25'),'v3_30':S(12,'30'),'v3_stay':S(13,'Le'),'v3_out':S(13,'Le')+0.3,'v3_arr':S(13,'corps'),
'n4':first(14)-0.05,'n4_nom':S(14,'pompes'),'n4_red':S(15,'Environ'),'v4_65':S(15,'65'),'v4_20':S(15,'20'),'v4_15':S(15,'15'),'v4_stay':S(16,'La'),
'cta':S(17,'Pour'),'cta_pill':S(17,'lien'),'cta_sub':S(18,'abonne'),'end':W[-1]['e']+0.8}
A={k:round(max(0,v),3) for k,v in A.items()}
json.dump(A,open('ana/anchors.json','w'),indent=0); print(len(A),'ancres, fin',A['end'])
