# Génère hf/index.html (copie à l'identique de la réf « 4 variantes de tractions », calisthenicsbonhomme).
# usage: python3 -I tools/build.py ana/anchors.json [voix.wav]
# Coordonnées écrites en px ÉCRAN de la réf (888 de large) puis converties : reel 1080x1920 affiché « cover » 990x1760 rogné 51 px.
import json,sys
from PIL import Image
A=json.load(open(sys.argv[1])); VOICE=sys.argv[2] if len(sys.argv)>2 else None
def a(k): return A[k]
END=round(A['end'],3)
SC=0.9167
def X(x): return round((x+51)/SC)
def Y(y): return round(y/SC)
def L(v): return round(v/SC)
EL=[];TW=[];AU=[];N=[0]
def nid(p): N[0]+=1; return f"{p}{N[0]}"
def clip(html,s,e,z=2,style=""):
    i=nid("e")
    EL.append(f'<div id="{i}" class="clip" data-start="{round(s,3)}" data-duration="{round(max(e-s,0.04),3)}" data-track-index="{z}" style="position:absolute;z-index:{z};{style}"><div class="in" id="{i}i">{html}</div></div>')
    return i
def tw(x): TW.append(x)
LAST=[-9]
def sfx(name,t,vol=0.35):
    if t-LAST[0]<0.12: return
    LAST[0]=t; k=len(AU)
    AU.append(f'<audio id="sfx{k}" class="clip" data-start="{round(t,3)}" data-duration="1.2" data-track-index="{100+k%4}" data-volume="{vol}" src="assets/sfx/{name}.mp3"></audio>')
SZ={}
def size(n):
    if n not in SZ: SZ[n]=Image.open(f'hf/assets/p/{n}.png').size
    return SZ[n]
def pimg(n,s,e,left,top,w,z=3,cls="",fade=True):
    """dessin n, en px écran : left/top/largeur"""
    m=' style="width:100%;display:block;-webkit-mask-image:linear-gradient(#000 86%,transparent 99%)"' if fade else ' style="width:100%;display:block"'
    return clip(f'<img class="{cls}" src="assets/p/{n}.png"{m}>',s,e,z,f"left:{X(left)}px;top:{Y(top)}px;width:{L(w)}px;")
def fadein(i,s,d=0.3,frm=0): tw(f'tl.fromTo("#{i}i",{{opacity:{frm}}},{{opacity:1,duration:{d}}},{round(s,3)});')
def fadeout(i,s,d=0.25): tw(f'tl.to("#{i}i",{{opacity:0,duration:{d}}},{round(s,3)});')
def ghost(i,s,d=0.45):  # apparition « fantôme » gris clair -> plein (comme la réf)
    tw(f'tl.fromTo("#{i}i",{{opacity:0.35,filter:"brightness(1.6)"}},{{opacity:1,filter:"brightness(1)",duration:{d}}},{round(s,3)});')
def typed(i,s,d): tw(f'tl.fromTo("#{i}i",{{clipPath:"inset(0 100% 0 0)"}},{{clipPath:"inset(0 0% 0 0)",duration:{d},ease:"none"}},{round(s,3)});')
def bob(i,s,e,amp=-60,period=1.0,base=0):  # répétitions : monte/descend (valeurs absolues)
    t=s
    while t+period<=e+0.01:
        tw(f'tl.to("#{i}i",{{y:{base+amp},duration:{period/2},ease:"sine.inOut"}},{round(t,3)});tl.to("#{i}i",{{y:{base},duration:{period/2},ease:"sine.inOut"}},{round(t+period/2,3)});'); t+=period

def seq(names,s,e,left,top,w,z=3,start=0,fade=True):
    """pile de poses (même canevas) ; on montre une seule pose à la fois (stop-motion)"""
    m='-webkit-mask-image:linear-gradient(#000 86%,transparent 99%);' if fade else ''
    imgs=''.join(f'<img class="f{k}" src="assets/p/{n}.png" style="{"position:relative" if k==0 else "position:absolute;left:0;top:0"};width:100%;display:block;{m}opacity:{1 if k==start else 0}">' for k,n in enumerate(names))
    i=clip(f'<div style="position:relative">{imgs}</div>',s,e,z,f"left:{X(left)}px;top:{Y(top)}px;width:{L(w)}px;")
    SEQ[i]=[len(names),start]; return i
SEQ={}
def show(i,k,t):
    n,cur=SEQ[i]
    if k==cur: return
    tw(f'tl.set("#{i}i .f{cur}",{{opacity:0}},{round(t,3)});tl.set("#{i}i .f{k}",{{opacity:1}},{round(t,3)});'); SEQ[i][1]=k
def reps(i,s,e,period,first='up',step=0.1,hold_end=0.15):
    """aller-retour bas<->haut : chaque mouvement passe par toutes les poses (pas de step s)"""
    n=SEQ[i][0]; t=s; up=(first=='up')
    while t+step*(n-1)<=e-hold_end:
        rng=range(1,n) if up else range(n-2,-1,-1)
        for j,k in enumerate(rng): show(i,k,t+step*j)
        up=not up; t+=period
