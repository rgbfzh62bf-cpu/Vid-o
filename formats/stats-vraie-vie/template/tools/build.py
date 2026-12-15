# Génère index.html + compositions/{intro,broll,captions}.html depuis raw/words.json (format « Stats de la vraie vie »)
# À ADAPTER par vidéo : A (vignette, mot déclencheur), T (4 tuiles mosaïque), FIX/REP (corrections sous-titres). Fin d'intro = automatique après « sociaux ».
import json, glob, os, re
D=__import__('os').getcwd()+'/'; W=[[w['s'],w['e'],w['w']] for w in json.load(open(D+'raw/words.json'))]
for i in range(len(W)-1):   # « faire à des » : le « à » est dit (segment continu) mais raté par la transcription
    if W[i][2]=='faire' and W[i+1][2]=='des': W.insert(i+1,[W[i][1]-0.04,W[i][1],'à']); break
import wave as _w
def at(word,after=0.0):
    for a,b,t in W:
        if re.sub(r"[.,?!]",'',t).lower()==word.lower() and a>=after-1e-6: return a
    raise SystemExit('mot introuvable: '+word)
_v=_w.open(D+'assets/voice.wav'); DUR=round(_v.getnframes()/_v.getframerate()+0.3,2)
# RÈGLE (user 15/12) : la mosaïque (4 images) reste jusqu'à la FIN de « réseaux sociaux », coupe au début du mot suivant
_i=next(i for i,(a,b,t) in enumerate(W) if re.sub(r"[.,?!]",'',t).lower()=='sociaux')
INTRO=round(W[_i+1][0]-0.03 if _i+1<len(W) else W[_i][1]+0.1,2)
# Passage calé PILE sur la coupe entre la prise de l'accroche et la prise suivante (sinon saut de prise en plein fondu) :
# fin de la transition = 1re image de la prise suivante, si elle tombe après « sociaux ».
# (même calcul d'images que render_cam.py : n = round(out*30) - round(in*30))
_P=json.load(open(D+'plan.json')); _nf=0; _cut=None
for x in _P:
    if not x['id'].startswith('hook'): _cut=_nf/30; break
    f0=round(x['src_in']*30); _nf+=max(f0+1,round(x['src_out']*30))-f0
if _cut and W[_i][1]-0.05<=_cut<=INTRO+0.3: INTRO=round(_cut,3); ZOOM=round(at('Écris')-0.05,2)
# --- mots : fusion des élisions + corrections de transcription
M=[]
for s,e,t in W:
    if M and (t[:1] in "'-," or t.startswith(',')) : M[-1][1]=e; M[-1][2]+=t
    else: M.append([s,e,t])
FIX={'stades':'stats','oublié':'oubliées','muscles':'muscle'}
for m in M:
    w=re.sub(r'[.,?!]$','',m[2]); k=w.lower(); m.append(m[2][-1:] in '.,?!'); m[2]=FIX.get(k,w)
    if m[2] not in ('Europe','Instagram'): m[2]=m[2].lower()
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
A=[('labo','Des'),('i4','Après'),('phone','pourtant'),('etudes','vrai'),('halteres','Léger'),('force','Par'),('squat','Dans'),
   ('carnet','Concrètement'),('muscu','attention'),('disques','veux'),(None,'Ne')]
B=[];t=0
for k,w in A:
    x=at(w,t); x=round(x-0.05,2) if B or k is None else INTRO
    if B: B[-1][2]=x
    if k: B.append([k,x,None])
    t=x+0.06
