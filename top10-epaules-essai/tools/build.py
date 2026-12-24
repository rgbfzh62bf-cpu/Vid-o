import json,re,html
R=json.load(open('raw/recut.json')); G={r['base']:r for r in R}; END=R[-1]['end']
old=[(float(a),html.unescape(t)) for a,t in re.findall(r'class="clip cap" data-start="([\d.]+)"[^>]*>([^<]*)',open('raw/old_overlay.html').read())]
caps=[]
for r in R:
    o1=r['old']+r['end']-r['start']; c=[(t,x) for t,x in old if r['old']-.02<=t<o1-.1]
    for i,(t,x) in enumerate(c): caps.append([r['start'] if i==0 else r['start']+t-r['old'],x,r['base']])
for i,c in enumerate(caps): c.append(caps[i+1][0] if i+1<len(caps) else END)
at=lambda base,txt: next(c[0] for c in caps if c[2]==base and txt in c[1])
COL=['#27F127','#55EF25','#85F124','#B0F024','#DEF022','#F4DA28','#F4AA23','#F47C24','#F55024','#F62225']
NAME={10:'Tirage menton',9:'Élévations frontales',8:'Développé militaire',7:'Développé Arnold',6:'Face pull',5:'Latérales haltères',4:'Développé haltères',3:'Oiseau',2:'Développé machine',1:'Latérales poulie'}
HN={10:'Tirage menton',9:'Frontales',8:'Militaire'}
NXT={10:'n9',9:'n8',8:'l11b',7:'n6',6:'n5',5:'n4',4:'n3',3:'n2',2:'n1pre',1:None}
Y=lambda n:560+(n-1)*92
f=lambda x:f'{x:.3f}'
el=[];tw=[];sfx=[]
HK=G['n10']['start']
# accroche : 3 cartes barrées
hits=[.12,.42,.72]; x0=[60,390,720]; tx=[at('l11a','TROIS-LÀ')+.0+i*.2 for i in range(3)]
for i,n in enumerate((10,9,8)):
    el.append(f'<div id="h{n}" class="clip hk" data-start="0" data-duration="{f(HK)}" data-track-index="{60+i}" style="left:{x0[i]}px"><div class="in"><img src="assets/ex/e{n}_b.jpg"><span>{HN[n]}</span><svg viewBox="0 0 100 100" preserveAspectRatio="none"><path d="M8 8L92 92M92 8L8 92"/></svg></div></div>')
    if i: tw.append(f'tl.fromTo("#h{n} .in",{{y:60,opacity:0}},{{y:0,opacity:1,duration:.18,ease:"back.out(1.8)"}},{hits[i]-.12:.3f});')
    tw.append(f'tl.fromTo("#h{n} svg",{{scale:1.9,opacity:0}},{{scale:1,opacity:1,duration:.13,ease:"power3.in"}},{tx[i]:.3f});')
    sfx.append(('hit',tx[i]+.1))
