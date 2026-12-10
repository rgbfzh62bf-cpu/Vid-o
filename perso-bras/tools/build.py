# Génère hf/index.html : copie de la réf « bras : 3 exercices » (calisthenicsbonhomme) avec le perso du user.
# usage: python3 -I tools/build.py [voix.wav|-]
# Temps écrits en temps RÉF (reel) -> T() les convertit sur la voix user (ana/warp.json). CTA = mots user (MW()).
# Coordonnées en px ÉCRAN de la réf (888 de large) -> reel 1080x1920 (affiché « cover » 990x1760, rogné 51 px).
import json,sys,os,bisect,html as H_,re,unicodedata
from PIL import Image
VOICE=(sys.argv[1] if len(sys.argv)>1 else 'hf/assets/voix.wav'); VOICE=None if VOICE=='-' else VOICE
PW=json.load(open('ana/warp.json')); MY=json.load(open('ana/my_words.json'))
RX=[a for a,b in PW]; MX=[b for a,b in PW]
def T(t):
    i=bisect.bisect_right(RX,t)-1
    if i<0: return t
    if i>=len(RX)-1: return MX[-1]+(t-RX[-1])
    a0,a1,b0,b1=RX[i],RX[i+1],MX[i],MX[i+1]
    return b0+(t-a0)*(b1-b0)/max(a1-a0,1e-3)
def nrm(w):
    w=unicodedata.normalize('NFD',w.lower()); w=''.join(c for c in w if unicodedata.category(c)!='Mn'); return re.sub(r'[^a-z0-9%]','',w)
def MW(k,after=63.0):
    for w,s,e in MY:
        if s>=after and nrm(w).startswith(nrm(k)): return s
    raise SystemExit('mot ? '+k)
END=round(round((MY[-1][2]+0.9)*30)/30,3)
SC=0.9167
def X(x): return round((x+51)/SC)
def Y(y): return round(y/SC)
def L(v): return round(v/SC)
def r3(v): return round(v,3)
EL=[];TW=[];AU=[];N=[0]
AN=json.load(open('ana/anim.json'))
def nid(p): N[0]+=1; return f"{p}{N[0]}"
def clip(html,s,e,z=2,style=""):
    i=nid("e")
    EL.append(f'<div id="{i}" class="clip" data-start="{r3(s)}" data-duration="{r3(max(e-s,0.04))}" data-track-index="{z}" style="position:absolute;z-index:{z};{style}"><div class="in" id="{i}i">{html}</div></div>')
    return i
def tw(x): TW.append(x)
LAST=[-9]
def sfx(name,t,vol=0.25):
    if t-LAST[0]<0.15: return
    LAST[0]=t; k=len(AU)
    AU.append(f'<audio id="sfx{k}" class="clip" data-start="{r3(t)}" data-duration="1.0" data-track-index="{100+k%4}" data-volume="{vol}" src="assets/sfx/{name}.mp3"></audio>')
SZ={}
def size(n):
    if n not in SZ: SZ[n]=Image.open(f'hf/assets/p/{n}.png').size
    return SZ[n]
def hgt(n,w): W,H=size(n); return w*H/W
def anim_(i,s,anim,d=0.3):
    if anim=="ghost": tw(f'tl.fromTo("#{i}i",{{opacity:0.25}},{{opacity:1,duration:{d}}},{r3(s)});')
    elif anim=="fade": tw(f'tl.fromTo("#{i}i",{{opacity:0}},{{opacity:1,duration:{d}}},{r3(s)});')
    elif anim=="grow": tw(f'tl.fromTo("#{i}i",{{scale:0.05}},{{scale:1,duration:{d},ease:"back.out(1.4)"}},{r3(s)});')
    elif anim=="type": tw(f'tl.fromTo("#{i}i",{{clipPath:"inset(0 100% 0 0)"}},{{clipPath:"inset(0 0% 0 0)",duration:{d},ease:"none"}},{r3(s)});')
    elif anim=="left": tw(f'tl.fromTo("#{i}i",{{x:-1100}},{{x:0,duration:{d},ease:"power2.out"}},{r3(s)});')
    elif anim=="right": tw(f'tl.fromTo("#{i}i",{{x:1100}},{{x:0,duration:{d},ease:"power2.out"}},{r3(s)});')
    elif anim=="up": tw(f'tl.fromTo("#{i}i",{{y:1300}},{{y:0,duration:{d},ease:"power2.out"}},{r3(s)});')
    elif anim=="down": tw(f'tl.fromTo("#{i}i",{{y:-700}},{{y:0,duration:{d},ease:"power2.out"}},{r3(s)});')
def txt(t,s,e,cx,cy,w,cls="t",z=8,anim="ghost",d=0.3,ref=None):
    r=H_.escape(ref or t.replace('<br>',' '),quote=True)
    i=clip(f'<div class="{cls}" data-fit="{L(w)}" data-ref="{r}">{t}</div>',s,e,z,f"left:{X(cx)}px;top:{Y(cy)}px;transform:translate(-50%,-50%);")
    if anim: anim_(i,s,anim,d)
    return i