COL={'AUTRES':'#555555','DORSAUX':'#c8102e','BICEPS':'#1d5fb0','AVANT BRAS':'#1fa33a','TRAPÈZES':'#6e6e6e','BRACHIAUX':'#d9a400'}
def lab(pct,mus,t,e,cx,cy,path=None,size=46):
    """étiquette encadrée centrée (cx,cy) écran ; path = courbe pointillée (svg d en px écran)"""
    path_t=path
    if path and isinstance(path,tuple):
        tx,ty=path; up=ty<cy; sy=cy-8 if up else cy+L(size)*0.9+40
        q=[(X(cx),Y(sy)),(X(cx),Y(ty)),(X(tx),Y(ty))]
        path=f"M{q[0][0]} {q[0][1]} Q{q[1][0]} {q[1][1]} {q[2][0]} {q[2][1]}"
    if path:
        p=clip(f'<svg width="1080" height="1920" viewBox="0 0 1080 1920"><path d="{path}" fill="none" stroke="#111" stroke-width="7" stroke-dasharray="20 13" stroke-linecap="round"/></svg>',t-0.35,e,5,"left:0;top:0;")
        tw(f'tl.fromTo("#{p}i",{{opacity:0}},{{opacity:1,duration:0.3}},{round(t-0.35,3)});')
        if isinstance(path_t,tuple):
            g=clip(f'<div style="width:{L(110)}px;height:{L(110)}px;border-radius:50%;background:radial-gradient(circle,#ff2a2acc 0%,#e0101066 40%,transparent 70%)"></div>',t,e,4,f"left:{X(path_t[0])-L(55)}px;top:{Y(path_t[1])-L(55)}px;")
            tw(f'tl.fromTo("#{g}i",{{opacity:0,scale:0.4}},{{opacity:1,scale:1,duration:0.35}},{round(t,3)});')
    i=clip(f'<div class="lab" style="font-size:{L(size)}px"><b>{pct}%</b> <span style="color:{COL[mus]}">{mus}</span></div>',t,e,6,f"left:{X(cx)}px;top:{Y(cy)}px;")
    tw(f'tl.fromTo("#{i}i",{{scale:0.15,opacity:0}},{{scale:1,opacity:1,duration:0.28,ease:"back.out(1.7)"}},{round(t,3)});')
    sfx('pop',t,0.22); return i
def P(*pts):  # courbe pointillée : points écran -> path reel (quadratique)
    q=[(X(x),Y(y)) for x,y in pts]
    if len(q)==2: return f"M{q[0][0]} {q[0][1]} L{q[1][0]} {q[1][1]}"
    return f"M{q[0][0]} {q[0][1]} Q{q[1][0]} {q[1][1]} {q[2][0]} {q[2][1]}"
def circ_num(n,s,e):
    i=clip(f'<div class="cnum">{n}</div>',s,e,7,f"left:{X(432)-L(133)}px;top:{Y(237)-L(133)}px;")
    tw(f'tl.fromTo("#{i}i",{{scale:0,opacity:0}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(1.6)"}},{round(s,3)});'); sfx('whoosh-short',s,0.4)
    tw(f'tl.to("#{i}i",{{opacity:0.25,duration:0.25}},{round(e-0.3,3)});')
    return i
def title2(l1,l2,s,t2,e):
    i=clip(f'<div class="ttl">{l1}</div>',s,e,7,f"left:0;width:1080px;top:{Y(452)}px;text-align:center;"); typed(i,s,0.3)
    j=clip(f'<div class="ttl">{l2}</div>',t2,e,7,f"left:0;width:1080px;top:{Y(560)}px;text-align:center;"); typed(j,t2,0.35)
    for k in (i,j): tw(f'tl.to("#{k}i",{{opacity:0.25,duration:0.25}},{round(e-0.3,3)});')
def zoomcirc(img,s,e,bx,by,bw,glows,cx=440,cy=300,d=420,rays=False,mus=(),extra=''):
    """cercle loupe (muscle en rouge). img vu dans le cercle à (bx,by,bw) px relatifs au cercle (écran)"""
    g=''.join(f'<div class="glow" style="left:{L(x)}px;top:{L(y)}px;width:{L(w)}px;height:{L(h)}px;transform:rotate({r}deg)"></div>' for x,y,w,h,r in glows)
    # muscle anatomique en gros plan (fibres), posé sur le muscle du perso
    g+=''.join(f'<img class="glow" src="assets/p/{m}.png" style="left:{L(x)}px;top:{L(y)}px;width:{L(w)}px;transform:rotate({r}deg)">' for m,x,y,w,r in mus)+extra
    html=f'<div class="zc" style="width:{L(d)}px;height:{L(d)}px"><img src="assets/p/{img}.png" style="position:absolute;left:{L(bx)}px;top:{L(by)}px;width:{L(bw)}px">{g}</div>'
    if rays:
        r=clip('<div class="rays"></div>',s,e,6,f"left:{X(cx)-700}px;top:{Y(cy)-700}px;width:1400px;height:1400px;")
        tw(f'tl.fromTo("#{r}i",{{opacity:0,rotation:0}},{{opacity:1,rotation:25,duration:{e-s},ease:"none"}},{round(s,3)});')
    i=clip(html,s,e,8,f"left:{X(cx)-L(d/2)}px;top:{Y(cy)-L(d/2)}px;")
    tw(f'tl.fromTo("#{i}i",{{scale:0}},{{scale:1,duration:0.5,ease:"power2.out"}},{round(s,3)});')
    tw(f'tl.fromTo("#{i}i .glow",{{opacity:0}},{{opacity:1,duration:0.1}},{round(s,3)});')
    sfx('sparkle',s+0.1,0.3); return i