B=[tuple(b) for b in B]
REP={'9%':'9 %','la force ':'la force','schéma de série':'schéma de séries','de série en':'de séries en'}
caps=[(a,b,__import__('functools').reduce(lambda t,kv:t.replace(*kv),REP.items(),c)) for a,b,c in caps]
cap_html='\n'.join(f'    <div id="c{i}" class="clip cap" data-start="{s}" data-duration="{d}" data-track-index="0">{t}</div>' for i,(s,d,t) in enumerate(caps))
open(D+'compositions/captions.html','w').write(f'''<template>
  <style>
    #captions {{ position:absolute; inset:0; }}
    #captions .cap {{ position:absolute; left:40px; width:1000px; top:850px; text-align:center; font-family:"Poppins",sans-serif; font-weight:700;
      font-size:84px; line-height:1.05; color:#fff; letter-spacing:-0.01em; white-space:nowrap;
      text-shadow:0 4px 14px rgba(0,0,0,.55), 0 1px 3px rgba(0,0,0,.7); }}
  </style>
  <div id="captions" data-composition-id="captions" data-width="1080" data-height="1920">
{cap_html}
  </div>
  <script>window.__timelines["captions"] = gsap.timeline({{ paused: true }});</script>
</template>
''')
br='\n'.join(f'    <div id="b_{k}" class="clip vig" data-start="{s}" data-duration="{round(e-s,2)}" data-track-index="0"><img src="{img(k)}" alt=""></div>' for k,s,e in B)
tw='\n'.join(f'    tl.fromTo("#b_{k} img", {{scale:1.0}}, {{scale:1.06, duration:{round(e-s,2)}, ease:"none"}}, {s});' for k,s,e in B)
open(D+'compositions/broll.html','w').write(f'''<template>
  <style>
    #broll {{ position:absolute; inset:0; }}
    #broll .vig {{ position:absolute; left:360px; top:975px; width:360px; height:500px; overflow:hidden; background:#141414;
      box-shadow:0 10px 30px rgba(0,0,0,.35); }}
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
T=[('force',0,0),('i4',540,0),('muscu',0,960),('halteres',540,960)]
tiles='\n'.join(f'    <div class="tile" id="t_{k}" style="left:{x}px;top:{y}px"><img src="{img(k)}" alt=""></div>' for k,x,y in T)
open(D+'compositions/intro.html','w').write(f'''<template>
  <style>
    #intro {{ position:absolute; inset:0; overflow:hidden; }}
    #intro #bg {{ position:absolute; inset:0; background:#0d0d0d; }}
    #intro .tile {{ position:absolute; width:540px; height:960px; overflow:hidden; background:radial-gradient(circle at 50% 45%,#2a2a2a,#0d0d0d); }}
    #intro .tile img {{ width:100%; height:100%; object-fit:cover; }}
        #intro #shade {{ position:absolute; inset:0; background:linear-gradient(to bottom, rgba(0,0,0,.45), rgba(0,0,0,0) 30%, rgba(0,0,0,0) 70%, rgba(0,0,0,.35)); }}
    #intro #pwrap {{ position:absolute; left:135px; top:560px; width:810px; height:1440px; }}
    #intro #person {{ position:absolute; left:0; top:0; width:810px; height:1440px;
      -webkit-mask-image:linear-gradient(to bottom,#000 72%,transparent 92%); mask-image:linear-gradient(to bottom,#000 72%,transparent 92%); }}
    #intro #title {{ position:absolute; left:40px; width:1000px; top:200px; text-align:center; font-family:"Poppins",sans-serif; font-weight:700;
      font-size:46px; line-height:1.2; color:#fff; text-shadow:0 3px 10px rgba(0,0,0,.7); }}
  </style>
  <div id="intro" data-composition-id="intro" data-width="1080" data-height="1920">
    <div id="bg"></div>
{tiles}
    <div id="shade"></div>
    <div id="pwrap"><video id="person" class="clip" src="assets/hook_cut.webm" data-start="0" data-duration="{INTRO}" data-track-index="0" muted></video></div>
    <div id="title">les stats de la vraie vie<br>que t'as oubliées à cause des réseaux</div>
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    tl.fromTo("#intro .tile img", {{scale:1.08}}, {{scale:1.0, duration:{INTRO}, ease:"none"}}, 0);
    // RÈGLE (user 15/12) : passage fluide vers le plein cadre. Le détourage grossit jusqu'à coïncider pile avec la face cam
    // (810x1440 @135,560 -> 1080x1920 @0,0), puis mosaïque + titre s'effacent : la coupe finale est invisible.
    tl.fromTo("#pwrap", {{x:0, y:0, scale:1}}, {{x:-135, y:-560, scale:1080/810, transformOrigin:"0 0", duration:0.4, ease:"power2.inOut"}}, {round(INTRO-0.62,2)});
    tl.fromTo("#person", {{webkitMaskImage:"linear-gradient(to bottom,#000 72%,transparent 92%)", maskImage:"linear-gradient(to bottom,#000 72%,transparent 92%)"}}, {{webkitMaskImage:"linear-gradient(to bottom,#000 100%,transparent 100%)", maskImage:"linear-gradient(to bottom,#000 100%,transparent 100%)", duration:0.4, ease:"power2.inOut"}}, {round(INTRO-0.62,2)});
    tl.fromTo(["#intro #bg","#intro .tile","#intro #shade","#intro #title"], {{opacity:1}}, {{opacity:0, duration:0.22, ease:"power1.out"}}, {round(INTRO-0.22,2)});
    window.__timelines["intro"] = tl;
  </script>
</template>
''')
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
      #camwrap {{ position:absolute; inset:0; transform-origin:50% 33%; }}
      #cam {{ position:absolute; left:0; top:0; width:1080px; height:1920px; object-fit:cover; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920">
      <div id="camwrap"><video id="cam" class="clip" src="assets/facecam.mp4" data-start="0" data-duration="{DUR}" data-track-index="0" muted></video></div>
      <div id="intro_host" data-composition-id="intro" data-composition-src="compositions/intro.html" data-start="0" data-duration="{INTRO}" data-track-index="1" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index:2"></div>
      <div id="broll_host" data-composition-id="broll" data-composition-src="compositions/broll.html" data-start="0" data-duration="{DUR}" data-track-index="2" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index:3"></div>
      <div id="captions_host" data-composition-id="captions" data-composition-src="compositions/captions.html" data-start="0" data-duration="{DUR}" data-track-index="3" data-track-kind="captions" data-width="1080" data-height="1920" style="z-index:4"></div>
      <audio id="voice" class="clip" src="assets/voice.wav" data-start="0" data-duration="{DUR}" data-track-index="4" data-volume="1"></audio>
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
      tl.fromTo("#camwrap", {{scale:1}}, {{scale:1.32, duration:0.22, ease:"power2.out"}}, {ZOOM});
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
''')
print(len(caps),'sous-titres'); print(' | '.join(c[2] for c in caps))