el.append(f'<div id="t0" class="clip ttl big0" data-start="0" data-duration="{f(HK)}" data-track-index="50"><b>Tu fais encore<br>ces <i>3 exos</i> épaules ?</b></div>')
el.append(f'<div id="t1" class="clip ttl" data-start="{f(HK)}" data-duration="{f(END-HK)}" data-track-index="50"><b>Top 10 exercices épaules</b></div>')
lad=''.join(f'<div class="cell" style="top:{Y(i+1)}px;background:{COL[i]}">{i+1}</div><div class="slot" style="top:{Y(i+1)}px"></div>' for i in range(10))
el.append(f'<div id="lad" class="clip full" data-start="{f(HK)}" data-duration="{f(END-HK)}" data-track-index="51"><div class="lin">{lad}</div></div>')
tw.append(f'tl.fromTo("#lad .lin",{{x:-280}},{{x:0,duration:.3,ease:"power3.out"}},{HK:.3f});')
for n in range(10,0,-1):
    b=f'n{n}'; w=[c for c in caps if c[2]==b]; t0=w[0][0] if n==7 else w[1][0]
    t1=G[NXT[n]]['start'] if NXT[n] else END; c=COL[n-1]
    el.append(f'<div id="k{n}" class="clip card" data-start="{f(t0)}" data-duration="{f(t1-t0)}" data-track-index="{10+n%2}"><div class="in" style="border-color:{c}"><img src="assets/ex/e{n}_a.jpg"><img class="b" src="assets/ex/e{n}_b.jpg"><div class="lb"><em style="background:{c}">{n}</em>{NAME[n]}</div><svg viewBox="0 0 100 100" preserveAspectRatio="none"><path d="M12 8L88 92M88 8L12 92"/></svg></div></div>')
    tw.append(f'tl.fromTo("#k{n} .in",{{y:70,scale:.86,opacity:0}},{{y:0,scale:1,opacity:1,duration:.2,ease:"back.out(1.7)"}},{t0:.3f});')
    # mouvement départ / arrivée
    t=t0+.55; o=1
    while t<t1-.25: tw.append(f'tl.to("#k{n} .b",{{opacity:{o},duration:.14,ease:"none"}},{t:.3f});'); o=1-o; t+=.7
    sfx.append(('pop',t0))
    x={10:G['l4']['start'],9:at('l7','ZAPPE') if any(c[2]=='l7' and 'ZAPPE' in c[1] for c in caps) else G['l7']['start']}.get(n)
    if x: tw.append(f'tl.fromTo("#k{n} svg",{{scale:1.8,opacity:0}},{{scale:1,opacity:1,duration:.13,ease:"power3.in"}},{x:.3f});'); sfx.append(('hit',x+.1))
    if NXT[n]:
        el.append(f'<div id="s{n}" class="clip th" data-start="{f(t1)}" data-duration="{f(END-t1)}" data-track-index="{30+n}" style="top:{Y(n)}px"><img src="assets/ex/e{n}_b.jpg"></div>')
        tw.append(f'tl.fromTo("#s{n} img",{{scale:1.6,opacity:0}},{{scale:1,opacity:1,duration:.16,ease:"power2.out"}},{t1:.3f});')
for i,(s,t,b,e) in enumerate(caps):
    m=re.fullmatch(r'n(\d+)',b); st=f' style="color:{COL[int(m[1])-1]}"' if m else ''
    el.append(f'<div id="c{i}" class="clip cap" data-start="{f(s)}" data-duration="{f(e-s)}" data-track-index="{3+i%2}"><span{st}>{html.escape(t)}</span></div>')