# ================= 1. ACCROCHE (dos + dorsaux + X) =================
s=a('hook')
bh=seq(['a_back0','a_back1','a_back2','a_back3'],s,a('xmark')+0.3,-102,526,1113,3)
tw(f'tl.fromTo("#{bh}i",{{opacity:0}},{{opacity:1,duration:0.25}},{s});')
reps(bh,s+0.41,a('xmark'),0.75)
tw(f'tl.to("#{bh}i",{{y:{L(70)},duration:0.35,ease:"power2.inOut"}},{a("zoom")});')
# panneau haut : gros plan du dos (dorsaux)
pan=clip(f'<div class="panel"><img src="assets/p/backpan.png" style="position:absolute;left:0;top:0;width:{L(990)}px"><img class="glow" src="assets/p/backpan_red.png" style="position:absolute;left:0;top:0;width:{L(990)}px;opacity:0;--r:-25%;-webkit-mask-image:radial-gradient(circle at 50% 80%,#000 var(--r),transparent calc(var(--r) + 25%));mask-image:radial-gradient(circle at 50% 80%,#000 var(--r),transparent calc(var(--r) + 25%))"></div>',a('zoom')-0.35,a('classic'),4,"left:0;top:0;")
# réf : le panneau apparaît en fantôme clair puis fonce
tw(f'tl.fromTo("#{pan}i",{{opacity:0}},{{opacity:0.35,duration:0.2}},{round(a("zoom")-0.35,3)});')
tw(f'tl.to("#{pan}i",{{opacity:1,duration:0.3}},{round(a("zoom")-0.05,3)});'); sfx('whoosh-short',a('zoom'),0.4)
# rouge qui pousse depuis le bas-centre (réf)
tw(f'tl.set("#{pan}i .glow",{{opacity:1,"--r":"-25%"}},{round(a("glow")-0.55,3)});tl.to("#{pan}i .glow",{{"--r":"90%",duration:0.5,ease:"power1.in"}},{round(a("glow")-0.55,3)});')
sp=clip('<svg width="120" height="120" viewBox="-50 -50 100 100"><path d="M0,-50 C1.5,-4 4,-1.5 50,0 C4,1.5 1.5,4 0,50 C-1.5,4 -4,1.5 -50,0 C-4,-1.5 -1.5,-4 0,-50Z" fill="#fff"/></svg>',a('glow')+0.05,a('glow')+0.7,5,"left:625px;top:520px;")
tw(f'tl.fromTo("#{sp}i",{{scale:0,rotation:-20}},{{scale:1,rotation:0,duration:0.25,ease:"back.out(2)"}},{round(a("glow")+0.05,3)});')
tw(f'tl.to("#{sp}i",{{scale:0,duration:0.3}},{round(a("glow")+0.4,3)});'); sfx('sparkle',a('glow'),0.3)
cr=pimg('cross',a('xmark')-0.05,a('classic'),-330,470,1300,5,fade=False)
tw(f'tl.fromTo("#{cr}i",{{y:1400}},{{y:0,duration:0.3,ease:"power3.out"}},{round(a("xmark")-0.05,3)});'); sfx('whoosh-short',a('xmark')-0.05,0.4)
dim=clip('<div style="width:1080px;height:1920px;background:rgba(60,60,60,.45)"></div>',a('xmark'),a('classic'),4,"left:0;top:0;")
fadein(dim,a('xmark'),0.2)
xm=clip('<svg width="520" height="520" viewBox="0 0 100 100"><g stroke="#ec1c24" stroke-width="20"><line x1="10" y1="10" x2="90" y2="90"/><line x1="90" y1="10" x2="10" y2="90"/></g></svg>',a('xmark'),a('classic'),8,f"left:{X(435)-260}px;top:{Y(420)-260}px;")
tw(f'tl.fromTo("#{xm}i",{{scale:1.8,opacity:0}},{{scale:1,opacity:1,duration:0.22,ease:"power3.out"}},{a("xmark")});'); sfx('error',a('xmark'),0.35)
for k in (pan,cr,dim,xm): fadeout(k,a('classic')-0.12,0.12)

# ================= 2. CLASSIQUE =================
s=a('classic'); e=a('tier')
cl=pimg('classic',s,e+0.5,-130,195,1150,3)
ghost(cl,s,0.5)
t=clip('<div class="it">CLASSIQUE</div>',a('title'),e,6,f"left:0;width:1080px;top:{Y(130)}px;text-align:center;"); typed(t,a('title'),0.45)
L1=lab(40,'DORSAUX',a('p1a'),e,680,1255,(640,896))
L2=lab(25,'BICEPS',a('p1b'),e,245,1000,(183,587))
L3=lab(15,'AVANT BRAS',a('p1c'),e,680,790,(781,366))
for k in (t,L1,L2,L3): fadeout(k,e-0.05,0.15)
# ================= 3. TIER LIST C B A S =================
# le perso classique rétrécit DANS le cercle C (réf)
tw(f'tl.to("#{cl}i",{{scale:0.312,x:{L(390)},y:{L(385)},transformOrigin:"0 0",duration:0.25,ease:"power2.inOut"}},{round(e-0.15,3)});')
fadeout(cl,e+0.1,0.06)
TIER=[('C','#4e8a4c','p/classic',a('tier'),a('tierB'),620,20),('B','#f4e07a','sil/comm_full',a('tierB'),a('tierA'),780,25),('A','#f2893f','sil/scap_side',a('tierA'),a('tierS'),780,25),('S','#d9473a','sil/back_up',a('tierS'),a('var'),1906,62)]
for k,(letter,col,img,ts,te,ih,it) in enumerate(TIER):
    html=f'<div class="tier"><div class="tc"><img src="assets/{img}.png" style="position:absolute;left:50%;top:{L(it)}px;height:{L(ih)}px;transform:translateX(-50%){' rotate(-16deg)' if letter=='S' else ''};transform-origin:50% 15%"></div><div class="tb" style="background:{col}">{letter}</div></div>'
    if letter=='C':
        i=clip(html,ts+0.08,te+0.6,5,f"left:{X(440)-L(310)}px;top:{Y(560)}px;")
        tw(f'tl.fromTo("#{i}i .tb",{{scale:0}},{{scale:1,duration:0.25,ease:"back.out(1.8)"}},{round(ts+0.08,3)});')
    else:
        i=clip(html,ts-0.05,te+0.42 if letter=='S' else te+0.6,5,f"left:{X(440)-L(310)}px;top:{Y(560)}px;")
        tw(f'tl.fromTo("#{i}i",{{y:{-L(1100)}}},{{y:0,duration:0.7,ease:"power1.out"}},{round(ts-0.05,3)});')
    if letter!='S': tw(f'tl.to("#{i}i",{{y:{L(1200)},duration:0.32,ease:"power3.in"}},{round(te-0.15,3)});')
    else:
        tw(f'tl.to("#{i}i .tb",{{opacity:0.45,duration:0.25}},{round(a("var")-0.25,3)});')
        tw(f'tl.to("#{i}i .tb",{{opacity:0,duration:0.12}},{round(te,3)});')
        # le cercle S devient le 1er cercle de la pile (réf)
        tw(f'tl.to("#{i}i",{{scale:0.677,y:{-L(30)},transformOrigin:"{L(310)}px {L(310)}px",duration:0.35,ease:"power2.inOut"}},{round(te+0.05,3)});')
    sfx('whoosh-short',ts,0.3)
