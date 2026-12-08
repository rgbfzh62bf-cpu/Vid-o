# ana/words.json (voix user alignée, tools/align.py) -> ana/anchors.json (clés de build.py)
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
d3=(last(3)-first(3))/4.5
A={'hook':0.0,'zoom':S(1,'muscler')-0.3,'glow':S(1,'grands'),'cross':S(1,'Là'),'xmark':S(1,'trompes'),
'classic':first(2),'title':S(2,'classique'),'p1a':S(2,'40'),'p1b':S(2,'25'),'p1c':S(2,'15'),
'tier':first(3),'tierB':first(3)+0.75*d3,'tierA':first(3)+1.8*d3,'tierS':first(3)+2.8*d3,'tierback':first(3)+3.1*d3,
'var':first(4),'var_t':S(4,'variantes'),
'n1':first(5)-0.05,'n1_full':first(6),'p2a':S(6,'35'),'p2b':S(6,'40'),'p2c':S(6,'15'),
'reps':first(7),'reps15':S(7,'15')+1.7,'badge':S(7,'platine')+0.6,'icon':S(7,'Liftoff')-0.5,'v1_end':first(8),'v1_zoom':S(8,'grossir'),
'n2':first(9)-0.05,'n2_full':first(10),'p3a':S(10,'trapezes'),'p3b':S(10,'25'),'p3c':S(10,'10'),'v2_end':first(11),'v2_zoom':S(11,'trapezes'),
'n3':first(12)-0.05,'n3_full':first(13),'p4a':S(13,'40'),'p4b':S(13,'35'),'p4c':S(13,'15'),'v3_end':first(14),'v3_zoom':S(14,'epaissir'),
'n4':first(15)-0.05,'n4_full':first(16),'p5a':S(16,'60'),'p5b':S(16,'20'),'p5c':S(16,'15'),'v4_end':first(17),'v4_zoom':S(17,'reine'),
'recap':first(18),'cta':first(19),'end':last(19)+1.5}
A={k:round(max(0,v),3) for k,v in A.items()}
json.dump(A,open('ana/anchors.json','w'),indent=0); print(len(A),'ancres, fin',A['end'])
