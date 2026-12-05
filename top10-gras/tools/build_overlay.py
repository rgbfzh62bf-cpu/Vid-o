# raw/fc.json (mots du montage) -> compositions/overlay.html + index.html
import json, re, html
B='/home/user/Vid-o/top10-gras/'
import subprocess
D=None   # fixé après lecture du plan
T=json.load(open(B+'raw/fc.json'))
FIX={'tés':'thés','tédétox':'thés détox','tédés':'thés','tox':'détox','écrits':'écris','quotidiens':'quotidien',"l'églucide":'les glucides','écriz':'écris','Vis':'Vise','packs':'pas','marché':'Marcher','fin':'faim','2g':'2 grammes','kg':'kilo'}
SEQ=[(["l'églucide"],['les','glucides']),(['Pour','ton','sang','lui,'],['Pourtant,','sans','lui,']),(['toujours','protège'],['toujours.','Elle','protège'])]
# texte exact dit (raw/said.json) calé sur les temps whisper du groupe de plans
P=json.load(open(B+'plan.json')); SAID=json.load(open(B+'raw/said.json'))
D=round(P[-1]['f1'],3)
def F(u):   # temps monté (avant vitesse) -> temps final (vitesse 'sp' par plan)
    for p in P:
        if u<p['end']+1e-6: return p['f0']+(max(u,p['start'])-p['start'])/p['sp']
    return P[-1]['f1']
def s2u(t):  # temps rush -> temps monté
    for p in P:
        if t<=p['src_out']: return p['start']+max(0,t-p['src_in'])
    return P[-1]['end']
def u2s(u):   # frontière exacte : appartient au plan qui commence
    for p in P:
        if u<p['end']-1e-6: return p['src_in']+max(0,u-p['start'])
    return P[-1]['src_out']
SPAN={}
for p in P:
    g=re.match(r'p\d+[a-z]?',p['id']).group(0); s,e=SPAN.get(g,(1e9,0)); SPAN[g]=(min(s,p['start']),max(e,p['end']))
WW=[w for s in T for w in s['w'] if w[2].strip()]
import os,wave,numpy as np
WS=json.load(open(B+'raw/words_src.json'))   # mots horodatés (temps rush), transcription courte par phrase
_w=wave.open(B+'raw/a.wav'); _a=np.frombuffer(_w.readframes(_w.getnframes()),np.int16).astype(np.float32)/32768
_e=20*np.log10(np.sqrt(np.convolve(_a**2,np.ones(160)/160,'same')[::160])+1e-9); _th=np.percentile(_e,10)+8
def vonset(u):   # début de phrase : 1re image de VOIX franche (pas le souffle), puis on recule jusqu'au début de l'attaque
    t=u2s(u)
    for i in range(int((t-0.05)*100),int((t+0.6)*100)):
        if _e[i]>=_th+17:
            while _e[i-1]>=_th+6: i-=1
            return u+(i/100-t)
    return u
def onset(u,hi=0.25):   # début réel du son du mot (énergie du rush), à -0,1/+0,25 s des temps whisper
    t=u2s(u)
    for i in range(int((t-0.1)*100),int((t+hi)*100)):
        if _e[i]>=_th and (_e[i-3:i]<_th).all(): return u+(i/100-t)
    return u
W=[]
for g,(gs,ge) in SPAN.items():
    said=SAID[g].split(); ws=[w for w in WW if gs-0.05<=(w[0]+w[1])/2<=ge+0.05]
    if g in WS: ws=[[s2u(w[0]),s2u(w[1]),w[2]] for w in WS[g]]
    if not ws:
        print('vide',g); ws=[[gs,ge,'']]
    import difflib,unicodedata
    nz=lambda t:''.join(c for c in unicodedata.normalize('NFD',t.lower()) if c.isalnum())
    sm=difflib.SequenceMatcher(None,[nz(w[2]) for w in ws],[nz(t) for t in said],autojunk=False)
    tm=[None]*len(said)
    for op,i1,i2,j1,j2 in sm.get_opcodes():
        if op=='equal':
            for d in range(i2-i1): tm[j1+d]=(ws[i1+d][0],ws[i1+d][1])
        else:   # bloc non aligné : répartir le temps whisper du bloc par longueur
            s0=ws[i1][0] if i1<len(ws) else ws[-1][1]; e0=ws[i2-1][1] if i2>i1 else s0
            L=sum(len(said[j])+1 for j in range(j1,j2)) or 1; c=0
            for j in range(j1,j2): tm[j]=(s0+(e0-s0)*c/L,s0+(e0-s0)*(c+len(said[j]))/L); c+=len(said[j])+1
    tm[0]=(vonset(tm[0][0]),tm[0][1])   # 1er mot de phrase : whisper le colle au début du clip -> vrai début du son
    W+=[[a,b,t,j==0] for j,((a,b),t) in enumerate(zip(tm,said))]   # j==0 : 1er mot de phrase (déjà calé sur la voix)
for i in range(len(W)-1,0,-1):
    if W[i-1][2]=='Numéro' and re.fullmatch(r'\d+\.?,?',W[i][2]): W[i-1][1]=W[i][1]; W[i-1][2]='N°'+W[i][2].rstrip('.'); del W[i]
for i in range(1,len(W)):   # ordre du texte dit conservé, temps croissants
    if W[i][0]<=W[i-1][0]: W[i][0]=W[i-1][0]+0.02
WU=[[a if f else onset(a),b,t] for a,b,t,f in W]
W=[[F(a),F(b),t] for a,b,t in WU]
# sous-titres : phrase (jusqu'à la ponctuation) coupée en blocs ≤20 car., le moins de blocs possible, équilibrés (pas de mot orphelin)
PH=[];cur=[]
for w in W:
    cur.append(w)
    if w[2][-1] in '.,!?:': PH.append(cur); cur=[]
