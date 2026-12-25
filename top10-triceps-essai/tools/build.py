import json,re,html
J=json.load(open('raw/recut.json')); R=J['r']; SP=J['speed']; G={r['base']:r for r in R}; END=R[-1]['end']
old=[(t,x.upper().replace("L'A FAIT",'LA FAIT')) for x,t in json.loads(re.search(r'var C = (\[\[.*?\]\]);',open('src/old_overlay.html').read()).group(1))]
TK={}
for p in json.load(open('src/plan.json')): TK.setdefault(p['take'],p['start'])
own=lambda t: max((s,k) for k,s in TK.items() if s-.12<=t)[1]
caps=[]
for r in R:
    c=[(t,x) for t,x in old if own(t)==r['base']]
    for i,(t,x) in enumerate(c): caps.append([r['start'] if i==0 else r['start']+(t-r['old'])/SP,x,r['base']])
for i,c in enumerate(caps): c.append(caps[i+1][0] if i+1<len(caps) else END)
at=lambda base,txt: next(c[0] for c in caps if c[2]==base and txt in c[1])
COL=['#27F127','#55EF25','#85F124','#B0F024','#DEF022','#F4DA28','#F4AA23','#F47C24','#F55024','#F62225']
HN={10:'Dips banc',9:'Kickback',8:'Pompes diamant'}
NXT={10:'n9',9:'n8',8:'n7',7:'n6',6:'n5',5:'n4',4:'n3',3:'n2',2:'n1e',1:None}
Y=lambda n:[582.7,673.7,765.8,857.9,948.9,1041,1132,1224.1,1315.1,1407.3][n-1]
f=lambda x:f'{x:.3f}'
el=[];tw=[];sfx=[]
HK=G['n10']['start']
# accroche : 3 cartes barrées
hits=[.12,.42,.72]; x0=[60,390,720]; tx=[at('tr1','CES TROIS')+i*.22 for i in range(3)]
for i,n in enumerate((10,9,8)):
    el.append(f'<div id="h{n}" class="clip hk" data-start="0" data-duration="{f(HK)}" data-track-index="{60+i}" style="left:{x0[i]}px"><div class="in"><img src="assets/ex/e{n}_b.jpg"><span>{HN[n]}</span><svg viewBox="0 0 100 100" preserveAspectRatio="none"><path d="M8 8L92 92M92 8L8 92"/></svg></div></div>')
    tw.append(f'tl.fromTo("#h{n} svg",{{scale:1.9,opacity:0}},{{scale:1,opacity:1,duration:.13,ease:"power3.in"}},{tx[i]:.3f});')
    sfx.append(('hit',tx[i]+.1))
el.append(f'<div id="t0" class="clip ttl big0" data-start="0" data-duration="{f(HK)}" data-track-index="50"><b>Tu fais encore<br>ces <i>3 exos</i> triceps ?</b></div>')
A,B=G['n5']['start'],G['n3']['start']
T1=G['n1f']['start']
for i,(a,b,t) in enumerate([(HK,A,'Top 10 exercices triceps'),(A,B,'Tu devines le <i style="color:#39ff39">n°1</i> ?'),(B,END,'Top 10 exercices triceps')]):
    el.append(f'<div id="t{i+1}" class="clip ttl{" q" if i==1 else ""}" data-start="{f(a)}" data-duration="{f(b-a)}" data-track-index="50"><b>{t}</b></div>')