def img(n,s,e,x0,y0,w,z=3,anim=None,d=0.3,op=1,flip=False):
    fl='transform:scaleX(-1);' if flip else ''
    i=clip(f'<img src="assets/p/{n}.png" style="width:100%;display:block;opacity:{op};{fl}">',s,e,z,f"left:{X(x0)}px;top:{Y(y0)}px;width:{L(w)}px;")
    if anim: anim_(i,s,anim,d)
    return i
def circ(n,s,e,cx,cy,r,fx,fy,zw,z=6,bg="#c6d0ec",bw=7,anim="grow",d=0.3,flip=False,rot=0,extra=""):
    """loupe : cercle centre (cx,cy) rayon r ; l'image n (largeur zw) est placée pour que son point (fx,fy) soit au centre ; flip miroir, rot rotation autour de ce point"""
    ih=hgt(n,zw); ox=r-fx*zw; oy=r-fy*ih
    tf=f"transform-origin:{L(fx*zw):.1f}px {L(fy*ih):.1f}px;transform:{'scaleX(-1) ' if flip else ''}rotate({rot}deg);" if (flip or rot) else ""
    i=clip(f'<div class="circ" style="width:{L(2*r)}px;height:{L(2*r)}px;border-width:{L(bw)}px;background:{bg}"><img src="assets/p/{n}.png" style="position:absolute;left:{L(ox)}px;top:{L(oy)}px;width:{L(zw)}px;{tf}">{extra}</div>',s,e,z,f"left:{X(cx-r)}px;top:{Y(cy-r)}px;")
    if anim: anim_(i,s,anim,d)
    return i
def lab(t,s,e,cx,cy,w,z=9,anim="ghost",d=0.25,box=None):
    bs=f' style="width:{L(box[0])}px;height:{L(box[1])}px;box-sizing:border-box;display:flex;align-items:center;justify-content:center;padding:0"' if box else ''
    i=clip(f'<div class="lab"{bs}><span class="t" data-fit="{L(w)}" data-ref="{t}">{t}</span></div>',s,e,z,f"left:{X(cx)}px;top:{Y(cy)}px;transform:translate(-50%,-50%);")
    if anim: anim_(i,s,anim,d)
    return i
def out(i,t,d=0.12): tw(f'tl.to("#{i}i",{{opacity:0,duration:{d}}},{r3(t-d)});')
def move(i,t,x=0,y=0,sc=1,d=0.4,origin="0 0",ease="power2.inOut"):
    tw(f'tl.to("#{i}i",{{x:{L(x)},y:{L(y)},scale:{sc},transformOrigin:"{origin}",duration:{d},ease:"{ease}"}},{r3(t)});')
def xf(a,b,t,d=0.3):  # fondu enchaîné a -> b
    tw(f'tl.set("#{b}i",{{opacity:0}},0);tl.to("#{a}i",{{opacity:0,duration:{d},ease:"none"}},{r3(t)});tl.to("#{b}i",{{opacity:1,duration:{d},ease:"none"}},{r3(t)});')
def show(i,t,d=0.25): tw(f'tl.set("#{i}i",{{opacity:0}},0);tl.to("#{i}i",{{opacity:1,duration:{d}}},{r3(t)});')
def svg(html,s,e,x0,y0,w,h,z=7,anim="fade",d=0.2):
    i=clip(f'<svg width="{L(w)}" height="{L(h)}" viewBox="0 0 {w} {h}">{html}</svg>',s,e,z,f"left:{X(x0)}px;top:{Y(y0)}px;")
    if anim: anim_(i,s,anim,d)
    return i
def tri(s,e,cx,cy,sz,rot,z=7):  # triangle plein noir, pointe vers rot (deg, 0 = haut)
    return svg(f'<polygon points="{sz/2},0 {sz},{sz} 0,{sz}" fill="#0b0b0b" transform="rotate({rot} {sz/2} {sz/2})"/>',s,e,cx-sz/2,cy-sz/2,sz,sz,z,"ghost",0.2)
def dashes(s,e,x1,x2,y,z=7):
    return svg(f'<line x1="0" y1="12" x2="{x2-x1}" y2="12" stroke="#0b0b0b" stroke-width="19" stroke-dasharray="60 24"/>',s,e,x1,y-12,x2-x1,24,z,"type",0.45)
def timer(vals,e,cx,cy,w,z=8):
    """vals = [(t, 'OO:OO'), ...] ; chiffres DSEG7, contour blanc"""
    ids=[]
    for k,(t,v) in enumerate(vals):
        t1=vals[k+1][0] if k+1<len(vals) else e
        ids.append(clip(f'<div class="tm" data-fit="{L(w)}" data-ref="88:88">{v}</div>',t,t1,z,f"left:{X(cx)}px;top:{Y(cy)}px;transform:translate(-50%,-50%);"))
    return ids