pan2=clip(f'<div class="panel" style="height:{L(620)}px"><img src="assets/p/backpan.png" style="position:absolute;left:0;top:0;width:{L(990)}px"><img class="glow" src="assets/p/backpan_red.png" style="position:absolute;left:0;top:0;width:{L(990)}px;opacity:0;--r:-25%;-webkit-mask-image:radial-gradient(circle at 50% 80%,#000 var(--r),transparent calc(var(--r) + 25%));mask-image:radial-gradient(circle at 50% 80%,#000 var(--r),transparent calc(var(--r) + 25%))"></div>',a('tierback'),a('var')+0.1,4,"left:0;top:0;")
# réf : fantôme clair -> fonce -> rouge qui pousse -> repâlit
tb=a('tierback')
tw(f'tl.fromTo("#{pan2}i",{{opacity:0}},{{opacity:0.35,duration:0.15}},{tb});tl.to("#{pan2}i",{{opacity:1,duration:0.25}},{round(tb+0.2,3)});')
tw(f'tl.set("#{pan2}i .glow",{{opacity:1,"--r":"-25%"}},{round(tb+0.5,3)});tl.to("#{pan2}i .glow",{{"--r":"90%",duration:0.45,ease:"power1.in"}},{round(tb+0.5,3)});')
tw(f'tl.to("#{pan2}i",{{opacity:0.35,duration:0.25}},{round(a("var")-0.2,3)});')
fadeout(pan2,a('var')+0.1,0.15)
sp2=clip('<svg width="120" height="120" viewBox="-50 -50 100 100"><path d="M0,-50 C1.5,-4 4,-1.5 50,0 C4,1.5 1.5,4 0,50 C-1.5,4 -4,1.5 -50,0 C-4,-1.5 -1.5,-4 0,-50Z" fill="#fff"/></svg>',tb+1.15,tb+1.75,5,"left:625px;top:355px;")
tw(f'tl.fromTo("#{sp2}i",{{scale:0,rotation:-20}},{{scale:1,rotation:0,duration:0.25,ease:"back.out(2)"}},{round(tb+1.15,3)});tl.to("#{sp2}i",{{scale:0,duration:0.3}},{round(tb+1.45,3)});')

# ================= 4. 4 VARIANTES =================
s=a('var'); e=a('n1')
n=clip('<div class="big4">4</div>',s+0.35,e,7,f"left:0;width:1080px;top:{Y(70)}px;text-align:center;")
tw(f'tl.fromTo("#{n}i",{{y:-500}},{{y:0,duration:0.3,ease:"power3.out"}},{s+0.35});'); sfx('whoosh-short',s,0.4)
t1=clip('<div class="ttl" style="font-size:%dpx">VARIANTES</div>'%L(98),a('var_t')-0.3,e,7,f"left:0;width:1080px;top:{Y(300)}px;text-align:center;"); typed(t1,a('var_t')-0.3,0.35)
t2=clip('<div class="ttl" style="font-size:%dpx">TRACTIONS</div>'%L(98),a('var_t')+0.15,e,7,f"left:0;width:1080px;top:{Y(420)}px;text-align:center;"); typed(t2,a('var_t')+0.15,0.35)
for k,img in enumerate(['back_up','scap_side','comm_full','classic'][::-1]):
    cy=[840,1048,1240,1420][3-k]
    i=clip(f'<div class="tc" style="width:{L(420)}px;height:{L(420)}px"><img src="assets/sil/{img}.png" style="position:absolute;left:50%;top:{L(43 if img=='back_up' else -60)}px;height:{L(1291 if img=='back_up' else 950)}px;transform:translateX(-50%){' rotate(-16deg)' if img=='back_up' else ''};transform-origin:50% 15%"></div>',s+0.4 if img=='back_up' else s+0.1+0.1*(3-k),e,5+(3-k),f"left:{X(440)-L(210)}px;top:{Y(cy)-L(210)}px;")
    if img!='back_up': tw(f'tl.fromTo("#{i}i",{{y:1500}},{{y:0,duration:0.4,ease:"power3.out"}},{round(s+0.1+0.1*(3-k),3)});')

# ================= 5. VARIANTES =================
def labs_of(e,spec):
    return [lab(p,m,a(k),e,cx,cy,path) for p,m,k,cx,cy,path in spec]
def intro(num,l1,l2,key,close,close_pos,full_key,period=0.8,first='up',start=0,delay=0.6,t2=0.7):
    s=a(key); e=a(full_key)
    circ_num(num,s,e); title2(l1,l2,s+0.2,s+t2,e)
    c=seq(close,s,e+0.1,*close_pos,3,start=start); reps(c,s+delay,e,period,first)
    ghost(c,s,0.3); fadeout(c,e-0.12,0.2)