tw.append(f'tl.fromTo("#t2 b",{{scale:.7}},{{scale:1,duration:.22,ease:"back.out(2)"}},{A:.3f});')
# suspense : « ? » dans la case 1 jusqu'à l'annonce du n°1
el.append(f'<div id="q1" class="clip qm" data-start="{f(HK)}" data-duration="{f(T1-HK)}" data-track-index="49" style="top:{Y(1)}px"><b>?</b></div>')
n_=int((T1-HK-.6)/1.2); tw.append(f'tl.fromTo("#q1 b",{{scale:.85}},{{scale:1.2,duration:.6,ease:"sine.inOut",yoyo:true,repeat:{2*n_-1}}},{HK+.35:.3f});')
lad=''.join(f'<div class="cell" style="top:{Y(i+1)}px;background:{COL[i]}">{i+1}</div><div class="slot" style="top:{Y(i+1)}px"></div>' for i in range(10))
el.append(f'<div id="lad" class="clip full" data-start="{f(HK)}" data-duration="{f(END-HK)}" data-track-index="51"><div class="lin">{lad}</div></div>')
tw.append(f'tl.fromTo("#lad .lin",{{x:-480}},{{x:0,duration:.3,ease:"power3.out"}},{HK:.3f});')
for n in range(10,0,-1):
    b=f'n{n}' if n>1 else 'n1f'; w=[c for c in caps if c[2]==b]; t0=w[1][0] if n>1 else w[0][0]
    t1=G[NXT[n]]['start'] if NXT[n] else END; c=COL[n-1]
    el.append(f'<div id="k{n}" class="clip card" data-start="{f(t0)}" data-duration="{f(t1-t0)}" data-track-index="{10+n%2}"><div class="in" ><img src="assets/ex/e{n}_a.jpg"><img class="b" src="assets/ex/e{n}_b.jpg"><svg viewBox="0 0 100 100" preserveAspectRatio="none"><path d="M12 8L88 92M88 8L12 92"/></svg></div></div>')
    tw.append(f'tl.fromTo("#k{n} .in",{{y:70,scale:.86,opacity:0}},{{y:0,scale:1,opacity:1,duration:.2,ease:"back.out(1.7)"}},{t0:.3f});')
    # mouvement départ / arrivée
    t=t0+.55; o=1
    while t<t1-.25: tw.append(f'tl.to("#k{n} .b",{{opacity:{o},duration:.14,ease:"none"}},{t:.3f});'); o=1-o; t+=.7
    sfx.append(('pop',t0))
    x={10:at('n10x','MAIS'),9:at('n9y','ZÉRO'),8:G['n8y']['start']}.get(n)
    if x: tw.append(f'tl.fromTo("#k{n} svg",{{scale:1.8,opacity:0}},{{scale:1,opacity:1,duration:.13,ease:"power3.in"}},{x:.3f});'); sfx.append(('hit',x+.1))
    if NXT[n]:
        el.append(f'<div id="s{n}" class="clip th" data-start="{f(t1)}" data-duration="{f(END-t1)}" data-track-index="{30+n}" style="top:{Y(n)}px"><img src="assets/ex/e{n}_b.jpg"></div>')
        tw.append(f'tl.fromTo("#s{n} img",{{scale:1.6,opacity:0}},{{scale:1,opacity:1,duration:.16,ease:"power2.out"}},{t1:.3f});')
# carte « ? » pendant l'explication du n°1
qa=G['n1e']['start']
el.append(f'<div id="qk" class="clip card" data-start="{f(qa)}" data-duration="{f(T1-qa)}" data-track-index="12"><div class="in qi"><b>?</b></div></div>')
tw.append(f'tl.fromTo("#qk .in",{{y:70,scale:.86,opacity:0}},{{y:0,scale:1,opacity:1,duration:.2,ease:"back.out(1.7)"}},{qa:.3f});')
tw.append(f'tl.fromTo("#qk b",{{scale:.85}},{{scale:1.15,duration:.5,ease:"sine.inOut",yoyo:true,repeat:{int((T1-qa-.3)/.5)-1}}},{qa+.2:.3f});')
for i,(s,t,b,e) in enumerate(caps):
    m=re.fullmatch(r'n(\d+)',b); st=''
    el.append(f'<div id="c{i}" class="clip cap" data-start="{f(s)}" data-duration="{f(e-s)}" data-track-index="{3+i%2}"><span{st}>{html.escape(t)}</span></div>')
