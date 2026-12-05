# raw/fc.json (mots du montage) -> compositions/overlay.html + index.html
import json, re, html
B='/home/user/Vid-o/top10-gras/'
D=137.6
T=json.load(open(B+'raw/fc.json'))
FIX={'tés':'thés','écriz':'écris','Vis':'Vise','packs':'pas','marché':'Marcher','fin':'faim'}
W=[]
for si,s in enumerate(T):
    ws=[[w[0],w[1],w[2].strip()] for w in s['w'] if w[2].strip()]
    if si==32 and ws and ws[0][2]=='Le': ws=ws[1:]
    if len(ws)==1 and re.fullmatch(r'\d+\.?',ws[0][2]):    # whisper a mangé « Numéro »
        ws=[[ws[0][0]-0.45,ws[0][0]-0.05,'Numéro'],[ws[0][0],ws[0][1]+0.2,ws[0][2].rstrip('.')]]
    for w in ws:
        t=w[2]; core=t.strip('.,!?'); 
        if core in FIX: t=t.replace(core,FIX[core])
        if W and (t.startswith('-') or t.startswith("'")) : W[-1][1]=w[1]; W[-1][2]+=t
        else: W.append([w[0],w[1],t])
G=[];cur=[]
for w in W:
    if cur and (len(' '.join(x[2] for x in cur+[w]))>18 or len(cur)>=4): G.append(cur); cur=[]
    cur.append(w)
    if w[2][-1] in '.,!?:': G.append(cur); cur=[]
if cur: G.append(cur)
caps=[]
for i,g in enumerate(G):
    s=g[0][0]; e=G[i+1][0][0] if i+1<len(G) else D
    e=min(e,g[-1][1]+0.6); txt=' '.join(x[2] for x in g).upper().rstrip(',')
    caps.append((round(s,3),round(max(e-s,0.1),3),txt))
# rangs : (apparition, envol)
RK={10:(3.35,10.49),9:(10.65,17.03),8:(16.95,23.69),7:(28.3,37.15),6:(37.55,45.85),5:(56.4,65.99),4:(66.1,74.43),3:(93.3,103.15),2:(103.2,112.25),1:(126.4,129.77)}
IMG={k:f'assets/cards/c{k}.'+('svg' if k in (7,2,1) else 'png') for k in RK}
COL=['#2BFF2B','#5CFF2E','#8CFA2E','#B8F52F','#E0F230','#F2E030','#F2B530','#F28A2E','#EE5A2C','#E8182A']
TOP=lambda k:500+(k-1)*84
cells=''.join(f'<div class="cell abs" style="top:{TOP(k)}px;background:{COL[k-1]}">{k}</div><div class="slot abs" style="top:{TOP(k)}px"></div>' for k in range(1,11))
cards='';thumbs='';js=''
for k,(a,f) in RK.items():
    cards+=f'<div id="card{k}" class="clip abs cardHost" data-start="{a}" data-duration="{round(f+0.42-a,3)}" data-track-index="3"><div class="card" id="cc{k}"><img src="{IMG[k]}"></div></div>\n'
    thumbs+=f'<div id="th{k}" class="clip abs thumb" style="top:{TOP(k)}px" data-start="{round(f+0.4,3)}" data-duration="{round(D-f-0.4,3)}" data-track-index="2"><div class="tin"><img src="{IMG[k]}"></div></div>\n'
    dy=TOP(k)+37-1255
    js+=f'tl.fromTo("#cc{k}",{{scale:.5,opacity:0}},{{scale:1,opacity:1,duration:.25,ease:"back.out(1.7)"}},{a});'
    js+=f'tl.to("#cc{k}",{{x:-433,y:{dy},scale:.224,duration:.4,ease:"power2.inOut"}},{f});\n'