# ---- 1. SUPINATION ----
intro(1,'TRACTIONS','SUPINATION','n1',['a_sup0','a_sup1','a_sup2'],(-226,383,1337),'n1_full',period=0.65,start=2,first='down',delay=0.25)
s=a('n1_full'); e=a('reps')
f=seq(['sup_full','a_supfull_up'],s,a('v1_end'),-10,360,910,3); ghost(f,s,0.35)
labs_of(e,[(35,'DORSAUX','p2a',626,1170,(517,1008)),(40,'BICEPS','p2b',190,950,(316,816)),(15,'TRAPÈZES','p2c',545,240,(462,912))])
# reps + téléphone
tw(f'tl.to("#{f}i",{{y:{L(-284)},scale:0.9,duration:0.3}},{e});')
show(f,1,e+0.15)
rp=clip('<div class="reps"><span class="rn">12</span><span class="rr">reps</span></div>',e,a('v1_end'),9,f"left:{X(60)}px;top:{Y(40)}px;")
tw(f'tl.fromTo("#{rp}i",{{y:-400}},{{y:0,duration:0.3,ease:"power3.out"}},{e});')
nums=[12,13,14,15]; tsp=(a('reps15')-e)/3
for k,v in enumerate(nums[1:]): tw(f'tl.set("#{rp}i .rn",{{textContent:"{v}"}},{round(e+tsp*(k+1)-0.4,3)});'); sfx('click-soft',e+tsp*(k+1)-0.4,0.35)
HW=1593; SCR=(0.380,0.220,0.270,0.445)  # mains FLUX : écran (x,y,l,h) en fraction de l'image
fig=lambda c:f'<svg viewBox="0 0 20 30" width="{L(26)}"><circle cx="10" cy="4" r="3" fill="{c}"/><path d="M10 8 V19 M4 1 L10 9 L16 1 M10 19 L6 29 M10 19 L14 29" stroke="{c}" stroke-width="3" fill="none"/></svg>'
ticks=''.join(f'<i style="left:{k*5}%;height:{"60%" if k%5==0 else "35%"}"></i>' for k in range(21))
ranks=[('Bois','#a4693c'),('Bronze','#c07a4a'),('Argent','#a9b0b8'),('Or','#e0b23a'),('Platine','#4fd6c0'),('Diamant','#8f7be0'),('Champion','#c070d8'),('Titan','#d0384a')]
shield=lambda c,w:f'<svg viewBox="0 0 120 100" width="{w}"><path d="M8 30 L30 22 L26 52 Z M112 30 L90 22 L94 52 Z" fill="{c}" opacity=".75"/><path d="M60 6 L94 18 L91 58 Q86 80 60 94 Q34 80 29 58 L26 18 Z" fill="{c}" stroke="#e9fffb" stroke-width="4"/><circle cx="60" cy="48" r="17" fill="#e9fffb" opacity=".9"/><path d="M60 35 L64 45 L75 45 L66 52 L69 62 L60 56 L51 62 L54 52 L45 45 L56 45 Z" fill="{c}"/></svg>'
rk=lambda rs:''.join(f'<div class="rk">{shield(c,L(34))}<span>{n}</span></div>' for n,c in rs)
ph=clip(f"""<div class="ph" style="width:{L(HW)}px">
<div class="pscr" style="left:{SCR[0]*100}%;top:{SCR[1]*100}%;width:{SCR[2]*100}%;height:{SCR[3]*100}%">
<div class="ui1"><div class="carou"><span class="arl">&lt;</span><div class="ex sm">Pont<br>fessier<br>{fig('#e9a27a')}</div><div class="ex">Tractions en<br>supination<br>{fig('#5aa0ff')}</div><span class="arr">&gt;</span></div>
<div class="srch">&#9906; Rechercher un autre exercice...</div><div class="poids">+ Ajouter du poids supplémentaire</div>
<div class="rl">RÉPS</div><div class="cnt"><span class="pc">11</span> <small>réps</small></div><div class="rul">{ticks}<b></b></div><div class="lg">&#10023; Liftoff</div></div>
<div class="ui2"><div class="flash"></div><div class="pcard"><div class="pt">PLATINE I</div>{shield('#3fb8a5',L(150))}<div class="ps">Tractions en<br>supination</div><div class="pp">15 Réps</div></div>
<div class="rks">{rk(ranks[:5])}</div><div class="rks">{rk(ranks[5:])}</div><div class="lg">&#10023; Liftoff</div></div>
</div><img src="assets/p/hands.png" style="position:relative;width:100%;display:block"></div>""",e+0.1,a('v1_end'),8,f"left:{X(-375)}px;top:{Y(133)}px;")
tw(f'tl.fromTo("#{ph}i",{{y:1500,rotation:8}},{{y:0,rotation:4,duration:0.4,ease:"power3.out"}},{e+0.1});'); sfx('whoosh-short',e+0.1,0.4)
tw(f'tl.set("#{ph}i .pc",{{textContent:"15"}},{e+0.1});')
tw(f'tl.set("#{ph}i .ui1",{{opacity:0}},{a("badge")-1.6});tl.set("#{ph}i .pscr",{{background:"#000"}},{a("badge")-1.6});tl.set("#{ph}i .ui2",{{opacity:1}},{a("badge")-0.9});')
tw(f'tl.fromTo("#{ph}i .flash",{{opacity:1}},{{opacity:0,duration:0.9}},{a("badge")-0.9});tl.fromTo("#{ph}i .pcard",{{scale:0.85}},{{scale:1,duration:0.35,ease:"back.out(1.8)"}},{a("badge")-0.2});')
ic=clip('<div class="appic"><svg viewBox="0 0 100 100" width="70%"><g fill="#0d2a55"><path d="M22 30 L52 14 L64 34 L34 50 Z"/><path d="M48 52 L78 36 L86 52 L56 68 Z"/><rect x="40" y="62" width="14" height="22" rx="3" transform="rotate(-28 47 73)"/><circle cx="30" cy="70" r="7"/></g></svg></div>',a('icon'),a('v1_end'),9,f"left:{X(350)}px;top:{Y(1360)}px;")
tw(f'tl.fromTo("#{ic}i",{{scale:0,rotation:-20}},{{scale:1,rotation:0,duration:0.3,ease:"back.out(2)"}},{a("icon")});'); sfx('pop',a('icon'),0.35)
fadeout(f,a('v1_end')-0.25,0.2); fadeout(ph,a('v1_end')-0.25,0.2); fadeout(rp,a('v1_end')-0.25,0.2); fadeout(ic,a('v1_end')-0.25,0.2)
s=a('v1_end'); e=a('n2')
c=seq(['a_sup0','a_sup1','a_sup2'],s,e,-119,265,1159,3,start=2); reps(c,s+0.84,e-0.4,0.83,'down'); fadeout(c,e-0.45,0.25)
zb=zoomcirc('zoom_biceps',a('v1_zoom')-0.12,e,-158,-370,970,[],d=436,mus=[('mus_biceps',65,136,310,-12)]); fadeout(zb,e-0.45,0.25)
# ---- 2. SCAPULAIRES ----
intro(2,'TRACTIONS','SCAPULAIRES','n2',['a_scap0','a_scap1'],(-40,500,1030),'n2_full',period=0.53)
# traînées fantômes (onion skin) derrière le perso, comme la réf
og=clip('<div style="position:relative">'+''.join(f'<img src="assets/p/{n}.png" style="{"position:relative" if k==0 else "position:absolute;left:0;top:0"};width:100%;display:block;opacity:.28;-webkit-mask-image:linear-gradient(#000 86%,transparent 99%)">' for k,n in enumerate(['a_scap0','a_scap1']))+'</div>',a('n2')+0.05,a('n2_full'),2,f"left:{X(-40)}px;top:{Y(500)}px;width:{L(1030)}px;")
ghost(og,a('n2')+0.05,0.3); fadeout(og,a('n2_full')-0.12,0.2)
s=a('n2_full'); e=a('v2_end')
f=seq(['a_scap0','a_scap1'],s,e,215,350,757,3); ghost(f,s,0.35)
labs_of(e,[(55,'TRAPÈZES','p3a',300,200,(499,715)),(25,'DORSAUX','p3b',261,1215,(497,858)),(10,'AVANT BRAS','p3c',660,960,(549,596))])
s=a('v2_end'); e=a('n3')
f2=seq(['a_scap0','a_scap1'],s,e,-101,337,1116,3); reps(f2,s,e,0.53)
zoomcirc('backpan_trap',a('v2_zoom')-0.15,e,-30,0,400,[],d=340,cy=272)
# ---- 3. COMMANDO ----
intro(3,'TRACTIONS','COMMANDO','n3',['a_cf0n','a_cf1n','a_cf2n'],(0,370,820),'n3_full',period=0.65,start=2,first='down',delay=0.9,t2=0.95)
s=a('n3_full'); e=a('v3_end')
f=pimg('a_csn',s,e+0.05,0,70,820,3); ghost(f,s,0.35); fadeout(f,e-0.1,0.12)
labs_of(e,[(40,'DORSAUX','p4a',240,444,(389,887)),(35,'BRACHIAUX','p4b',624,1288,(650,894)),(15,'TRAPÈZES','p4c',584,188,(586,724))])
s=a('v3_end'); e=a('n4')
c=seq(['a_cf0n','a_cf1n','a_cf2n'],s,e,0,70,820,3,start=2); ghost(c,s,0.3); reps(c,s+0.2,e,0.8,'down',step=0.25,hold_end=0.05)
ARW=f'<svg class="glow" style="left:{L(-23)}px;top:{L(135)}px;width:{L(130)}px;height:{L(130)}px;filter:drop-shadow(0 0 {L(8)}px #fff);overflow:visible" viewBox="0 0 130 130"><path d="M0,50 L78,50 L78,25 L128,65 L78,105 L78,80 L0,80Z" fill="#fff" stroke="#222" stroke-width="5" stroke-linejoin="round"/></svg>'
zoomcirc('zoom_brach',a('v3_zoom')+0.6,e,-434,-533,970,[],d=440,cy=312,mus=[('mus_brach',25,157,270,40)],extra=ARW)
# ---- 4. LARGES ----
intro(4,'TRACTIONS','LARGES','n4',['a_wide0p','a_wide1p','a_wide2p'],(-198,52,1320),'n4_full',period=0.6,start=0,first='up',delay=0.45)
s=a('n4_full'); e=a('v4_end')
f=pimg('wide_full',s,e+0.1,-70,260,1200,3); ghost(f,s,0.35); fadeout(f,e-0.15,0.2)
tw(f'tl.fromTo("#{f}i img",{{rotation:-17}},{{rotation:-17,duration:0.01}},{s});')
labs_of(e,[(60,'DORSAUX','p5a',640,1240,(577,880)),(20,'TRAPÈZES','p5b',376,180,(426,665)),(15,'BICEPS','p5c',190,1010,(137,850))])
s=a('v4_end'); e=a('recap')
c=seq(['a_wide0p','a_wide1p','a_wide2p'],s,e,-130,171,1150,3); ghost(c,s,0.3); reps(c,s+0.9,e,0.75)
tw(f'tl.fromTo("#{c}i img",{{rotation:-2}},{{rotation:-2,duration:0.01}},{s});')
zoomcirc('backpan_lat_m',a('v4_zoom')-0.4,e,-67,-34,554,[],d=420,cy=304,rays=True)
# ================= 6. RÉCAP + CTA =================
s=a('recap'); e=a('cta')
b=pimg('bust',s,e,-357,585,1610,6); ghost(b,s,0.4); fadeout(b,e-0.45,0.35)
RC=[[((290,80),(250,180),(268,269)),((110,380),(100,300),(183,250)),((300,501),(320,420),(301,337))],
    [((170,72),(150,230),(340,282)),((330,446),(420,300),(320,165)),((110,576),(200,400),(366,328))],
    [((330,48),(350,150),(314,263)),((150,165),(150,280),(216,348)),((330,518),(370,430),(359,335))],
    [((220,48),(215,140),(196,231)),((130,468),(140,380),(78,323)),((340,492),(330,420),(301,349))]]
