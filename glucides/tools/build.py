# Génère index.html + compositions/{intro,broll,captions}.html depuis raw/words.json (format « Stats de la vraie vie »)
import json, glob, os, re
D='/home/user/Vid-o/glucides/'; W=[[w['s'],w['e'],w['w']] for w in json.load(open(D+'raw/words.json'))]
import wave as _w
def at(word,after=0.0):
    for a,b,t in W:
        if re.sub(r"[.,?!]",'',t).lower()==word.lower() and a>=after-1e-6: return a
    raise SystemExit('mot introuvable: '+word)
_v=_w.open(D+'assets/voice.wav'); DUR=round(_v.getnframes()/_v.getframerate()-0.02,2)   # fin pile sur la dernière image (pas d'image figée)
# RÈGLE (user 15/12) : la mosaïque (4 images) reste jusqu'à la FIN de « réseaux sociaux », coupe au début du mot suivant
INTRO=None   # accroche choc parlée (sans « réseaux sociaux ») : la mosaïque tient toute la 1re phrase
# Passage calé PILE sur la coupe entre la prise de l'accroche et la prise suivante (sinon saut de prise en plein fondu) :
# fin de la transition = 1re image de la prise suivante, si elle tombe après « sociaux ».
# (même calcul d'images que render_cam.py : n = round(out*30) - round(in*30))
SMOOTH=False; TRANS=""   # transition fluide (zoom+fondu) : voir historique git (commit « Transition intro fluide »)
_P=json.load(open(D+'plan.json')); _nf=0; _cut=None
for x in _P:
    if not x['id'].startswith('hook'): _cut=_nf/30; break
    f0=round(x['src_in']*30); _nf+=max(f0+1,round(x['src_out']*30))-f0
SPEED=1.12   # = render_cam.py
if _cut: _cut=round(round(_cut/SPEED*30)/30,3)
INTRO=_cut   # la prise 'hook' finit par définition juste après « sociaux »
ZOOM=round([a for a,b,t in W if t.startswith('Écri')][0]-0.05,2)   # zoom sec sur « Écris »
# --- mots : fusion des élisions + corrections de transcription
M=[]
for s,e,t in W:
    if M and (t[:1] in "'-,%?!" or t.startswith(',')) : M[-1][1]=e; M[-1][2]+=t
    else: M.append([s,e,t])
FIX={'rassasit':'rassasie','féculant':'féculent','féculants':'féculents','stades':'stats','oublié':'oubliées','écri-moi':'écris-moi','cardioagent':'cardio à jeun','cardio-agent':'cardio à jeun','brûle-grès':'brûle-graisses','brûle-graisse':'brûle-graisses','main':'moins','guzzines':'glucides','gustiles':'glucides','8h30':'8 h 30','5h30':'5 h 30','7h':'7 h'}
for m in M:
    w=re.sub(r'[.,?!]$','',m[2]); k=w.lower(); m.append(m[2][-1:] in '.,?!'); m[2]=FIX.get(k,w)
    if m[2] not in ('Europe','Instagram'): m[2]=m[2].lower()
for i in range(1,len(M)):   # corrections contexte (audio = script)
    if M[i][2]=='des' and M[i-1][2] in ('avaler',"c'est"): M[i][2]='tes'
    if M[i][2]=='ça' and M[i+1][2]=='change': M[i][2]='ne'
    if M[i][2] in ('descend','poids','abonne-toi') and M[i][0]>33: M[i][3]=True
    if M[i][2]=='montré': M[i][3]=True   # fin de phrase non ponctuée
# --- groupes 1-3 mots (≤ 16 car.), coupure après ponctuation
G=[];cur=[]
for m in M:
    if cur and (len(cur)==3 or len(' '.join(x[2] for x in cur+[m]))>16): G.append(cur);cur=[]
    cur.append(m)
    if m[3]: G.append(cur);cur=[]
if cur: G.append(cur)
caps=[]
for i,g in enumerate(G):
    st=g[0][0]; en=min(G[i+1][0][0] if i+1<len(G) else DUR, g[-1][1]+0.6)
    caps.append((round(st,2),round(en-st,2),' '.join(x[2] for x in g)))
img=lambda k: 'assets/img/'+os.path.basename(glob.glob(D+'assets/img/'+k+'.*')[0])
# --- vignettes (k, début, fin)
A=[('feculents','Et'),('patate','la'),('labo','Des'),('croissant','Tout'),('patate','Tout'),('phone','pourtant'),('feculents','pour'),
   ('labo','61'),('assiette','Jusqu'),('balance','perds'),('muscu','Parce'),('eau','3'),('balance','La'),(None,'Le')]
B=[];t=0
for k,w in A:
    x=at(w,t); x=round(x-0.05,2) if B or k is None else INTRO
    if B: B[-1][2]=x
    if k: B.append([k,x,None])
    t=x+0.06
