# plan.json + raw/fcwords.json -> tableaux E et S de overlay.html + durée de index.html
import json,re
B='/home/user/Vid-o/top10-exos/'
P={p['id']:p for p in json.load(open(B+'plan.json'))}; W=json.load(open(B+'raw/fcwords.json'))
st=lambda i:P[i]['start']
def wt(word,after): return next(w[1] for w in W if w[0].startswith(word) and w[1]>=after)-0.05
C=[("Les 10 meilleurs",st('hook_0')),("exos dos,",wt('exos',0)),("du pire au meilleur.",wt('du',0))]
names=[(10,"le soulevé de terre."),(9,"les extensions lombaires."),(8,"le rowing à la barre."),(7,"le rowing inversé."),(6,"le pull-over à la poulie."),
       (5,"le tirage horizontal."),(4,"le rowing aux haltères."),(3,"les tractions."),(2,"le tirage vertical.")]
for n,txt in names: C+=[(f"Numéro {n},",st(f'n{n}_0')),(txt,st(f'n{n}_1'))]
C+=[("Et le numéro 1…",st('n1_0')),("le rowing",st('n1_1')),("buste appuyé.",wt('buste',st('n1_1'))),
    ("D'accord ou pas d'accord ?",st('cta_0')),("Fais ton top 3",st('cta_1')),("en commentaire.",wt('en',st('cta_1')))]
END=P['cta_1']['end']
caps=[[t,a,(C[i+1][1] if i+1<len(C) else END)] for i,(t,a) in enumerate(C)]
assert all(c[1]<c[2] for c in caps), caps
imgs={10:"10-souleve-de-terre",9:"09-extension-lombaires",8:"08-rowing-barre",7:"07-rowing-inverse",6:"06-pullover-poulie",5:"05-tirage-horizontal",4:"04-rowing-haltere",3:"03-tractions",2:"02-tirage-vertical",1:"01-rowing-buste-appuye"}
order=[10,9,8,7,6,5,4,3,2,1];E=[]
for k,n in enumerate(order):
    pop=st('n1_1') if n==1 else st(f'n{n}_0')+0.05
    nxt='cta_0' if n==1 else ('n1_0' if n==2 else f'n{order[k+1]}_0')
    E.append([n,imgs[n],pop,st(nxt)-0.45])
p=B+'compositions/overlay.html'; s=open(p).read()
s=re.sub(r'      var E = \[.*?\];',"      var E = [\n"+",\n".join('        [%d, "%s", %.2f, %.2f]'%tuple(e) for e in E)+"\n      ];",s,flags=re.S)
s=re.sub(r'      var S = \[.*?\];',"      var S = [\n"+",\n".join('        [%s, %.2f, %.2f]'%(json.dumps(c[0],ensure_ascii=False),c[1],c[2]) for c in caps)+"\n      ];",s,flags=re.S)
open(p,'w').write(s)
i=open(B+'index.html').read(); i=re.sub(r'data-duration="[0-9.]+"','data-duration="%.3f"'%END,i); open(B+'index.html','w').write(i)
print('ok',round(END,3))