CTOP=[10,10,10,70]
G,B,R,Y_,GR='#1a9e3a','#1f5fb0','#c8102e','#d9a400','#777'
# cartes récap : disposition, couleurs et pointillés copiés sur la réf ; cibles = muscles de NOTRE perso (px carte 504x740)
cards=[('sup_full',0,[(15,'TRAPÈZE',G,(204,36),RC[0][0]),(40,'BICEPS',B,(46,380),RC[0][1]),(35,'DORSAUX',R,(248,501),RC[0][2])]),
       ('scap_side',0,[(55,'TRAPÈZE',B,(94,29),RC[1][0]),(10,'AVANT BRAS',G,(266,446),RC[1][1]),(25,'DORSAUX',R,(58,576),RC[1][2])]),
       ('comm_full',0,[(15,'TRAPÈZE',G,(242,7),RC[2][0]),(40,'DORSAUX',R,(89,122),RC[2][1]),(35,'BRACHIAUX',GR,(266,518),RC[2][2])]),
       ('wide_full',-17,[(20,'TRAPÈZE',G,(141,7),RC[3][0]),(15,'BICEPS',B,(79,468),RC[3][1]),(60,'DORSAUX',R,(281,492),RC[3][2])])]
cd=(e-0.5-(s+0.45))/4
def cpath(pts): return f'<path d="M{pts[0][0]},{pts[0][1]} Q{pts[1][0]},{pts[1][1]} {pts[2][0]},{pts[2][1]}" fill="none" stroke="#111" stroke-width="7" stroke-dasharray="20 13"/>' if pts else ''
card=clip('<div class="card">'+''.join(f'<div class="cv cv{k}"><img src="assets/p/{im}.png" style="top:{L(CTOP[k])}px;transform:translateX(-50%) rotate({rot}deg)"><svg style="position:absolute;left:0;top:0" width="{L(504)}" height="{L(740)}" viewBox="0 0 504 740">'+''.join(cpath(pt) for p,m,c,xy,pt in ls)+'</svg>'+''.join(f'<div class="ml" style="left:{L(xy[0])}px;top:{L(xy[1])}px"><b>{p}%</b> <span style="color:{c}">{m}</span></div>' for p,m,c,xy,pt in ls)+'</div>' for k,(im,rot,ls) in enumerate(cards))+'</div>',s+0.45,e-0.3,5,f"left:{X(192)}px;top:{Y(95)}px;")
tw(f'tl.fromTo("#{card}i",{{scale:0.2,opacity:0}},{{scale:1.07,transformOrigin:"50% 0",opacity:1,duration:0.3,ease:"back.out(1.6)"}},{s+0.45});'); sfx('pop',s+0.45,0.3)
for k in range(4):
    t=s+0.45+cd*k
    tw(f'tl.set("#{card}i .cv",{{opacity:0}},{round(t,3)});tl.set("#{card}i .cv{k}",{{opacity:1}},{round(t,3)});')
