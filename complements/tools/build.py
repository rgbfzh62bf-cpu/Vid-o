# plan_tight.json + raw/fcwords.json -> overlay.html + index.html (DA top 10 épaules, 5 cases plus grandes)
import json,re,difflib,html,unicodedata
B='/home/user/Vid-o/complements/';P=json.load(open(B+'plan_tight.json'));W=json.load(open(B+'raw/fcwords.json'));DUR=round(P[-1]['end'],3)
SP=dict(intro="La whey, je n'en prends absolument pas. Et voici mon classement des cinq compléments pour la musculation, du moins utile au plus utile.",n5="Numéro 5, le magnésium.",b5a="Si t'en manques, ça peut être très intéressant. D'ailleurs, j'en consomme, mais en ce moment, je n'en ai plus.",b5b="Par contre, beaucoup de gens en prennent pour les crampes, et chez les plus de 50 ans, les études montrent que ça ne change pas grand-chose.",n4="Numéro 4, le collagène.",b4a="Il ne faut pas du tout le confondre avec la whey, ce n'est absolument pas le même rôle.",b4b="Le collagène, on le retrouve notamment dans tes tendons.",b4c="J'en consomme, mais pour l'instant, les preuves ne sont pas encore assez solides.",b4d="Donc, ce n'est pas ce que j'achèterais en premier.",tr="Donc ces deux-là, garde ça en tête avant ton prochain achat. Et maintenant, place au top 3.",n3="Numéro 3, la whey.",n3b="Comme je te disais, c'est un complément que je n'utilise absolument pas.",b3a="Et je sais qu'il y en a qui ne vont pas du tout être d'accord avec moi.",b3b="En fait, la whey, c'est simplement de la protéine qui vient du lait.",b3c="Donc si tu as du mal à manger assez de protéines, c'est super pratique.",b3d="Par contre, si tu en manges déjà assez dans tes repas, en rajouter, ça ne va pas t'apporter grand-chose de plus.",n2="Numéro 2, la caféine.",b2a="Avant ta séance, ça peut t'aider à avoir plus de force et à tenir un peu plus longtemps.",b2b="D'ailleurs, si tu consommes du pré-workout, regarde l'étiquette, il y en a souvent dedans.",b2c="Par contre, évite d'en consommer trop tard, parce qu'en moyenne, ça te fait perdre entre 30 minutes et 1 heure de sommeil à peu près.",n1="Et le numéro 1, c'est la créatine.",b1a="Et ce complément fait partie de ma routine.",b1b="On en trouve naturellement dans la viande et le poisson, c'est un des compléments les plus étudiés, c'est d'ailleurs très bien toléré quand on est en bonne santé.",b1c="Avec la musculation, ça t'aide à avoir plus de force que la musculation seule.",b1d="Donc si tu devais en acheter qu'un seul, ce serait celui-là.")
norm=lambda w:re.sub('[^a-z0-9]','',unicodedata.normalize('NFD',w.lower()).encode('ascii','ignore').decode())
seg={}
for p in P:seg.setdefault(p['base'],[p['start'],0])[1]=p['end']
WD=[]
for b,(s0,s1) in seg.items():
    tk=SP[b].split();ww=[w for w in W if s0-.12<=(w['s']+w['e'])/2<s1+.05];hw=[];ht=[]
    for w in ww:
        for q in re.split(r"(?<=')|-",w['w']):
            if norm(q):hw.append(norm(q));ht.append(w['s'])
    st=[next(norm(q) for q in re.split(r"(?<=')|-",t) if norm(q)) for t in tk];T=[None]*len(tk)
    for a,c,n in difflib.SequenceMatcher(None,st,hw,autojunk=False).get_matching_blocks():
        for k in range(n):T[a+k]=ht[c+k]
    T[0]=s0
    if T[-1] is None:T[-1]=max(s1-.35,s0)
    for k in range(len(T)):
        if T[k] is None:
            j=next(j for j in range(k,len(T)) if T[j] is not None);T[k]=T[k-1]+(T[j]-T[k-1])/(j-k+1)
    WD+=[(b,t,round(min(max(o,s0),s1-.05),3)) for t,o in zip(tk,T)]