capd=''.join(f'<div id="k{i}" class="clip abs cap" data-start="{s}" data-duration="{d}" data-track-index="4">{html.escape(t)}</div>\n' for i,(s,d,t) in enumerate(caps))
END=129.9
ov=f'''<template>
<style>
#overlay{{position:absolute;inset:0;overflow:hidden;color:#fff}}
#overlay .abs{{position:absolute}}
#title{{left:0;top:300px;width:1080px;text-align:center;font-family:"Inter",sans-serif;font-weight:700;font-size:54px;text-shadow:0 2px 6px rgba(0,0,0,.7),0 0 18px rgba(0,0,0,.55)}}
#shade{{left:0;top:0;width:1080px;height:560px;background:linear-gradient(to bottom,rgba(0,0,0,.45),rgba(0,0,0,.25) 60%,rgba(0,0,0,0))}}
#title svg{{vertical-align:-6px;margin-left:10px}}
.cell{{left:8px;width:214px;height:74px;border-radius:10px;border:2px solid rgba(0,0,0,.35);display:flex;align-items:center;justify-content:center;font-family:"Inter",sans-serif;font-weight:900;font-style:italic;font-size:40px;color:#111}}
.slot{{left:232px;width:230px;height:74px;border-radius:8px;background:rgba(40,40,40,.42)}}
.thumb{{left:232px;width:230px;height:74px;display:flex;align-items:center;justify-content:center}}
.tin{{width:99px;height:74px;background:#fff;border-radius:4px;overflow:hidden;display:flex}}
.tin img,.card img{{width:100%;height:100%;object-fit:contain}}
.cardHost{{left:560px;top:1090px;width:440px;height:330px}}
.card{{width:440px;height:330px;background:#fff;border-radius:14px;padding:8px;box-shadow:0 10px 30px rgba(0,0,0,.35);display:flex}}
.cap{{left:40px;top:1450px;width:1000px;text-align:center;font-family:"Montserrat",sans-serif;font-weight:900;font-style:italic;font-size:66px;line-height:1.05;-webkit-text-stroke:3px #000;paint-order:stroke fill;text-shadow:0 4px 10px rgba(0,0,0,.6)}}
#handle{{left:0;top:1580px;width:1080px;text-align:center}}
#handle span{{display:inline-block;font-family:"Montserrat",sans-serif;font-weight:800;font-size:44px;padding:12px 30px;border-radius:40px;background:rgba(0,0,0,.6);opacity:0}}
</style>
<div id="overlay" data-composition-id="overlay" data-width="1080" data-height="1920" data-layout-allow-overlap>
<div id="shade" class="abs"></div>
<div id="title" class="abs">Top 10 pour perdre du gras<svg width="52" height="44" viewBox="0 0 52 44"><rect x="1" y="1" width="50" height="42" rx="8" fill="#fff"/><path d="M8 10 L20 22 L28 16 L44 34" fill="none" stroke="#E8182A" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/><path d="M36 34 H44 V26" fill="none" stroke="#E8182A" stroke-width="5" stroke-linecap="round"/></svg></div>
{cells}
{thumbs}{cards}{capd}
<div id="handleHost" class="clip abs" data-start="{END}" data-duration="{round(D-END,3)}" data-track-index="5" style="left:0;top:0;width:1080px;height:1920px"><div id="handle" class="abs"><span id="hs">@alexisblq_coaching</span></div></div>
</div>
<script>
const tl=gsap.timeline({{paused:true}});
{js}tl.to("#hs",{{opacity:1,y:-10,duration:.35,ease:"power2.out"}},{END});
tl.set({{}},{{}},{D});
window.__timelines["overlay"]=tl;
</script>
</template>
'''
open(B+'compositions/overlay.html','w').write(ov)
idx=f'''<!doctype html>
<html lang="fr"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:1080px;height:1920px;overflow:hidden;background:#000}}#root{{position:relative;width:100%;height:100%}}#cam{{position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:cover}}</style></head>
<body><div id="root" data-composition-id="main" data-start="0" data-duration="{D}" data-width="1080" data-height="1920">
<video id="cam" class="clip" src="assets/facecam.mp4" data-start="0" data-duration="{D}" data-track-index="0" data-has-audio="true" data-volume="1"></video>
<div id="ov" data-composition-id="overlay" data-composition-src="compositions/overlay.html" data-start="0" data-duration="{D}" data-track-index="1" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index:2"></div>
</div><script>window.__timelines["main"]=gsap.timeline({{paused:true}});</script></body></html>
'''
open(B+'index.html','w').write(idx)
print(len(caps),'groupes de sous-titres')
for s,d,t in caps[:12]+caps[60:70]: print(s,t)