fadeout(card,e-0.5,0.2)
s=a('cta'); e=END
sb=clip('<div class="search"><svg width="%d" height="%d" viewBox="0 0 40 40"><circle cx="16" cy="16" r="11" fill="none" stroke="#9a9a9a" stroke-width="5"/><line x1="25" y1="25" x2="36" y2="36" stroke="#9a9a9a" stroke-width="6" stroke-linecap="round"/></svg><span class="st">WWW.ALEXIS-COACHING.FR</span></div>'%(L(70),L(70)),s,e,7,f"left:{X(48)}px;top:{Y(345)}px;")
tw(f'tl.fromTo("#{sb}i",{{opacity:0,y:-40}},{{opacity:1,y:0,duration:0.3}},{s});')
tw(f'tl.fromTo("#{sb}i .st",{{clipPath:"inset(0 100% 0 0)"}},{{clipPath:"inset(0 0% 0 0)",duration:0.9,ease:"steps(22)"}},{s+0.15});'); sfx('click-soft',s+0.2,0.3)
b2=pimg('bust',s,e,-310,660,1500,4); ghost(b2,s,0.35)
sub=clip('<div class="it" style="font-size:%dpx">ABONNE-TOI</div>'%L(70),s+1.0,e,7,f"left:0;width:1080px;top:{Y(500)}px;text-align:center;"); typed(sub,s+1.0,0.35)