CH=[];cur=[]
for b,t,o in WD:
    if cur and (len(cur)>=3 or len(' '.join(x[1] for x in cur)+' '+t)>18 or cur[-1][0]!=b or re.search('[,.?!:]$',cur[-1][1])):CH.append(cur);cur=[]
    cur.append((b,t,o))
CH.append(cur);caps=[]
def fit(a,b):return a[0][0]==b[0][0] and len(' '.join(x[1] for x in a+b))<=22
ch=True
while ch:
    ch=False
    for i in range(len(CH)):
        e=CH[i+1][0][2] if i+1<len(CH) else DUR
        if e-CH[i][0][2]>=.33:continue
        for j in (i-1,i):
            if 0<=j and j+1<len(CH) and fit(CH[j],CH[j+1]):CH[j:j+2]=[CH[j]+CH[j+1]];ch=True;break
        if ch:break
for i,c in enumerate(CH):
    s=c[0][2];e=CH[i+1][0][2] if i+1<len(CH) else DUR
    caps.append((s,round(max(e-s,.1),3),' '.join(x[1] for x in c).upper()))
wt=lambda b,i:[w for w in WD if w[0]==b][i][2];ss=lambda b:seg[b][0]
EX=[(5,'n5',2,'n4'),(4,'n4',2,'tr'),(3,'n3',2,'n2'),(2,'n2',2,'n1'),(1,'n1',4,'b1d')]
X0,CW,X1,SW,H,Y0,PT=52,130,188,176,182,534,195
COL={1:'#27F127',2:'#85F124',3:'#F4DA28',4:'#F47C24',5:'#F62225'};y=lambda n:Y0+(n-1)*PT
el=[];tw=[]
for n,b,wi,sw in EX:
    t0=max(wt(b,wi)-.03,0);t1=ss(sw);tn=ss(b)+(.28 if n==1 else 0)
    el.append(f'<img id="big{n}" class="clip big" src="assets/ex/e{n}.png" data-start="{t0:.3f}" data-duration="{t1-t0:.3f}" data-track-index="{20+n}">')
    tw.append(f'tl.fromTo("#big{n}",{{scale:.82,opacity:0}},{{scale:1,opacity:1,duration:.12,ease:"back.out(2)"}},{t0:.3f});')
    el.append(f'<div id="th{n}" class="clip thumb" data-start="{t1:.3f}" data-duration="{DUR-t1:.3f}" data-track-index="{40+n}" style="top:{y(n)}px"><img src="assets/ex/t{n}.png"></div>')
    tw.append(f'tl.fromTo("#th{n} img",{{scale:1.25,opacity:0}},{{scale:1,opacity:1,duration:.12,ease:"power2.out"}},{t1:.3f});')
    # case qui s'allume quand le numéro est dit
    tw.append(f'tl.to("#c_{n}",{{scale:1.12,duration:.14,ease:"back.out(2)"}},{tn:.3f});tl.fromTo("#g_{n}",{{opacity:0}},{{opacity:1,duration:.12}},{tn:.3f});tl.to("#c_{n}",{{scale:1,duration:.2}},{tn+1.5:.3f});tl.to("#g_{n}",{{opacity:0,duration:.25}},{tn+1.5:.3f});')