open('compositions/overlay.html','w').write('''<template><style>
@font-face{font-family:BI;src:url("assets/fonts/barlow-700i.woff2") format("woff2")}
@font-face{font-family:MO;src:url("assets/fonts/montserrat-latin-900-normal.woff2") format("woff2")}
#root{position:absolute;inset:0;overflow:hidden}
.full{position:absolute;inset:0}
.ttl{position:absolute;left:60px;top:352px;width:960px;text-align:center;font-family:MO;font-size:54px;line-height:1.1;color:#fff;text-shadow:0 3px 14px rgba(0,0,0,.75),0 0 4px rgba(0,0,0,.6)}
.ttl b{font-weight:900;-webkit-text-stroke:8px rgba(0,0,0,.85);paint-order:stroke fill}.ttl i{font-style:normal;color:#ff3b3b}
.big0{top:300px;font-size:84px}
.cell{position:absolute;left:44px;width:76px;height:84px;border-radius:14px;display:flex;align-items:center;justify-content:center;font-family:BI;font-size:50px;color:#111}
.slot,.th{position:absolute;left:128px;width:112px;height:84px;border-radius:12px;overflow:hidden}
.slot{background:rgba(20,20,20,.38);box-shadow:inset 0 0 0 2px rgba(255,255,255,.22)}
.th img{width:112px;height:84px;display:block}
.card{position:absolute;left:480px;top:1196px;width:428px;height:321px}
.card .in{position:absolute;inset:0;border:7px solid #fff;border-radius:26px;overflow:hidden;background:#111;box-shadow:0 14px 40px rgba(0,0,0,.45)}
.card img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}.card .b{opacity:0}
.lb{position:absolute;left:0;right:0;bottom:0;padding:34px 14px 10px 14px;background:linear-gradient(transparent,rgba(0,0,0,.85));font-family:MO;font-size:29px;color:#fff;display:flex;align-items:center;gap:12px;white-space:nowrap}
.lb em{font-family:BI;font-style:normal;font-size:38px;color:#111;border-radius:10px;min-width:52px;height:50px;padding:0 8px;display:flex;align-items:center;justify-content:center}
.card svg,.hk svg{position:absolute;inset:0;width:100%;height:100%;opacity:0}
svg path{stroke:#ff2a2a;stroke-width:9;stroke-linecap:round;fill:none}
.hk{position:absolute;top:1236px;width:300px;height:276px}
.hk .in{position:absolute;inset:0;border:5px solid #fff;border-radius:22px;overflow:hidden;background:#111;box-shadow:0 12px 34px rgba(0,0,0,.45)}
.hk img{width:100%;height:212px;object-fit:cover;display:block}
.hk span{position:absolute;left:0;right:0;bottom:0;height:62px;display:flex;align-items:center;justify-content:center;background:#111;color:#fff;font-family:MO;font-size:29px;white-space:nowrap}
.hk svg{height:212px}
.cap{position:absolute;left:0;top:1530px;width:1080px;text-align:center;font-family:BI;font-size:78px;line-height:1;color:#fff;white-space:nowrap}
.cap span{-webkit-text-stroke:12px #000;paint-order:stroke fill;text-shadow:0 5px 10px rgba(0,0,0,.6)}
</style><div id="root" data-composition-id="overlay" data-width="1080" data-height="1920" data-layout-allow-overlap>
'''+'\n'.join(el)+'''
</div><script>(function(){var tl=gsap.timeline({paused:true});
'''+'\n'.join(tw)+f'''
tl.set({{}},{{}},{END:.3f});window.__timelines["overlay"]=tl;}})();</script></template>''')
# zoom avant seulement, par exercice
z=[];groups=[('l11a','l11a')]+[(f'n{n}',None) for n in range(10,0,-1)]
idx=[i for i,r in enumerate(R) if r['base'] in {g[0] for g in groups}|{'l11b','n1pre'}]
for a,i in enumerate(idx):
    s=R[i]['start']; e=R[idx[a+1]]['start'] if a+1<len(idx) else END
    k=1.115 if a%2 else 1.095
    if i==0: k=1.13
    z.append(f'tl.fromTo("#zw",{{scale:{k},x:34,y:-84}},{{scale:{k+.045:.3f},x:34,y:-84,duration:{e-s-.034:.3f},ease:"none",immediateRender:{"true" if i==0 else "false"}}},{s:.3f});')
au=''.join(f'<audio id="fx{i}" class="clip" src="assets/sfx/{k}.wav" data-start="{f(t)}" data-duration="0.3" data-track-index="{80+i%3}" data-volume="{.35 if k=="hit" else .22}"></audio>\n' for i,(k,t) in enumerate(sfx))
open('index.html','w').write(f'''<!doctype html><html lang="fr"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920">
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:1080px;height:1920px;overflow:hidden;background:#000}}#root{{position:relative;width:1080px;height:1920px;overflow:hidden}}#zw{{position:absolute;inset:0;transform-origin:698px 900px}}#cam{{position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:cover}}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{f(END)}" data-width="1080" data-height="1920" data-fps="30">
<div id="zw" data-layout-allow-overflow><video id="cam" class="clip" src="assets/facecam.mp4" data-start="0" data-duration="{f(END)}" data-track-index="0" data-has-audio="true" data-volume="1"></video></div>
<div id="ov" data-composition-id="overlay" data-composition-src="compositions/overlay.html" data-start="0" data-duration="{f(END)}" data-track-index="1" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index:2"></div>
<audio id="music" class="clip" src="assets/music/beat.mp3" data-start="0" data-duration="{f(END)}" data-track-index="2" data-volume="0.09"></audio>
{au}</div>
<script>window.__timelines=window.__timelines||{{}};var tl=gsap.timeline({{paused:true}});
{chr(10).join(z)}
window.__timelines["main"]=tl;</script></body></html>''')
print(END,len(caps)); print(caps[:8]); print([(k,round(t,2)) for k,t in sfx])
