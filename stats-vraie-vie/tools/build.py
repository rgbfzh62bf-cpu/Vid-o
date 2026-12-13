# génère index.html + compositions/broll.html + compositions/captions.html (temps = facecam.mp4)
import json
B='/home/user/Vid-o/stats-vraie-vie/'
DUR=28.7
SEG=[3.7667,6.0333,7.6333,11.5,13.6,15.6,17.8333,19.8333,25.1,27.5,28.3667]  # fins de morceaux
def R(x0,y0,x1,y1):  # écran IG 888x1730 -> reel 1080x1920
    k=1.1098; return (round((x0+42.6)*k),round(y0*k),round((x1-x0)*k),round((y1-y0)*k))
# photos B-roll : (fichier, début, fin, rect écran réf)
PH=[("p1",SEG[0],SEG[1],(270,1040,617,1660)),("p2",SEG[1],SEG[2],(262,1040,625,1665)),
    ("p3",SEG[2],10.42,(255,1140,632,1617)),("p4",10.42,12.28,(280,1155,608,1595)),
    ("p5",12.28,SEG[4],(312,1105,577,1575)),("p6",SEG[4],SEG[5],(265,1145,623,1612)),
    ("p7",SEG[5],SEG[6],(300,1065,588,1572)),("p8",SEG[6],SEG[7],(268,1112,620,1582)),
    ("p9",SEG[7],SEG[8],(293,1047,595,1582))]
HOOK=SEG[0]
TILES=[("c_gym",0,0,497,1002),("c_track",497,0,583,1002),("c_sled",0,1002,520,918),("c_run",520,1002,560,918)]
CAP=[("les statistiques de",0.0),("la vraie vie",0.84),("que tu as",1.36),("complètement oubliées",1.92),("à cause des",2.62),("réseaux sociaux",3.04),
("1 personne sur",3.9),("3 ne fait",4.44),("aucun sport",5.24),("mais genre aucun",6.16),("sport",7.18),
("et pourtant",7.7),("quand tu vas sur",8.54),("Instagram",9.0),("t'as l'impression que",9.8),("ton footing du",10.46),("dimanche",11.1),
("c'est devenu quelque",11.48),("chose de complètement",12.32),("banal",13.1),
("mais le fait",13.7),("que tu sois",14.12),("allé à la",14.6),("salle de sport",14.92),
("que t'aies run",15.7),("ton 10 K",16.34),("avec ton run",16.88),("club",17.42),
("que t'aies simplement",17.94),("fait tes 10 000",18.58),("pas par jour",19.16),
("et ben ça",19.98),("fait que tu",20.84),("fais partie des",21.64),("10 % des gens",22.7),("les plus sportifs",23.76),("en France",24.58),
("ne laisse pas",25.18),("les réseaux écraser",25.52),("ça c'est important",26.3),("abonne-toi surtout",27.58)]
SENT=[3.62,5.90,7.48,9.42,13.54,15.48,17.62,19.82,24.94,27.34,28.25]
caps=[]
for i,(t,s) in enumerate(CAP):
    s=max(s-0.04,0.0); nx=CAP[i+1][1]-0.04 if i+1<len(CAP) else DUR
    se=next(x for x in SENT if x>s+0.05)+0.08
    caps.append((t,round(s,2),round(min(nx,se),2)))
f=lambda v:f"{v:.3f}"
# ---- broll
h=['<template>','<style>',
'#broll{position:absolute;inset:0;overflow:hidden;font-family:"Inter",sans-serif;color:#fff}',
'#broll .abs{position:absolute}',
'#broll .tile{object-fit:cover}',
'#broll .ph{object-fit:cover;box-shadow:0 0 0 1px rgba(0,0,0,.25)}',
'#title{left:0;top:268px;width:1080px;text-align:center;font-weight:700;font-size:46px;line-height:57px;letter-spacing:-0.045em;white-space:nowrap;text-shadow:0 2px 6px rgba(0,0,0,.55),0 0 2px rgba(0,0,0,.5)}',
'</style>','<div id="broll" data-composition-id="broll" data-width="1080" data-height="1920">']
for n,x,y,w,hh in TILES:
    h.append(f'<img id="{n}" class="clip abs tile" src="assets/photos/{n}.jpg" style="left:{x}px;top:{y}px;width:{w}px;height:{hh}px" data-start="0" data-duration="{f(HOOK)}" data-track-index="1">')
h.append(f'<div id="title" class="clip abs" data-start="0" data-duration="{f(HOOK)}" data-track-index="2">les stats de la vraie vie<br>que t\'as oubliées à cause des réseaux<br>(Partie 1)</div>')
for n,s,e,r in PH:
    x,y,w,hh=R(*r)
    h.append(f'<img id="{n}" class="clip abs ph" src="assets/photos/{n}.jpg" style="left:{x}px;top:{y}px;width:{w}px;height:{hh}px" data-start="{f(s)}" data-duration="{f(e-s)}" data-track-index="3">')
h+=['</div>','<script>window.__timelines=window.__timelines||{};window.__timelines["broll"]=gsap.timeline({paused:true});</script>','</template>']
open(B+'compositions/broll.html','w').write('\n'.join(h))
# ---- captions
c=['<template>','<style>',
'#caps{position:absolute;inset:0;overflow:hidden;font-family:"Inter",sans-serif}',
'#caps .cap{position:absolute;left:40px;width:1000px;top:1033px;text-align:center;color:#fff;font-weight:700;font-size:82px;line-height:96px;letter-spacing:-0.05em;white-space:nowrap;text-shadow:0 3px 10px rgba(0,0,0,.45),0 0 3px rgba(0,0,0,.35)}',
'</style>','<div id="caps" data-composition-id="caps" data-width="1080" data-height="1920">']
for i,(t,s,e) in enumerate(caps):
    c.append(f'<div id="c{i:02d}" class="clip cap" data-start="{f(s)}" data-duration="{f(e-s)}" data-track-index="1">{t}</div>')
c+=['</div>','<script>window.__timelines=window.__timelines||{};window.__timelines["caps"]=gsap.timeline({paused:true});</script>','</template>']
open(B+'compositions/captions.html','w').write('\n'.join(c))
# ---- index
x,y,w,hh=304,697,480,500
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
      #cam {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; z-index: 0; }}
      #inset {{ position: absolute; left: {x}px; top: {y}px; width: {w}px; height: {hh}px; object-fit: fill; z-index: 2; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920">
      <video id="cam" class="clip" src="assets/facecam.mp4" data-start="0" data-duration="{DUR}" data-track-index="0" data-has-audio="true" data-volume="1"></video>
      <div id="br" data-composition-id="broll" data-composition-src="compositions/broll.html" data-start="0" data-duration="{DUR}" data-track-index="1" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index:1"></div>
      <video id="inset" class="clip" src="assets/inset.webm" muted data-layout-allow-occlusion data-start="0" data-duration="{f(HOOK)}" data-track-index="2"></video>
      <div id="cp" data-composition-id="caps" data-composition-src="compositions/captions.html" data-start="0" data-duration="{DUR}" data-track-index="3" data-track-kind="captions" data-width="1080" data-height="1920" style="z-index:3"></div>
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
'''
open(B+'index.html','w').write(idx)
print(len(caps),'captions', caps[:3], caps[-2:])