# =========================== 1. ACCROCHE : dos + biceps ===========================
e1=T(3.567)
bw=780; bf=img('back_flex',0,e1,40,600,bw,3)
bfr=img('back_flex_bi',0,e1,40,600,bw,4)
tw(f'tl.fromTo("#{bf}i",{{opacity:0.22}},{{opacity:1,duration:0.45}},0);tl.fromTo("#{bfr}i",{{opacity:0}},{{opacity:1,duration:0.2}},0.2);')
vib=svg(''.join(f'<line x1="{8+i*13}" y1="{40-(i%3)*12}" x2="{8+i*13}" y2="{110+(i%2)*14}" stroke="#111" stroke-width="5" stroke-linecap="round"/>' for i in range(7)),T(0.9),e1,430,560,110,140,7,"fade",0.1)
tw(f'tl.to("#{vib}i",{{x:6,duration:0.05,repeat:24,yoyo:true}},{r3(T(0.9))});')
c1=circ('back_flex_bb',T(1.4),e1,450,300,200,0.80,0.22,950,6)
l1=lab("BICEPS",T(1.5),e1,450,529,317,9,"grow",0.25); sfx('pop',T(1.4))
# =========================== 2. CURL / TRACTIONS (volet gris) ===========================
e2=T(5.6)
# réf : fond gris + diagonale blanche d'un coup à 3.567 (y=667+0.456x), puis le curl monte 3.6->4.0
gr=clip('<div style="width:1080px;height:1920px;background:#978e8e"></div>',T(3.567),e2+0.3,1,"left:0;top:0;")
wh=clip(f'<svg width="1080" height="1920"><polygon points="{X(-60)},{Y(640)} {X(940)},{Y(1096)} {X(940)},1920 {X(-60)},1920" fill="#fff"/></svg>',T(3.567),e2+0.3,1,"left:0;top:0;"); sfx('whoosh-short',T(3.567))
cu=img('curl',T(3.6),e2+0.3,-90,830,780,3)
tw(f'tl.fromTo("#{cu}i",{{x:{-L(700):.0f}}},{{x:0,duration:0.45,ease:"power2.out"}},{r3(T(3.6))});')
# traction réelle (vidéo 720x1280 -> px réf x0.95, origine (274,-177)), barre rognée aux mains comme la réf ; glisse depuis la droite (réf 4.47->4.85)
hk=nid("v"); hs,hd=AN['hook']; hd=min(hd,e2+0.3-hs)
EL.append(f'<video id="{hk}" class="clip" muted playsinline src="assets/hook_pull.mp4" data-start="{r3(hs)}" data-duration="{r3(hd)}" data-track-index="23" style="position:absolute;z-index:3;left:0;top:0;width:1080px;height:1920px;mix-blend-mode:multiply;clip-path:inset(0 {1080-958}px 0 120px);"></video>')
tw(f'tl.set("#{hk}",{{x:{X(274):.1f},y:{Y(-177):.1f},scale:{0.95*1280/1920/0.9167:.4f},transformOrigin:"0 0"}},0);tl.fromTo("#{hk}",{{x:{X(274)+L(540):.1f}}},{{x:{X(274):.1f},duration:{r3(T(4.85)-T(4.47))},ease:"power2.out"}},{r3(hs)});'); sfx('whoosh-short',hs)
tw(f'tl.to("#{hk}",{{opacity:0,duration:0.35}},{r3(e2+0.3-0.35)});')
for k in (gr,wh,cu): out(k,e2+0.3,0.35)
# =========================== 3. BICEPS gros plan ===========================
e3=T(7.45)
bc=img('biceps_close',e2,e3,-40,300,700,3,"fade",0.35)
bcr=img('biceps_close_bi',T(5.88),T(9.37),-40,300,700,4,"fade",0.08)
l2=lab("BICEPS",T(5.9),e3,524,491,540,9,"ghost",0.3)
out(l2,e3,0.05)
# =========================== 4. 30 % (fond noir) ===========================
e4=T(9.37)
bk=clip('<div style="width:1080px;height:1920px;background:#000"></div>',e3,e4,1,"left:0;top:0;")
move(bcr,e3,40,100,1,0.25)
p30=txt("30%",e3,e4,444,505,840,"t wt",9,"grow",0.25); sfx('pop',e3,0.3)
# =========================== 5. MASSIFS (loupe biceps) ===========================
e5=T(11.45)
# réf : loupe = perso de dos (biceps rouge + cercle rouge pointillé), grossit 9.40->10.3, file vers le haut 11.55 avec MASSIFS
MR=243; DC=f'<svg id="dcm" style="opacity:0;position:absolute;left:{L(MR+61-85-43)}px;top:{L(MR+61-85+22)}px" width="{L(170)}" height="{L(170)}" viewBox="0 0 170 170"><circle cx="85" cy="85" r="80" fill="rgba(214,40,40,0.28)" stroke="#d42b2b" stroke-width="5" stroke-dasharray="14 9"/></svg>'
c2=circ('back_flex',T(9.40),T(11.85),444,868,MR,0.73,0.16,514,6,anim=None,extra=DC)
tw(f'tl.to("#dcm",{{opacity:1,duration:0.08}},{r3(T(9.62))});')
tw(f'tl.fromTo("#{c2}i",{{scale:0.05}},{{scale:1,duration:{r3(T(10.3)-T(9.40))},ease:"power2.out"}},{r3(T(9.40))});')
ma=txt("MASSIFS",T(10.5),T(11.85),444,500,570,anim="type",d=0.35)
for k in (c2,ma): tw(f'tl.to("#{k}i",{{y:-1150,duration:0.28,ease:"power2.in"}},{r3(T(11.55))});')
# =========================== 6. 3 PARTIES (profil) ===========================
e6=T(13.52)
sf=img('side_flex',e5,e6,110,500,620,3,"up",0.4); sfx('whoosh-short',e5)
sfc=img('side_flex_tf',T(12.45),e6,110,500,620,4,"fade",0.03)
tw(f'tl.set("#{sfc}i",{{opacity:0}},{r3(T(12.77))});tl.set("#{sfc}i",{{opacity:1}},{r3(T(13.07))});')
n3=txt("3",T(12.5),e6,444,263,190,"t big",anim="fade",d=0.5)
pa=txt("PARTIES",T(12.7),e6,444,475,530,anim="fade",d=0.45)
for k in (sf,sfc,n3,pa): out(k,e6,0.05)
# =========================== 7. BICEPS / TRICEPS / AVANT-BRAS ===========================
e7=T(16.4)
r1=circ('back_flex_bb',T(13.65),e7,241,369,165,0.873,0.223,518,6,bg="#fff",anim="left",d=0.3)
b1=lab("BICEPS",T(13.5),e7,622,368,186,9,"left",0.3,box=(316,94))
r2=circ('side_flex_t',T(14.55),e7,626,865,165,0.304,0.613,334,6,bg="#fff",anim="right",d=0.3,flip=True)
b2=lab("TRICEPS",T(14.42),e7,230,864,222,9,"left",0.3,box=(316,94)); sfx('whoosh-short',T(14.47))
r3_=circ('forearm_loupe',T(15.5),e7,229,1384,165,0.565,0.496,310,6,bg="#fff",anim="left",d=0.3)
b3=lab("AVANT-BRAS",T(15.42),e7,615,1381,270,9,"left",0.3,box=(316,94)); sfx('whoosh-short',T(15.45))
for k in (r1,b1,r2,b2,r3_,b3): out(k,e7,0.05)
# =========================== 8. 3 SEULS EXERCICES (main) ===========================
e8=T(19.45)
hd=img('hand_three',e7,e8,185,650,520,3,"ghost",0.5)
s3=txt("3",T(16.78),e8,444,220,170,"t big",anim="type",d=0.12)
s4=txt("SEULS",15.96,e8,444,412,395,anim="type",d=0.43)
s5=txt("EXERCICES",16.33,e8,444,568,690,anim="type",d=0.22)
for k in (hd,s3,s4,s5): out(k,e8,0.05)
# =========================== 9. #1 TRACTIONS SUPINATION ===========================
e9=T(21.17)
h1=txt("#1",e8,e9,444,705,300,"t big",anim="ghost",d=0.35)
h1b=txt("TRACTIONS<br>SUPINATION",T(19.9),e9,444,965,445,"t sm",anim="ghost",d=0.3,ref="SUPINATION")
for k in (h1,h1b): out(k,e9,0.05)
# =========================== 10-11. TRACTIONS ===========================
e11=T(33.33)
HW=980; HX=-46; HY=700
hl=img('hang_low',e9,T(24.0),HX,HY,HW,3,"up",0.45); sfx('whoosh-short',e9)
da=dashes(T(22.38),T(24.07),163,725,621)
hh=img('hang_low_h',T(23.28),T(24.07),HX,HY,HW,4,"fade",0.05)
def vid(name,s,d,z=4,tf=''): EL.append(f'<video id="{nid("v")}" class="clip" muted playsinline src="assets/{name}.mp4" data-start="{r3(s)}" data-duration="{r3(d)}" data-track-index="{20+N[0]%3}" style="position:absolute;z-index:{z};left:0;top:0;width:1080px;height:1920px;mix-blend-mode:multiply;{tf}"></video>')
vid('pull_anim',*AN['pull'],tf='transform-origin:50% 0;transform:translateY(18px) scale(0.98);')
t1=tri(T(25.0),T(26.9),200,560,160,-20)
ct=txt("CONTRÔLEZ",T(26.9),T(28.5),444,522,735,anim="ghost",d=0.35)
hl2=img('hang_low',AN['pull'][0]+AN['pull'][1],e11,HX,HY,HW,3)
hb=img('hang_low_bi',T(30.33),e11,HX,HY,HW,4,"fade",0.05)
hbf=img('hang_low_bifa',T(31.8),e11,HX,HY,HW,5,"fade",0.2)
fl=clip('<img src="assets/p/fire.png" style="width:100%">',T(32.2),e11,6,f"left:{X(229)}px;top:{Y(807)}px;width:{L(423)}px;"); anim_(fl,T(32.2),"fade",0.3)
tw(f'tl.to("#{fl}i",{{scaleY:1.08,transformOrigin:"50% 100%",duration:0.18,repeat:6,yoyo:true}},{r3(T(32.65))});')
br=txt("BRÛLER",T(32.15),e11,444,490,750,anim="ghost",d=0.35); sfx('sparkle',T(32.4),0.2)
for k in (hl2,hb,hbf,fl,br): out(k,e11,0.02)
# =========================== 12. #2 POMPES DIAMANT ===========================
e12=T(34.75)
h2=txt("#2",e11,e12,444,690,300,"t big",anim="fade",d=0.42)
h2b=txt("POMPES<br>DIAMANT",T(33.95),e12,444,970,340,"t sm",anim="ghost",d=0.3,ref="DIAMANT")
for k in (h2,h2b): out(k,e12,0.05)
# =========================== 13-15. POMPES ===========================
e15=T(42.0)
PUW=600; PUX=150; PUY=720; HEADX=745; HEADY=1110
pu=clip('<img src="assets/push_top_d.png" style="width:1080px;height:1920px;display:block">',T(34.8),T(38.45),3,"left:0;top:0;width:1080px;height:1920px;mix-blend-mode:multiply;"); tw(f'tl.fromTo("#{pu}i",{{opacity:0.3}},{{opacity:1,duration:0.18,ease:"none"}},{r3(T(35.07))});'); sfx('whoosh-short',T(34.87))