B=[tuple(b) for b in B]
REP={"s'il veut bien":"s'il vaut mieux"}
caps=[(a,b,__import__('functools').reduce(lambda t,kv:t.replace(*kv),REP.items(),c)) for a,b,c in caps]
cap_html='\n'.join(f'    <div id="c{i}" class="clip cap" data-start="{s}" data-duration="{d}" data-track-index="0">{t}</div>' for i,(s,d,t) in enumerate(caps))
open(D+'compositions/captions.html','w').write(f'''<template>
  <style>
    #captions {{ position:absolute; inset:0; }}
    #captions .cap {{ position:absolute; left:40px; width:1000px; top:1054px; text-align:center; font-family:"Poppins",sans-serif; font-weight:700;
      font-size:70px; line-height:1.05; color:#fff; letter-spacing:-0.01em; white-space:nowrap;
      text-shadow:0 4px 14px rgba(0,0,0,.55), 0 1px 3px rgba(0,0,0,.7); }}
  </style>
  <div id="captions" data-composition-id="captions" data-width="1080" data-height="1920">
{cap_html}
  </div>
  <script>window.__timelines["captions"] = gsap.timeline({{ paused: true }});</script>
</template>
''')
br='\n'.join(f'    <div id="b_{k}_{i}" class="clip vig" data-start="{s}" data-duration="{round(e-s,2)}" data-track-index="0"><img src="{img(k)}" alt=""></div>' for i,(k,s,e) in enumerate(B))
tw='\n'.join(f'    tl.fromTo("#b_{k}_{i} img", {{scale:1.0}}, {{scale:1.06, duration:{round(e-s,2)}, ease:"none"}}, {s});' for i,(k,s,e) in enumerate(B))
open(D+'compositions/broll.html','w').write(f'''<template>
  <style>
    #broll {{ position:absolute; inset:0; }}
    #broll .vig {{ position:absolute; left:345px; top:1237px; width:392px; height:525px; overflow:hidden; background:#141414; }}
    #broll .vig img {{ width:100%; height:100%; object-fit:cover; }}
  </style>
  <div id="broll" data-composition-id="broll" data-width="1080" data-height="1920">
{br}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
{tw}
    window.__timelines["broll"] = tl;
  </script>
</template>
''')
# Mosaïque comme la référence : rangée haute 1000 px, séparations 497 (haut) / 520 (bas)
T=[('m1',0,0,497,1000),('m2',497,0,583,1000),('m3',0,1000,520,920),('m4',520,1000,560,920)]
tiles='\n'.join(f'    <div class="tile" id="t_{k}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px"><img src="{img(k)}" alt=""></div>' for k,x,y,w,h in T)
open(D+'compositions/intro.html','w').write(f'''<template>
  <style>
    #intro {{ position:absolute; inset:0; overflow:hidden; }}
    #intro #bg {{ position:absolute; inset:0; background:#0d0d0d; }}
    #intro .tile {{ position:absolute; overflow:hidden; background:radial-gradient(circle at 50% 45%,#2a2a2a,#0d0d0d); }}
    #intro .tile img {{ width:100%; height:100%; object-fit:cover; }}
    /* petit encadré comme la référence : détourage 400 px de large, coupé net en bas à y=1197 */
    #intro #pwrap {{ position:absolute; left:0; top:0; width:1080px; height:1197px; overflow:hidden; }}
    #intro #person {{ position:absolute; left:326px; top:570px; width:485px; height:862px; }}
    #intro #title {{ position:absolute; left:40px; width:1000px; top:275px; text-align:center; font-family:"Poppins",sans-serif; font-weight:700;
      font-size:40px; line-height:1.2; color:#fff; text-shadow:0 3px 10px rgba(0,0,0,.7); }}
  </style>
  <div id="intro" data-composition-id="intro" data-width="1080" data-height="1920">
    <div id="bg"></div>
{tiles}
    <div id="pwrap"><video id="person" class="clip" src="assets/hook_cut.webm" data-start="0" data-duration="{INTRO}" data-track-index="0" muted></video></div>
    <div id="title">les stats de la vraie vie<br>que t'as oubliées à cause des réseaux</div>
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    tl.fromTo("#intro .tile img", {{scale:1.08}}, {{scale:1.0, duration:{INTRO}, ease:"none"}}, 0);
    // FORMAT FIGÉ (user 15/12) : passage DIRECT au plein cadre (comme protéines). Transition fluide désactivée (SMOOTH=False).
    // (ancienne option) passage fluide vers le plein cadre. Le détourage grossit jusqu'à coïncider pile avec la face cam
    // (810x1440 @135,560 -> 1080x1920 @0,0), puis mosaïque + titre s'effacent : la coupe finale est invisible.
{TRANS}
    window.__timelines["intro"] = tl;
  </script>
</template>
''')
# MICRO-ZOOMS « montage pro face cam » (user 18/12 ; réf reference/zoom/ref-zoom.mp4 + pratiques monteurs shorts) :
# 3 gestes seulement, jamais à chaque phrase :
#  - RESPIRATION : poussée/recul très lent et continu (sine.inOut), qui enjambe les coupes ;
#  - PUNCH : zoom avant court (0.3 s, expo.out) sur un mot fort / une intonation, puis on relâche doucement ;
#  - ANGLE : aux CHANGEMENTS DE PARTIE seulement, coupe sèche sur un autre cadrage (large <-> serré) = effet 2 caméras.
# Événement tous les ~3-6 s. Origine = visage. Valeurs 1.00-1.15 (facecam 1296 px = net jusqu'à 1.2).
cut=lambda x: min(CUTS_ALL,key=lambda c:abs(c-x))
CUTS_ALL=[round(round(round(x['start']*30)/SPEED)/30,3) for x in _P]
w=lambda word,after=0: round(at(word,after)-0.06,2)
# À ADAPTER par vidéo (EDL) : (temps, geste, échelle)
C=lambda t: cut(t)
EDL=[(INTRO,'angle',1.00),(INTRO,'breath',1.05),(w('pomme'),'punch',1.12),
     (C(6.4),'angle',1.06),(C(6.4),'breath',1.12),
     (C(11.0),'angle',1.00),(w('croissant',12),'punch',1.07),
     (C(12.7),'angle',1.10),(w('pomme',13),'punch',1.17),
     (C(14.7),'angle',1.00),(C(14.7),'breath',1.05),(w('supprimer'),'punch',1.11),
     (C(19.2),'angle',1.08),(C(19.2),'breath',1.13),
     (C(23.0),'angle',1.00),(C(23.0),'breath',1.04),(w('nulle'),'punch',1.10),
     (C(27.0),'angle',1.10),(w('vite'),'punch',1.17),
     (C(28.9),'angle',1.00),(C(28.9),'breath',1.05),(w('3'),'punch',1.12),
     (C(34.8),'angle',1.06),(C(34.8),'breath',1.09),(w('eau.',37) if 0 else 37.52,'punch',1.15),
     (C(37.9),'angle',1.00),(C(37.9),'breath',1.06),(w('lesquels'),'punch',1.13)]