if cur: PH.append(cur)
def split(ph):
    n=len(ph); L=lambda i,j:len(' '.join(x[2] for x in ph[i:j]))
    best={n:(0,0,None)}
    for i in range(n-1,-1,-1):
        c=[]
        for j in range(i+1,n+1):
            if j>i+1 and (L(i,j)>22 or j-i>4): break
            k,m,_=best[j]; c.append((k+1,m+L(i,j)**2,j))   # moins de blocs, puis blocs les plus égaux
        best[i]=min(c)
    out=[];i=0
    while i<n: j=best[i][2]; out.append(ph[i:j]); i=j
    return out
G=[g for ph in PH for g in split(ph)]
M=[]   # bloc trop bref (<0,35 s) : fusion avec le suivant de la même phrase si ≤22 car.
for g in G:
    if M and M[-1][-1][2][-1] not in '.,!?:' and g[0][0]-M[-1][0][0]<0.35 and len(' '.join(x[2] for x in M[-1]+g))<=22: M[-1]=M[-1]+g
    else: M.append(g)
G=M
caps=[]
for i,g in enumerate(G):
    s=g[0][0]; e=G[i+1][0][0] if i+1<len(G) else D
    e=min(e,g[-1][1]+0.6); txt=' '.join(x[2] for x in g).upper().rstrip(',')
    caps.append((round(s,3),round(max(e-s,0.1),3),txt))
# rangs : (apparition, envol)
RK={}
RG={10:('p02','p04'),9:('p05','p07'),8:('p08','p09'),7:('p11','p12c'),6:('p13','p14b'),5:('p17','p18b'),4:('p19','p20b'),3:('p24','p26'),2:('p27','p29'),1:('p33','p33')}
for k,(g0,g1) in RG.items():
    gs,ge=SPAN[g0]; a=next(w[0] for w in WU if w[0]>=gs-0.05 and not w[2].startswith('N°'))
    RK[k]=(a,SPAN[g1][1]+(0.15 if k==1 else 0))
print('RK',RK)
RK={k:(round(F(a),3),round(F(f),3)) for k,(a,f) in RK.items()}
IMG={k:f'assets/cards_ref/c{k}.png' for k in RK}
COL=['#2BFF2B','#5CFF2E','#8CFA2E','#B8F52F','#E0F230','#F2E030','#F2B530','#F28A2E','#EE5A2C','#E8182A']
TOP=lambda k:528+(k-1)*82
cells=''.join(f'<div class="cell abs" style="top:{TOP(k)}px;background:{COL[k-1]}">{k}</div><div class="slot abs" style="top:{TOP(k)}px"></div>' for k in range(1,11))
cards='';thumbs='';js=''
for k,(a,f) in RK.items():
    cards+=f'<div id="card{k}" class="clip abs cardHost" data-start="{a}" data-duration="{round(f-a,3)}" data-track-index="3"><div class="card" id="cc{k}"><img src="{IMG[k]}"></div></div>\n'
    thumbs+=f'<div id="th{k}" class="clip abs thumb" style="top:{TOP(k)}px" data-start="{f}" data-duration="{round(D-f,3)}" data-track-index="2"><div class="tin"><img src="{IMG[k]}"></div></div>\n'
    dy=TOP(k)+37-1255

capd=''.join(f'<div id="k{i}" class="clip abs cap" data-start="{s}" data-duration="{d}" data-track-index="4">{html.escape(t)}</div>\n' for i,(s,d,t) in enumerate(caps))
END=round(F(SPAN['p34a'][0]),3)
ov=f'''<template>
<style>
#overlay{{position:absolute;inset:0;overflow:hidden;color:#fff}}
#overlay .abs{{position:absolute}}
#title{{left:0;top:300px;width:1080px;text-align:center;font-family:"Inter",sans-serif;font-weight:700;font-size:54px;text-shadow:0 2px 6px rgba(0,0,0,.7),0 0 18px rgba(0,0,0,.55)}}
#shade{{left:0;top:0;width:1080px;height:560px;background:linear-gradient(to bottom,rgba(0,0,0,.45),rgba(0,0,0,.25) 60%,rgba(0,0,0,0))}}
#title svg{{vertical-align:-6px;margin-left:10px}}
.cell{{left:8px;width:186px;height:74px;border-radius:10px;border:2px solid rgba(0,0,0,.35);display:flex;align-items:center;justify-content:center;font-family:"Inter",sans-serif;font-weight:900;font-style:italic;font-size:32px;color:#111}}
.slot{{left:202px;width:186px;height:74px;border-radius:8px;background:rgba(40,40,40,.42)}}
.thumb{{left:202px;width:186px;height:74px;display:flex;align-items:center;justify-content:center}}
.tin{{width:100px;height:70px;background:#fff;border-radius:4px;overflow:hidden;display:flex}}
.tin img,.card img{{width:100%;height:100%;object-fit:cover}}
.cardHost{{left:575px;top:1092px;width:420px;height:290px}}
.card{{width:420px;height:290px;background:#fff;border-radius:6px;padding:4px;box-shadow:0 10px 30px rgba(0,0,0,.35);display:flex}}
.cap{{left:40px;top:1392px;width:1000px;text-align:center;font-family:"Montserrat",sans-serif;font-weight:900;font-style:italic;font-size:58px;line-height:1.05;-webkit-text-stroke:2px #000;paint-order:stroke fill;text-shadow:0 4px 10px rgba(0,0,0,.6)}}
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