dm=circ('diamond',T(35.45),T(37.57),446,569,328,0.50,0.62,820,6,bg="#fff",bw=9,anim="grow",d=0.3)
out(dm,T(37.57),0.1)
dl=svg('<line x1="0" y1="60" x2="330" y2="0" stroke="#0b0b0b" stroke-width="8" stroke-dasharray="24 14"/>',T(37.7),T(38.6),380,750,330,60,7,"type",0.3)
vid('push_anim',*AN['push'],z=3,tf='transform-origin:50% 0;transform:translateY(12px) scale(0.985);')
cl=txt("CONTRÔLANT",T(39.46),T(41.6),444,660,720,anim="fade",d=0.05); out(cl,T(41.6),0.2)
t2=tri(T(40.3),T(41.45),HEADX,HEADY,70,180)
# =========================== 16. #1 VARIANTE (profil, triceps) ===========================
e16=T(45.65)
lv=nid("v"); EL.append(f'<video id="{lv}" class="clip" muted playsinline src="assets/push_loop.mp4" data-start="{r3(AN["loop"][0])}" data-duration="{r3(AN["loop"][1])}" data-track-index="22" style="position:absolute;z-index:4;left:0;top:0;width:1080px;height:1920px;mix-blend-mode:multiply;"></video>')
tw(f'tl.set("#{lv}",{{transformOrigin:"50% 0",scale:0.72,y:{-L(128):.1f}}},0);tl.fromTo("#{lv}",{{y:{L(343)-L(128):.1f}}},{{y:{-L(128):.1f},duration:{r3(T(42.95)-T(42.0))},ease:"power1.out"}},{r3(AN["loop"][0])});')
sv=img('side_flex',e15,e16,140,760,620,3)
tw(f'tl.fromTo("#{sv}i",{{y:{L(720):.0f}}},{{y:0,duration:{r3(T(42.95)-T(42.0))},ease:"power1.out"}},{r3(T(42.0))});')
svt=img('side_flex_t',T(44.33),e16,140,760,620,4,"fade",0.03)
tw(f'tl.set("#{svt}i",{{opacity:0}},{r3(T(44.63))});tl.set("#{svt}i",{{opacity:1}},{r3(T(44.95))});')
v1=txt("#1",T(42.95),e16,444,297,296,"t big",anim="ghost",d=0.3)
v2=txt("VARIANTE",T(43.0),e16,444,458,570,anim="type",d=0.4)
for k in (sv,svt,v1,v2): out(k,e16,0.05)
# =========================== 17. #3 TOWEL HANG ===========================
e17=T(47.2)
h3=txt("#3",T(45.8),e17,444,705,300,"t big",anim="ghost",d=0.35)
h3b=txt("TOWEL<br>HANG",T(46.3),e17,444,964,254,"t sm",anim="ghost",d=0.3,ref="TOWEL")
for k in (h3,h3b): out(k,e17,0.05)
# =========================== 18. DEAD HANG ===========================
e18=T(49.77)
# réf : perso + chrono montent ensemble du bas (47.25 -> 48.3, power3.out), chrono s'assombrit ; DEAD puis HANG s'écrivent
DY=L(1250); DD=r3(T(48.3)-T(47.25))
dh=img('dead_hang',T(47.25),e18,-131,510,1150,3); sfx('whoosh-short',T(47.25))
tw(f'tl.fromTo("#{dh}i",{{y:{DY:.0f}}},{{y:0,duration:{DD},ease:"power3.out"}},{r3(T(47.25))});')
PG=lambda a,b: f'polygon(0% 0%, {a}% 0%, {a}% 50%, {b}% 50%, {b}% 100%, 0% 100%)'
dt=txt("DEAD<br>HANG",T(47.75),e18,444,255,520,anim=None,ref="HANG")
tw(f'tl.fromTo("#{dt}i",{{clipPath:"{PG(0,0)}"}},{{clipPath:"{PG(100,0)}",duration:0.25,ease:"none"}},{r3(T(47.75))});tl.to("#{dt}i",{{clipPath:"{PG(100,100)}",duration:0.3,ease:"none"}},{r3(T(48.0))});')
TMW=820
tm1=timer([(T(47.25),'00:00'),(T(48.27),'00:01')],e18,444,1153,830)
tw(f'tl.fromTo("#{tm1[0]}i",{{y:{DY:.0f},opacity:0.25}},{{y:0,duration:{DD},ease:"power3.out"}},{r3(T(47.25))});tl.to("#{tm1[0]}i",{{opacity:1,duration:{r3(T(47.65)-T(47.25))},ease:"none"}},{r3(T(47.25))});')
TS0,TS1=T(48.93),T(49.77)
for k in [dh,dt]+tm1: tw(f'tl.to("#{k}i",{{x:{-L(888):.1f},duration:{r3(TS1-TS0)},ease:"power1.out"}},{r3(TS0)});')
# =========================== 19. TOWEL HANG (gros plan) ===========================
e19=T(51.45)
TCW=900
tc=clip(f'<div style="width:{L(888)}px;height:{L(1200)}px;overflow:hidden;position:relative"><img src="assets/p/towel_full.png" style="position:absolute;left:{L((888-TCW)/2)}px;top:0;width:{L(TCW)}px"></div>',TS0,e19,3,f"left:{X(0)}px;top:{Y(470)}px;")
tw(f'tl.fromTo("#{tc}i",{{x:{L(888):.1f}}},{{x:0,duration:{r3(TS1-TS0)},ease:"power1.out"}},{r3(TS0)});')
tt_=txt("TOWEL<br>HANG",T(49.28),e19,444,255,520,"t red",anim=None,ref="HANG")
tw(f'tl.fromTo("#{tt_}i",{{clipPath:"{PG(0,0)}"}},{{clipPath:"{PG(100,0)}",duration:{r3(T(49.5)-T(49.28))},ease:"none"}},{r3(T(49.28))});tl.to("#{tt_}i",{{clipPath:"{PG(100,100)}",duration:{r3(T(49.75)-T(49.5))},ease:"none"}},{r3(T(49.5))});')
tm2=timer([(TS0,'00:00'),(T(49.93),'00:01'),(T(50.93),'00:02')],e19,444,1196,830)
tw(f'tl.fromTo("#{tm2[0]}i",{{x:{L(888):.1f},opacity:0.35}},{{x:0,duration:{r3(TS1-TS0)},ease:"power1.out"}},{r3(TS0)});tl.to("#{tm2[0]}i",{{opacity:1,duration:{r3(T(49.45)-TS0)},ease:"none"}},{r3(TS0)});')
t3=tri(T(50.45),e19,93,729,80,90); t4=tri(T(50.45),e19,790,729,80,-90)
for k in [tc,tt_,t3,t4]+tm2: out(k,e19,0.05)
# =========================== 20. SERVIETTES -> SUSPENDU ===========================
e20=T(58.45)
TFW=640; TFX=124; TFY=335
tb=img('towels_bar',e19,T(53.9),TFX-6,TFY,TFW*1.02,3,"fade",0.3)
tf=img('towel_full',T(53.7),e20,TFX,TFY,TFW,4,"fade",0.15)
move(tf,T(55.4),0,25,0.72,0.4,"50% 0%")
tfa=img('towel_full_fa',T(55.86),e20,TFX,TFY,TFW,5,"fade",0.05)
move(tfa,T(55.4),0,25,0.72,0.0,"50% 0%")
w1=txt("TOUT",T(57.7),e20,444,567,529,"t big",z=2,anim="ghost",d=0.05)
w2=txt("VOTRE",T(57.83),e20,440,870,669,"t big",z=2,anim="ghost",d=0.05)
w3=txt("POIDS",T(58.0),e20,447,1210,595,"t big",z=2,anim="ghost",d=0.05)
# dézoom groupe (perso+chrono) comme l'original : barre (436.5,402) w449 -> (543,121) w307, power2.out 58.25->59.25
ZA,ZB=T(58.25),T(59.25); ZK=449/307; ZP=(543,121); ZD=(436.5-543,402-121)
for k in (tb,tf,tfa): out(k,ZA,0.03)
for k,(cx,cy) in ((w1,(444,567)),(w2,(440,870)),(w3,(447,1210))):
    tw(f'tl.to("#{k}i",{{scale:{1/ZK:.4f},x:{L((1/ZK-1)*(cx-ZP[0])-ZD[0]/ZK):.1f},y:{L((1/ZK-1)*(cy-ZP[1])-ZD[1]/ZK):.1f},transformOrigin:"50% 50%",duration:{r3(ZB-ZA)},ease:"power1.out"}},{r3(ZA)});')
    tw(f'tl.to("#{k}i",{{opacity:0,duration:0.25}},{r3(ZA+0.05)});')