EDL=sorted(EDL,key=lambda e:e[0]); DL=[]
# RÈGLE (user 20/12, tous formats) : JAMAIS de zoom avant puis arrière (punch qui relâche). Entre deux changements d'angle,
# l'échelle ne fait que monter ou rester : une respiration plus basse que l'échelle courante est tenue (pas de dézoom).
_cur=1.0; _E=[]
for t,g,v in EDL:
    if g in ('breath','punch') and v<_cur: v=_cur   # punch plus bas = dézoom : interdit
    _cur=v; _E.append((t,g,v))
EDL=_E
for k,(t,g,v) in enumerate(EDL):
    nxt=next((e[0] for e in EDL[k+1:] if e[0]>t+0.01),ZOOM)
    if g=='angle': DL.append(f'      tl.set("#drift",{{scale:{v}}},{round(t,3)});')
    elif g=='punch': DL.append(f'      tl.to("#drift",{{scale:{v},duration:0.3,ease:"expo.out"}},{round(t,3)});')
    else: DL.append(f'      tl.to("#drift",{{scale:{v},duration:{round(nxt-t-0.03,2)},ease:"sine.inOut"}},{round(t,3)});')
DL.append(f'      tl.set("#drift",{{scale:1}},{ZOOM});   // zoom sec CTA = x1.55 exact (DA)')
DRIFT=chr(10).join(DL)
open(D+'index.html','w').write(f'''<!doctype html>
<html lang="fr">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin:0; padding:0; box-sizing:border-box; }}
      html, body {{ width:1080px; height:1920px; overflow:hidden; background:#000; }}
      #root {{ position:relative; width:100%; height:100%; overflow:hidden; }}
      #camwrap {{ position:absolute; inset:0; transform-origin:348px 14px; }}
      #drift {{ position:absolute; inset:0; transform-origin:500px 640px; }}
      #cam {{ position:absolute; left:0; top:0; width:1080px; height:1920px; object-fit:cover; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920">
      <div id="camwrap"><div id="drift"><video id="cam" class="clip" src="assets/facecam.mp4" data-start="0" data-duration="{DUR}" data-track-index="0" muted></video></div></div>
      <div id="intro_host" data-composition-id="intro" data-composition-src="compositions/intro.html" data-start="0" data-duration="{INTRO}" data-track-index="1" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index:2"></div>
      <div id="broll_host" data-composition-id="broll" data-composition-src="compositions/broll.html" data-start="0" data-duration="{DUR}" data-track-index="2" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index:3"></div>
      <div id="captions_host" data-composition-id="captions" data-composition-src="compositions/captions.html" data-start="0" data-duration="{DUR}" data-track-index="3" data-track-kind="captions" data-width="1080" data-height="1920" style="z-index:4"></div>
      <audio id="voice" class="clip" src="assets/voice.wav" data-start="0" data-duration="{DUR}" data-track-index="4" data-volume="1"></audio>
      <audio id="bgm" class="clip" src="assets/bgm.wav" data-start="0" data-duration="{DUR}" data-track-index="5" data-volume="1"></audio>
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
      tl.set("#camwrap", {{scale:1.55}}, {ZOOM});
{DRIFT}
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
''')
print(len(caps),'sous-titres'); print(' | '.join(c[2] for c in caps))