voice=f'<audio id="voix" class="clip" data-start="0" data-duration="{END}" data-track-index="90" src="assets/{VOICE}"></audio>' if VOICE else ''
html=f'''<!doctype html>
<html lang="fr"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920">
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
@font-face{{font-family:Mont;src:url('assets/fonts/Montserrat[wght].ttf');font-weight:100 900}}
@font-face{{font-family:Mont;font-style:italic;src:url('assets/fonts/Montserrat-Italic[wght].ttf');font-weight:100 900}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden;background:#fff}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:#fff;font-family:Mont,sans-serif}}
.in{{transform-origin:50% 50%}}
.lab{{display:inline-block;background:#fff;border:{L(4)}px solid #111;box-shadow:{L(7)}px {L(7)}px 0 #111;padding:{L(12)}px {L(16)}px;font-family:Mont;font-weight:800;color:#111;white-space:nowrap;line-height:1;transform:translateX(-50%)}}
.lab b{{font-weight:900}}
.it{{font:italic 900 {L(112)}px/1 Mont;color:#0b0b0b;letter-spacing:-2px}}
.ttl{{font:800 {L(76)}px/1 Mont;color:#0b0b0b}}
.big4{{font:900 {L(190)}px/1 Mont;color:#0b0b0b}}
.cnum{{width:{L(266)}px;height:{L(266)}px;border-radius:50%;border:{L(9)}px solid #111;background:#fff;display:flex;align-items:center;justify-content:center;font:800 {L(170)}px/1 Mont;color:#111}}
.panel{{position:relative;width:1080px;height:{L(780)}px;overflow:hidden;background:#fff;-webkit-mask-image:linear-gradient(#000 80%,transparent 100%)}}
.glow{{position:absolute;}} div.glow{{border-radius:50%;background:repeating-linear-gradient(100deg,rgba(255,150,150,.35) 0 {L(3)}px,rgba(120,0,5,.45) {L(4)}px {L(6)}px,rgba(235,25,30,0) {L(7)}px {L(9)}px),linear-gradient(rgba(225,30,35,.9),rgba(225,30,35,.9));-webkit-mask-image:radial-gradient(closest-side,#000 45%,transparent);mask-image:radial-gradient(closest-side,#000 45%,transparent);mix-blend-mode:hard-light}}
.tier{{position:relative;width:{L(620)}px;height:{L(980)}px}}
.tc{{position:relative;width:{L(620)}px;height:{L(620)}px;border-radius:50%;border:{L(8)}px solid #111;background:#fff;overflow:hidden}}
.tb{{position:absolute;left:50%;top:{L(480)}px;width:{L(360)}px;height:{L(360)}px;margin-left:-{L(180)}px;border-radius:50%;border:{L(6)}px solid #111;display:flex;align-items:center;justify-content:center;font:900 {L(210)}px/1 Mont;color:#111}}
.zc{{position:relative;border-radius:50%;border:{L(7)}px solid #111;overflow:hidden;background:#fff}}
.rays{{width:100%;height:100%;border-radius:50%;background:repeating-conic-gradient(rgba(0,0,0,.16) 0 6deg,rgba(0,0,0,0) 6deg 18deg);-webkit-mask-image:radial-gradient(closest-side,#000 40%,transparent)}}
.reps{{font:italic 900 {L(300)}px/1 Mont;color:#0b0b0b;white-space:nowrap}}
.reps .rr{{font-size:{L(60)}px;margin-left:{L(10)}px}}
.ph{{position:relative}}
.pscr{{position:absolute;overflow:hidden;border-radius:{L(40)}px;background:#17132e;color:#fff;font-family:Mont;text-align:center;font-size:{L(23)}px}}
.ui1,.ui2{{position:absolute;inset:0}}
.carou{{display:flex;align-items:flex-start;justify-content:center;gap:1.2em;margin-top:2.6em}} .arl{{color:#4f9bff;font:700 2em Mont;margin-top:.6em}} .arr{{color:#555;font:700 2em Mont;margin-top:.6em}}
.ex{{font:700 1.05em/1.15 Mont}} .ex.sm{{font-size:.8em;margin-top:.5em}}
.srch{{color:#8fb7ff;font:600 .95em Mont;margin-top:1.6em}}
.poids{{display:inline-block;margin-top:2.6em;border:2px solid #6c6a86;border-radius:.7em;padding:.7em 1em;font:600 .95em Mont;color:#ddd}}
.rl{{text-align:left;margin:2.6em 0 0 1.2em;font:700 .8em Mont;color:#8d8aa5}}
.cnt{{font:800 2.6em/1 Mont;margin-top:-.6em}} .cnt small{{font-size:.4em}}
.rul{{position:relative;height:3.2em;margin:.6em 1em 0}} .rul i{{position:absolute;bottom:0;width:2px;background:#6c6a86}} .rul b{{position:absolute;left:50%;bottom:0;width:3px;height:100%;background:#4f9bff}}
.lg{{position:absolute;right:1em;bottom:.8em;color:#4f9bff;font:800 .85em Mont}}
.ui2{{opacity:0;background:#0f1416}}
.flash{{position:absolute;inset:0;background:#fff;z-index:3}}
.pcard{{margin:2.6em 1.3em 0;padding:1.2em .8em 1.3em;border-radius:.8em;background:linear-gradient(#3b6f68,#24504a)}}
.pt{{font:800 1.5em Mont;margin-bottom:.5em}} .ps{{font:700 1.3em/1.2 Mont;margin-top:.5em}}
.pp{{margin:.8em .6em 0;background:#cbfbf5;color:#123;border-radius:.3em;font:800 1.1em/2 Mont}}
.rks{{display:flex;justify-content:center;gap:.5em;margin-top:1em}} .rk{{display:flex;flex-direction:column;align-items:center;font:600 .5em Mont;color:#aaa}}
.appic{{width:{L(190)}px;height:{L(190)}px;border-radius:{L(36)}px;background:#3d9cf5;display:flex;align-items:center;justify-content:center;box-shadow:0 8px 20px rgba(0,0,0,.25)}}
.card{{position:relative;width:{L(504)}px;height:{L(740)}px;border-radius:{L(46)}px;border:{L(12)}px solid #111;background:#fff;overflow:hidden;box-shadow:{L(10)}px {L(10)}px 0 #111}}
.cv{{position:absolute;inset:0;opacity:0}} .cv img{{position:absolute;left:50%;top:{L(70)}px;height:112%;transform:translateX(-50%)}}
.ml{{position:absolute;background:#fff;border:3px solid #111;box-shadow:4px 4px 0 #111;padding:6px 10px;font:800 {L(22)}px Mont;white-space:nowrap}}
.search{{display:flex;align-items:center;gap:{L(24)}px;width:{L(790)}px;height:{L(130)}px;border-radius:{L(65)}px;background:#e3e3e3;padding:0 {L(36)}px;font:800 {L(40)}px Mont;color:#111;white-space:nowrap}}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{END}" data-width="1080" data-height="1920" data-fps="30" data-layout-allow-overlap data-layout-allow-overflow>
{voice}
<audio id="musique" class="clip" data-start="0" data-duration="{END}" data-track-index="91" data-volume="0.10" data-fade-out="1" src="assets/music/beat_loop.mp3"></audio>
{chr(10).join(AU)}
{chr(10).join(EL)}
</div>
<script>
const tl=gsap.timeline({{paused:true}});
{chr(10).join(TW)}
tl.set({{}},{{}},{END});
window.__timelines["main"]=tl;
</script></body></html>'''
open('hf/index.html','w').write(html); print("ok",len(EL),"éléments, durée",END)