el.append(f'<div id="q1" class="clip thumb q" data-start="0" data-duration="{ss("b1d"):.3f}" data-track-index="60" style="top:{y(1)}px"><span>?</span></div>')
TU=[w for w in WD if w[0]=='intro' and w[1]=='du'][0][2]
el.append(f'<div id="hook" class="clip hook" data-start="0" data-duration="{P[0]["end"]+.05:.3f}" data-track-index="70"><img src="assets/ex/e3.png"><svg id="hx" viewBox="0 0 372 279"><path d="M40 30L332 249M332 30L40 249" stroke="#F62225" stroke-width="26" stroke-linecap="round"/></svg></div>')
tw.append(f'tl.fromTo("#hx",{{scale:1.6,opacity:0}},{{scale:1,opacity:1,duration:.14,ease:"power3.out"}},{wt("intro",4)-.02:.3f});')
for k,n in enumerate((5,4,3,2,1)):tw.append(f'tl.fromTo("#c_{n}",{{scale:1}},{{scale:1.13,duration:.12,yoyo:true,repeat:1,immediateRender:false}},{TU+k*.24:.3f});')
lad=''.join(f'<div class="slot" style="top:{y(n)}px"></div><div id="g_{n}" class="glow" style="top:{y(n)}px"></div><div id="c_{n}" class="cell" style="top:{y(n)}px;background:{COL[n]}">{n}</div>' for n in COL)
cp=''.join(f'<div id="c{i}" class="clip cap" data-start="{s}" data-duration="{d}" data-track-index="{3+i%2}">{html.escape(t)}</div>' for i,(s,d,t) in enumerate(caps))
open(B+'compositions/overlay.html','w').write(f'''<template>
  <style>
    @font-face {{ font-family: "BarlowXI"; src: url("assets/fonts/Barlow-ExtraBoldItalic.woff2") format("woff2"); font-weight: 800; font-style: italic; }}
    #root {{ position: absolute; inset: 0; overflow: hidden; }}
    #title {{ position: absolute; left: 0; top: 330px; width: 1080px; display: flex; justify-content: center; align-items: center; gap: 18px; font-family: "Inter", sans-serif; font-weight: 600; font-size: 62px; letter-spacing: -0.01em; color: #fff; text-shadow: 0 0 3px rgba(0,0,0,.95), 0 0 6px rgba(0,0,0,.85), 0 0 14px rgba(0,0,0,.7), 0 3px 18px rgba(0,0,0,.6); white-space: nowrap; }}
    #title img {{ height: 60px; }}
    .cell {{ position: absolute; left: {X0}px; width: {CW}px; height: {H}px; border-radius: 16px; display: flex; align-items: center; justify-content: center; font-family: "Inter", sans-serif; font-weight: 900; font-style: italic; font-size: 72px; color: #161616; transform-origin: 50% 50%; }}
    .slot {{ position: absolute; left: {X1}px; width: {SW}px; height: {H}px; border-radius: 14px; background: rgba(95,95,95,.42); box-shadow: inset 0 0 0 2px rgba(255,255,255,.12); }}
    .glow {{ position: absolute; left: {X1}px; width: {SW}px; height: {H}px; border-radius: 14px; opacity: 0; background: rgba(255,255,255,.28); box-shadow: inset 0 0 0 5px #fff; }}
    .thumb {{ position: absolute; left: {X1}px; width: {SW}px; height: {H}px; display: flex; align-items: center; justify-content: center; }}
    .thumb img {{ width: 168px; height: 174px; object-fit: cover; border-radius: 10px; }}
    .q span {{ font-family: "Inter", sans-serif; font-weight: 900; font-size: 110px; color: #fff; text-shadow: 0 3px 10px rgba(0,0,0,.6); }}
    .big {{ position: absolute; left: 650px; top: 1240px; width: 372px; height: 279px; border-radius: 10px; transform-origin: 50% 50%; }}
    .hook {{ position: absolute; left: 650px; top: 1240px; width: 372px; height: 279px; }}
    .hook img {{ width: 372px; height: 279px; border-radius: 10px; }}
    .hook svg {{ position: absolute; left: 0; top: 0; width: 372px; height: 279px; }}
    .cap {{ position: absolute; left: 0; top: 1536px; width: 1080px; text-align: center; font-family: "BarlowXI", sans-serif; font-weight: 800; font-style: italic; font-size: 72px; line-height: 1; color: #fff; white-space: nowrap; text-shadow: 0 0 3px #000, 0 0 5px rgba(0,0,0,.95), 3px 5px 7px rgba(0,0,0,.85); }}
  </style>
  <div id="root" data-composition-id="overlay" data-width="1080" data-height="1920" data-layout-allow-overlap>
    
    <div id="title">Top 5 compléments <img src="assets/chart.svg"></div>
    {lad}{''.join(el)}
    {cp}
  </div>
  <script>(function(){{ var tl = gsap.timeline({{ paused: true }});
{chr(10).join(tw)}
tl.set({{}},{{}},{DUR}); window.__timelines["overlay"] = tl; }})();</script>
</template>
''')
s=open('/tmp/claude-0/s/301187955758/scratchpad/ep/top10-epaules/index.html').read().replace('99.1',str(DUR))
open(B+'index.html','w').write(s)
print(DUR,len(caps));print([(round(a,2),c) for a,_,c in caps]);print([(n,round(wt(b,w),2),ss(b)) for n,b,w,_ in EX])