# =========================== 21. CHRONO + POINTEUR + AVANT-BRAS ===========================
e21=MW('enregistrez')-0.05
ts=img('towel_full',ZA,e21,384,110,318,3)
tw(f'tl.fromTo("#{ts}i",{{scale:{ZK:.4f},x:{L(ZD[0]):.1f},y:{L(ZD[1]):.1f}}},{{scale:1,x:0,y:0,transformOrigin:"{L(ZP[0]-384):.1f}px {L(ZP[1]-110):.1f}px",duration:{r3(ZB-ZA)},ease:"power1.out"}},{r3(ZA)});')
tm3=timer([(ZA,'00:03'),(T(59.27),'00:04'),(T(60.27),'00:05'),(T(61.27),'00:06'),(T(62.27),'00:07'),(T(63.27),'00:08')],e21,548,533,585)
TV=(548-ZP[0],533-ZP[1])
tw(f'tl.fromTo("#{tm3[0]}i",{{scale:{ZK:.4f},x:{L((ZK-1)*TV[0]+ZD[0]):.1f},y:{L((ZK-1)*TV[1]+ZD[1]):.1f},opacity:0}},{{scale:1,x:0,y:0,transformOrigin:"50% 50%",duration:{r3(ZB-ZA)},ease:"power1.out"}},{r3(ZA)});tl.to("#{tm3[0]}i",{{opacity:1,duration:0.4,ease:"none"}},{r3(T(58.3))});')
po=img('pointing',T(58.4),T(61.68),-70,620,760,4,"left",0.6)
tw(f'tl.to("#{po}i",{{x:-1100,duration:0.15,ease:"power1.in"}},{r3(T(61.49))});'); sfx('whoosh-short',e20)
fa=img('forearms',T(61.43),e21,132,830,805.5,4,"right",0.35)
faf=img('forearms_fa',T(62.0),e21,132,830,805.5,5,"fade",0.05)
tw(f'tl.set("#{faf}i",{{opacity:0}},{r3(T(62.35))});tl.set("#{faf}i",{{opacity:1}},{r3(T(62.73))});')
for k in [ts,po,fa,faf]+tm3: out(k,e21,0.05)
# =========================== 22. CTA (texte user) ===========================
t_enr=MW('enregistrez'); t_tro=MW('trois'); t_sea=MW('seance'); t_abo=MW('abonnez'); t_gro=MW('grossir'); t_bra=MW('bras',t_gro); t_con=MW('conseils')
# icône « enregistrer » (signet IG)
bm=svg('<path d="M20 10 H140 V200 L80 150 L20 200 Z" fill="none" stroke="#0b0b0b" stroke-width="16" stroke-linejoin="round"/>',t_enr,t_tro,374,620,160,210,8,"grow",0.3)
tw(f'tl.to("#{bm}i path",{{fill:"#0b0b0b",duration:0.15}},{r3(t_enr+0.55)});'); sfx('pop',t_enr,0.3)
en=txt("ENREGISTREZ",t_enr+0.15,t_tro,444,960,600,anim="type",d=0.4)
for k in (bm,en): out(k,t_tro,0.08)
# séance : 3 vignettes numérotées + SÉANCE
G=[('dead_hang',20,30,200,'1',90,450),('towel_full',345,150,190,'2',438,120),('pushup_top_d',590,90,298,'3',750,420)]
SE=[]
for k,(n,x0,y0,w,num,nx,ny) in enumerate(G):
    t0=t_tro+0.12*k
    SE.append(img(n,t0,END,x0,y0,w,3,"grow",0.3))
    SE.append(clip(f'<div class="num">{num}</div>',t0+0.1,END,7,f"left:{X(nx)}px;top:{Y(ny)}px;transform:translate(-50%,-50%);")); anim_(SE[-1],t0+0.1,"grow",0.25)
