# plan.json + raw/islands.json + texte dit -> index.html + compositions/overlay.html (format Top 10 classement)
import json, re, difflib, html
B='/home/user/Vid-o/top10-epaules/'
P=json.load(open(B+'plan.json')); I=json.load(open(B+'raw/islands.json')); BOX=json.load(open(B+'assets/ex/boxes.json'))
SP={'intro':"Voici mon classement des 10 meilleurs exercices d'épaules, du pire au meilleur.",
'n10':"Numéro 10, le tirage menton.",'l3':"Tes trapèzes font presque tout le travail, et il existe bien mieux.",'l4':"Oublie-le.",
'n9':"Numéro 9, les élévations frontales.",'l6':"Ton avant d'épaule bosse déjà à chaque développé.",'l7':"Encore du temps perdu, zappe-le.",
'n8':"Numéro 8, le développé militaire à la barre.",'l10':"Top pour la force, mais tes lombaires et tes triceps lâchent avant tes épaules.",
'l11a':"Si tu fais l'un de ces trois-là, tu passes à côté de la moitié de tes épaules.",'l11b':"Mais la suite est bien meilleure.",
'n7':"Le développé Arnold.",'l13a':"Ça a l'air stylé,",'l13b':"mais la rotation n'apporte rien et tu finis même par pousser moins lourd que ce que tu veux.",
'n6':"Numéro 6, le face pull.",'l15a':"Parfait pour l'arrière d'épaule et la santé de l'articulation.",'l15b':"Mais dur de charger assez lourd pour vraiment progresser.",
'l16':"Avant d'attaquer le top 5, si ça peut t'aider, abonne-toi et enregistre la vidéo.",'l17':"Je classe un nouveau groupe musculaire chaque semaine, alors ne rate rien.",
'n5':"Numéro 5, les élévations latérales aux haltères.",'l19':"Un grand classique, mais en bas du mouvement, il n'y a aucune tension.",
'l20':"Et c'est justement là que le côté de l'épaule s'étire le plus.",'n4':"Numéro 4, le développé assis aux haltères.",
'l22a':"Tu peux charger lourd et bosser en grande amplitude,",'l22b':"mais il y a mieux, et tu vas le voir tout de suite dans le top 3.",
'l23a':"Les trois suivants,",'l23b':"je te conseille de tous les mettre dans ta séance d'épaules au moins deux fois par semaine.",
'l24':"Et là, tu vas vraiment voir la différence.",'n3':"Numéro 3, l'oiseau pour l'arrière d'épaule.",'l27':"C'est l'arrière d'épaule qui donne cet effet 3D de profil.",
'l28':"Et la plupart des gens ne le travaillent jamais.",'n2':"Numéro 2, le développé épaules à la machine.",'l30':"La trajectoire est guidée.",
'l31a':"Tu peux aller proche de l'échec en sécurité à chaque série,",'l31b':"et progresser plus facilement en charge.",
'n1pre':"Pour le numéro 1, le placement compte énormément.",'l33':"Mais bien fait, tu as de la tension dès le premier centimètre du mouvement.",
'l34':"Résultat, des épaules plus larges, et tu parais plus large et plus costaud.",'n1':"Numéro 1, les élévations latérales à la poulie.",
'cta1':"Tu veux des épaules qui remplissent enfin ton t-shirt ?",'cta2':"Je fais ton programme et je te suis jusqu'à ta transformation.",
'cta3':"Lien dans ma bio, ou écris-moi « ÉPAULES » en DM."}
norm=lambda w: re.sub(r"[^a-z0-9]","",w.lower().replace('é','e').replace('è','e').replace('ê','e').replace('à','a').replace('ç','c'))
src2out=lambda t:next((p['start']+t-p['src_in'] for p in P if p['src_in']-.02<=t<=p['src_out']+.02),None)
segs={}
for p in P:
    b=p['id'].rsplit('_',1)[0]; segs.setdefault(b,[]).append(p)