open('compositions/overlay.html','w').write('''<template><style>
@font-face{font-family:BX;src:url("assets/fonts/Barlow-ExtraBoldItalic.woff2") format("woff2")}
@font-face{font-family:IN;src:url("assets/fonts/inter-600.woff2") format("woff2")}
#root{position:absolute;inset:0;overflow:hidden}
.full{position:absolute;inset:0}
.ttl{position:absolute;left:0;top:330px;width:1080px;text-align:center;font-family:IN;font-size:62px;line-height:1.15;color:#fff;white-space:nowrap}
.ttl b{font-weight:600;-webkit-text-stroke:7px rgba(0,0,0,.8);paint-order:stroke fill;text-shadow:0 2px 10px rgba(0,0,0,.6)}.ttl i{font-style:normal;color:#ff4d4d}
.big0{top:285px;font-size:84px}
.ttl b{display:inline-block}.q{top:318px;font-size:80px}
.qm{position:absolute;left:264.7px;width:204px;height:86.6px;display:flex;align-items:center;justify-content:center;font-family:IN;font-size:66px;color:#39ff39}.qm b{font-weight:600;display:inline-block;-webkit-text-stroke:7px rgba(0,0,0,.8);paint-order:stroke fill}
.cell{position:absolute;left:51.6px;width:206px;height:86.6px;border-radius:13px;display:flex;align-items:center;justify-content:center;font-family:"Inter",sans-serif;font-weight:900;font-style:italic;font-size:46px;color:#161616}
.slot{position:absolute;left:264.7px;width:204px;height:86.6px;border-radius:11px;background:rgba(95,95,95,.42);box-shadow:inset 0 0 0 2px rgba(255,255,255,.12)}
.th{position:absolute;left:314px;width:105px;height:86.6px;display:flex;align-items:center}
.th img{width:105px;height:79px;border-radius:8px;display:block}
.card{position:absolute;left:530px;top:1226px;width:392px;height:294px}
.card .in{position:absolute;inset:0;border:5px solid #fff;border-radius:16px;overflow:hidden;background:#111}
.card img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}.card .b{opacity:0}
.qi{display:flex;align-items:center;justify-content:center;font-family:IN;font-size:210px;color:#39ff39}.qi b{font-weight:600;display:inline-block}
.card svg,.hk svg{position:absolute;inset:0;width:100%;height:100%;opacity:0}
svg path{stroke:#ff2a2a;stroke-width:9;stroke-linecap:round;fill:none}
.hk{position:absolute;top:1240px;width:300px;height:276px}
.hk .in{position:absolute;inset:0;border:5px solid #fff;border-radius:16px;overflow:hidden;background:#111}
.hk img{width:100%;height:212px;object-fit:cover;display:block}
.hk span{position:absolute;left:0;right:0;bottom:0;height:56px;display:flex;align-items:center;justify-content:center;background:#111;color:#fff;font-family:IN;font-size:32px;white-space:nowrap}
.hk svg{height:212px}
.cap{position:absolute;left:0;top:1536px;width:1080px;text-align:center;font-family:BX;font-size:72px;line-height:1;color:#fff;white-space:nowrap}
.cap span{-webkit-text-stroke:7px rgba(0,0,0,.85);paint-order:stroke fill;text-shadow:3px 5px 6px rgba(0,0,0,.75)}
</style><div id="root" data-composition-id="overlay" data-width="1080" data-height="1920" data-layout-allow-overlap>
'''+'\n'.join(el)+'''
</div><script>(function(){var tl=gsap.timeline({paused:true});
'''+'\n'.join(tw)+f'''
tl.set({{}},{{}},{END:.3f});window.__timelines["overlay"]=tl;}})();</script></template>''')
z=[];au=''
open('index.html','w').write(f'''<!doctype html><html lang="fr"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920">
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:1080px;height:1920px;overflow:hidden;background:#000}}#root{{position:relative;width:1080px;height:1920px;overflow:hidden}}#zw{{position:absolute;inset:0;transform-origin:698px 900px}}#cam{{position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:cover}}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{f(END)}" data-width="1080" data-height="1920" data-fps="30">
<div id="zw" data-layout-allow-overflow><video id="cam" class="clip" src="assets/facecam.mp4" data-start="0" data-duration="{f(END)}" data-track-index="0" data-has-audio="true" data-volume="1"></video></div>
<div id="ov" data-composition-id="overlay" data-composition-src="compositions/overlay.html" data-start="0" data-duration="{f(END)}" data-track-index="1" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index:2"></div>
<audio id="music" class="clip" src="assets/music/bed.mp3" data-start="0" data-duration="{f(END)}" data-track-index="2" data-volume="0.08"></audio>
{au}</div>
<script>window.__timelines=window.__timelines||{{}};var tl=gsap.timeline({{paused:true}});
{chr(10).join(z)}
window.__timelines["main"]=tl;</script></body></html>''')
print(END,len(caps))