SE.append(txt("SÉANCE",t_sea-0.15,END,444,365,840,anim="type",d=0.35)); sfx('whoosh-short',t_tro)
# S'abonner (à la place du « BONUS »)
ab=clip('<div class="abo"><span>S\'ABONNER</span></div>',t_abo-0.1,END,8,f"left:{X(600)}px;top:{Y(905)}px;transform:translate(-50%,-50%);")
anim_(ab,t_abo-0.1,"grow",0.3); sfx('pop',t_abo,0.35)
tw(f'tl.to("#{ab}i .abo",{{y:{L(10)},boxShadow:"0 0 0 #8f0f15",duration:0.08,yoyo:true,repeat:1}},{r3(t_abo+0.45)});'); sfx('click-soft',t_abo+0.45,0.4)
# bras qui gonfle (à la place de « X2 »)
ar=img('back_flex_bi',t_con-0.2,END,-60,1000,470,6)
tw(f'tl.fromTo("#{ar}i",{{x:-500,rotation:-35,transformOrigin:"0% 100%"}},{{x:0,rotation:0,duration:0.35,ease:"power2.out"}},{r3(t_con-0.2)});tl.to("#{ar}i",{{scale:1.1,transformOrigin:"30% 40%",duration:0.15,yoyo:true,repeat:1}},{r3(t_gro+0.1)});')
# fin : perso de face + carte profil (comme la carte de fin de la réf)
fin=t_gro-0.1
for k in SE+[ab,ar]: tw(f'tl.to("#{k}i",{{opacity:0.18,duration:0.25}},{r3(fin)});')
fh=img('front_hold',fin,END,-36,700,960,9,"up",0.35)
FW,FH=size('front_hold'); fw=960
card=clip(f'<div class="card"><div class="av"></div><div class="nm">@alexis_blqcoaching</div><div class="bt">S\'abonner</div></div>',fin,END,10,f"left:{X(185)}px;top:{Y(1325)}px;transform:rotate(-4deg);")
anim_(card,fin,"up",0.35); sfx('whoosh-short',fin)