WORDS=[]  # (seg, text, t)
for b,ps in segs.items():
    toks=SP[b].replace(' ?',' ?').replace('« ','« ').replace(' »',' »').split()
    s0,s1=ps[0]['src_in'],ps[-1]['src_out']
    ww=[w for isl in I for w in isl['words'] if s0-.05<=w['s']<=s1]
    hw=[];ht=[]
    for w in ww:
        for k,part in enumerate(re.split(r"(?<=')",w['w'].replace(' ',''))):
            if norm(part): hw.append(norm(part)); ht.append(w['s'])
    st=[]
    for t in toks:
        parts=[x for x in re.split(r"(?<=')|-",t) if norm(x)]; st.append(norm(parts[0]) if parts else '')
    sm=difflib.SequenceMatcher(None,st,hw,autojunk=False); T=[None]*len(toks)
    for a,c,n in sm.get_matching_blocks():
        for k in range(n): T[a+k]=ht[c+k]
    if T[0] is None: T[0]=ww[0]['s'] if ww else s0
    if T[-1] is None: T[-1]=max(ww[-1]['s'] if ww else s1-.3,T[0])
    for k in range(len(T)):
        if T[k] is None:
            j=next(j for j in range(k,len(T)) if T[j] is not None); i=k-1
            T[k]=T[i]+(T[j]-T[i])*(k-i)/(j-i+1)
    for k,t in enumerate(toks):
        o=src2out(T[k])
        if o is None: o=min((abs(p['src_in']-T[k]),p['start']) for p in ps)[1]
        WORDS.append((b,t,round(max(o,0),3)))
# chunks : ≤3 mots, ≤18 car., coupe après ponctuation
CH=[];cur=[]
for i,(b,t,o) in enumerate(WORDS):
    if cur and (len(cur)>=3 or len(' '.join(x[1] for x in cur)+' '+t)>18 or cur[-1][0]!=b or re.search(r"[,.?!:]$",cur[-1][1])): CH.append(cur); cur=[]
    cur.append((b,t,o))
CH.append(cur)
END=round(P[-1]['end'],3)
caps=[]
for i,c in enumerate(CH):
    s=c[0][2]; e=CH[i+1][0][2] if i+1<len(CH) else END
    if i+1<len(CH) and CH[i+1][0][0]!=c[0][0]: e=min(e,max(s+0.25,next(p['end'] for p in P if p['id'].rsplit('_',1)[0]==c[-1][0] and p['end']>=c[-1][2])))
    caps.append((round(s,3),round(max(e-s,0.1),3),' '.join(x[1] for x in c).upper()))
# exos : apparition = 1er mot du nom (après "Numéro N,"), rangement = début de la phrase indiquée
segstart=lambda b: segs[b][0]['start']
def wordt(b,idx): return [w for w in WORDS if w[0]==b][idx][2]
EX=[(10,'n10',2,'n9'),(9,'n9',2,'n8'),(8,'n8',2,'l11a'),(7,'n7',0,'n6'),(6,'n6',2,'l16'),(5,'n5',2,'n4'),(4,'n4',2,'l23a'),(3,'n3',2,'n2'),(2,'n2',2,'n1pre'),(1,'n1',2,'cta1')]
k=1920/1730; ox=42.5
ROWY=[525,607,690,773,855,938,1020,1103,1185,1268]
el=[];tw=[]
for n,b,wi,stow in EX:
    t0=max(wordt(b,wi)-0.03,0); t1=segstart(stow)
    x,y,w,h=BOX[f'e{n}']
    L,T,W,H=(x+ox)*k,y*k,w*k,h*k
    el.append(f'<img id="big{n}" class="clip big" src="assets/ex/e{n}.png" data-start="{t0:.3f}" data-duration="{t1-t0:.3f}" data-track-index="{20+n}" style="left:{L:.1f}px;top:{T:.1f}px;width:{W:.1f}px;height:{H:.1f}px">')
    tw.append(f'tl.fromTo("#big{n}",{{scale:.82,opacity:0}},{{scale:1,opacity:1,duration:.12,ease:"back.out(2)"}},{t0:.3f});')
    el.append(f'<div id="th{n}" class="clip thumb" data-start="{t1:.3f}" data-duration="{END-t1+3:.3f}" data-track-index="{40+n}" style="left:{(196+ox)*k:.1f}px;top:{ROWY[n-1]*k:.1f}px"><img src="assets/ex/e{n}.png"></div>')
    tw.append(f'tl.fromTo("#th{n} img",{{scale:1.25,opacity:0}},{{scale:1,opacity:1,duration:.12,ease:"power2.out"}},{t1:.3f});')
COL=['#27F127','#55EF25','#85F124','#B0F024','#DEF022','#F4DA28','#F4AA23','#F47C24','#F55024','#F62225']
lad=''.join(f'<div class="cell" style="top:{ROWY[i]*k:.1f}px;background:{COL[i]}">{i+1}</div><div class="slot" style="top:{ROWY[i]*k:.1f}px"></div>' for i in range(10))
capel=''.join(f'<div id="c{i}" class="clip cap" data-start="{s}" data-duration="{d}" data-track-index="{3+i%2}">{html.escape(t)}</div>' for i,(s,d,t) in enumerate(caps))
DUR=END
ov=f'''<template>
  <style>
    @font-face {{ font-family: "BarlowXI"; src: url("assets/fonts/Barlow-ExtraBoldItalic.woff2") format("woff2"); font-weight: 800; font-style: italic; }}
    @font-face {{ font-family: "NotoEmo"; src: url("assets/fonts/NotoColorEmoji.ttf") format("truetype"); }}
    #root {{ position: absolute; inset: 0; overflow: hidden; }}
    #title {{ position: absolute; left: 0; top: 330px; width: 1080px; text-align: center; font-family: "Inter", sans-serif; font-weight: 600; font-size: 62px; letter-spacing: -0.01em; color: #fff;
      text-shadow: 0 0 3px rgba(0,0,0,.7), 0 2px 10px rgba(0,0,0,.75); white-space: nowrap; }}
    #title .emo {{ font-family: "NotoEmo"; font-size: 56px; }}
    .cell {{ position: absolute; left: {(4+ox)*k:.1f}px; width: {186*k:.1f}px; height: {78*k:.1f}px; border-radius: 13px; display: flex; align-items: center; justify-content: center;
      font-family: "Inter", sans-serif; font-weight: 900; font-style: italic; font-size: 46px; color: #161616; }}
    .slot {{ position: absolute; left: {(196+ox)*k:.1f}px; width: {184*k:.1f}px; height: {78*k:.1f}px; border-radius: 11px; background: rgba(95,95,95,.42); box-shadow: inset 0 0 0 2px rgba(255,255,255,.12); }}
    .thumb {{ position: absolute; width: {184*k:.1f}px; height: {78*k:.1f}px; display: flex; align-items: center; justify-content: center; }}
    .thumb img {{ max-width: 175px; max-height: 64px; }}
    .big {{ position: absolute; transform-origin: 50% 50%; }}
    .cap {{ position: absolute; left: 0; top: 1536px; width: 1080px; text-align: center; font-family: "BarlowXI", sans-serif; font-weight: 800; font-style: italic; font-size: 72px; line-height: 1; color: #fff; white-space: nowrap;
      text-shadow: 0 0 3px rgba(0,0,0,.9), 3px 5px 6px rgba(0,0,0,.75); }}
  </style>
  <div id="root" data-composition-id="overlay" data-width="1080" data-height="1920" data-layout-allow-overlap>
    <div id="title">Top 10 exercices épaules <span class="emo">📈</span></div>
    {lad}
    {''.join(el)}
    {capel}
  </div>
  <script>
    (function(){{ var tl = gsap.timeline({{ paused: true }});
      {''.join(tw)}
      tl.set({{}},{{}},{DUR});
      window.__timelines["overlay"] = tl; }})();
  </script>
</template>
'''
open(B+'compositions/overlay.html','w').write(ov)
idx=f'''<!doctype html>
<html lang="fr">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #000; }}
      #root {{ position: relative; width: 100%; height: 100%; }}
      #cam {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920" data-fps="30">
      <video id="cam" class="clip" src="assets/facecam.mp4" data-start="0" data-duration="{DUR}" data-track-index="0" data-has-audio="true" data-volume="1"></video>
      <div id="ov" data-composition-id="overlay" data-composition-src="compositions/overlay.html" data-start="0" data-duration="{DUR}" data-track-index="1" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index:2"></div>
      <audio id="music" class="clip" src="assets/music/bed.mp3" data-start="0" data-duration="{DUR}" data-track-index="2" data-volume="0.08"></audio>
    </div>
    <script>
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
'''
open(B+'index.html','w').write(idx)
json.dump({'words':WORDS,'caps':caps},open(B+'raw/timing.json','w'),ensure_ascii=False,indent=0)
print('dur',DUR,'caps',len(caps)); [print(c) for c in caps[:14]]