voice=f'<audio id="voix" class="clip" data-start="0" data-duration="{END}" data-track-index="90" data-volume="1" src="assets/{os.path.basename(VOICE)}"></audio>' if VOICE else ''
html=f'''<!DOCTYPE html><html><head><meta charset="utf-8">
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
@font-face{{font-family:MS;font-weight:800;src:url('assets/fonts/Montserrat-800.woff2')}}
@font-face{{font-family:MS;font-weight:900;src:url('assets/fonts/Montserrat-900.woff2')}}
@font-face{{font-family:DSEG7;src:url('assets/fonts/DSEG7Classic-Bold.woff2')}}
html,body{{margin:0;background:#fff}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:#fff;font-family:MS,sans-serif}}
.t{{font-family:MS;font-weight:800;color:#0b0b0b;text-align:center;line-height:1.02;white-space:nowrap;letter-spacing:-.005em}}
.t.big{{font-weight:900}} .t.sm{{line-height:1.12}}
.t.wt{{color:#fff;font-weight:900}} .t.red{{color:#b81d2b;font-weight:900}}
.t.wo{{color:#fff;font-weight:900;-webkit-text-stroke:.07em #0b0b0b;paint-order:stroke fill}}
.lab{{background:#fff;border:{L(5)}px solid #0b0b0b;box-shadow:{L(8)}px {L(8)}px 0 #0b0b0b;padding:{L(10)}px {L(22)}px {L(8)}px}}
.lab .t{{display:block}}
.circ{{position:relative;border-radius:50%;border:solid #0b0b0b;overflow:hidden;box-sizing:border-box}}
.tm{{font-family:DSEG7;color:#0b0b0b;-webkit-text-stroke:.05em #fff;paint-order:stroke fill;white-space:nowrap;line-height:1}}
.num{{width:{L(70)}px;height:{L(70)}px;border:{L(5)}px solid #0b0b0b;border-radius:50%;background:#fff;font:900 {L(46)}px/1 MS;display:flex;align-items:center;justify-content:center;box-sizing:border-box}}
.abo{{background:#e01b24;border-radius:{L(22)}px;box-shadow:0 {L(12)}px 0 #8f0f15;padding:{L(26)}px {L(44)}px}}
.abo span{{font:900 {L(58)}px/1 MS;color:#fff;letter-spacing:.01em;white-space:nowrap}}
.card{{width:{L(560)}px;height:{L(250)}px;background:#fff;border:{L(4)}px solid #333;border-radius:{L(24)}px;box-sizing:border-box;position:relative;box-shadow:0 {L(8)}px {L(18)}px rgba(0,0,0,.25)}}
.card .av{{position:absolute;left:{L(30)}px;top:{L(40)}px;width:{L(110)}px;height:{L(110)}px;border-radius:50%;background:url(assets/p/avatar.png) center/cover #ccc;border:{L(5)}px solid #e01b24}}
.card .nm{{position:absolute;left:{L(160)}px;top:{L(62)}px;font:800 {L(34)}px/1 MS;color:#0b0b0b}}
.card .bt{{position:absolute;left:{L(160)}px;top:{L(130)}px;width:{L(340)}px;height:{L(70)}px;border-radius:{L(14)}px;background:#0095f6;color:#fff;font:800 {L(34)}px/{L(70)}px MS;text-align:center}}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{END}" data-width="1080" data-height="1920" data-fps="30" data-layout-allow-overlap data-layout-allow-overflow>
{voice}
<audio id="musique" class="clip" data-start="0" data-duration="{END}" data-track-index="91" data-volume="0.10" data-fade-out="1" src="assets/music/beat_loop.mp3"></audio>
{chr(10).join(AU)}
{chr(10).join(EL)}
</div>
<script>
function fitAll(){{const m=document.createElement('span');m.style.cssText='position:absolute;visibility:hidden;white-space:nowrap;font-size:100px';document.getElementById('root').appendChild(m);
document.querySelectorAll('[data-fit]').forEach(el=>{{m.className=el.className;m.textContent=el.dataset.ref;const w=m.getBoundingClientRect().width;el.style.fontSize=(100*(+el.dataset.fit)/w).toFixed(2)+'px';}});m.remove();}}
fitAll();Promise.all(['800 100px MS','900 100px MS','100px DSEG7'].map(f=>document.fonts.load(f))).then(fitAll);document.fonts.ready.then(fitAll);
const tl=gsap.timeline({{paused:true}});
{chr(10).join(TW)}
tl.set({{}},{{}},{END});
window.__timelines["main"]=tl;
</script></body></html>'''
open('hf/index.html','w').write(html); print("ok",len(EL),"éléments, durée",END)
