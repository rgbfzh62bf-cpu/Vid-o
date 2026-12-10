# Génère hf/index.html : copie de la réf « bras : 3 exercices » (calisthenicsbonhomme) avec le perso du user.
# usage: python3 -I tools/build.py [voix.wav|-]
# Temps écrits en temps RÉF (reel) -> T() les convertit sur la voix user (ana/warp.json). CTA = mots user (MW()).
# Coordonnées en px ÉCRAN de la réf (888 de large) -> reel 1080x1920 (affiché « cover » 990x1760, rogné 51 px).
import json,sys,os,bisect,html as H_,re,unicodedata
from PIL import Image
VOICE=sys.argv[1] if len(sys.argv)>1 and sys.argv[1]!='-' else None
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
def circ(n,s,e,cx,cy,r,fx,fy,zw,z=6,bg="#c6d0ec",bw=7,anim="grow",d=0.3):
    """loupe : cercle centre (cx,cy) rayon r ; l'image n (largeur zw) est placée pour que son point (fx,fy) soit au centre"""
    ih=hgt(n,zw); ox=r-fx*zw; oy=r-fy*ih
    i=clip(f'<div class="circ" style="width:{L(2*r)}px;height:{L(2*r)}px;border-width:{L(bw)}px;background:{bg}"><img src="assets/p/{n}.png" style="position:absolute;left:{L(ox)}px;top:{L(oy)}px;width:{L(zw)}px"></div>',s,e,z,f"left:{X(cx-r)}px;top:{Y(cy-r)}px;")
    if anim: anim_(i,s,anim,d)
    return i
def lab(t,s,e,cx,cy,w,z=9,anim="ghost",d=0.25):
    i=clip(f'<div class="lab"><span class="t" data-fit="{L(w)}" data-ref="{t}">{t}</span></div>',s,e,z,f"left:{X(cx)}px;top:{Y(cy)}px;transform:translate(-50%,-50%);")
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
    return svg(f'<line x1="0" y1="6" x2="{x2-x1}" y2="6" stroke="#0b0b0b" stroke-width="8" stroke-dasharray="26 14"/>',s,e,x1,y-6,x2-x1,12,z,"type",0.3)
def timer(vals,e,cx,cy,w,z=8):
    """vals = [(t, 'OO:OO'), ...] ; chiffres DSEG7, contour blanc"""
    ids=[]
    for k,(t,v) in enumerate(vals):
        t1=vals[k+1][0] if k+1<len(vals) else e
        ids.append(clip(f'<div class="tm" data-fit="{L(w)}" data-ref="88:88">{v}</div>',t,t1,z,f"left:{X(cx)}px;top:{Y(cy)}px;transform:translate(-50%,-50%);"))
    return ids

# =========================== 1. ACCROCHE : dos + biceps ===========================
e1=T(3.5)
bw=780; bf=img('back_flex',0,e1,40,600,bw,3)
bfr=img('back_flex_bi',0,e1,40,600,bw,4)
tw(f'tl.fromTo("#{bf}i",{{opacity:0.22}},{{opacity:1,duration:0.45}},0);tl.fromTo("#{bfr}i",{{opacity:0}},{{opacity:1,duration:0.45}},0.15);')
vib=svg(''.join(f'<line x1="{8+i*13}" y1="{40-(i%3)*12}" x2="{8+i*13}" y2="{110+(i%2)*14}" stroke="#111" stroke-width="5" stroke-linecap="round"/>' for i in range(7)),T(0.9),e1,430,560,110,140,7,"fade",0.1)
tw(f'tl.to("#{vib}i",{{x:6,duration:0.05,repeat:24,yoyo:true}},{r3(T(0.9))});')
c1=circ('back_flex_bi',T(1.4),e1,450,300,200,0.80,0.22,950,6)
l1=lab("BICEPS",T(1.5),e1,450,505,190,9,"grow",0.25); sfx('pop',T(1.4))
# =========================== 2. CURL / TRACTIONS (volet gris) ===========================
e2=T(5.6)
gr=clip('<div style="width:1080px;height:1920px;background:#9b9595"></div>',T(3.45),e2+0.3,1,"left:0;top:0;")
wh=clip(f'<svg width="1080" height="1920"><polygon points="{X(-60)},{Y(560)} {X(940)},{Y(1420)} {X(940)},1920 {X(-60)},1920" fill="#fff"/></svg>',T(3.45),e2+0.3,1,"left:0;top:0;")
tw(f'tl.fromTo("#{wh}i",{{x:900,y:-600}},{{x:0,y:0,duration:0.35,ease:"power2.out"}},{r3(T(3.45))});'); sfx('whoosh-short',T(3.45))
cu=img('curl',T(3.45),e2+0.3,-90,830,780,3,"left",0.35)
ph=img('dead_hang',T(4.4),e2+0.3,330,120,560,3,"down",0.35); sfx('whoosh-short',T(4.4))
for k in (gr,wh,cu,ph): out(k,e2+0.3,0.35)
# =========================== 3. BICEPS gros plan ===========================
e3=T(7.45)
bc=img('biceps_close',e2,e3,-40,300,700,3,"fade",0.35)
bcr=img('biceps_close_bi',e2,T(9.45),-40,300,700,4,"fade",0.35)
l2=lab("BICEPS",T(5.9),e3,490,488,430,9,"ghost",0.3)
out(l2,e3,0.05)
# =========================== 4. 30 % (fond noir) ===========================
e4=T(9.45)
bk=clip('<div style="width:1080px;height:1920px;background:#000"></div>',e3,e4,1,"left:0;top:0;")
move(bcr,e3,40,100,1,0.25)
p30=txt("30%",e3,e4,444,505,840,"t wt",9,"grow",0.25); sfx('pop',e3,0.3)
# =========================== 5. MASSIFS (loupe biceps) ===========================
e5=T(11.45)
c2=circ('biceps_close_bi',e4,e5+0.4,444,878,172,0.50,0.36,430,6,anim="grow",d=0.3)
move(c2,T(10.0),0,0,1.4,0.35,"50% 50%")
ma=txt("MASSIFS",T(10.5),e5,444,500,570,anim="type",d=0.35)
move(c2,e5,330,-600,1,0.4,"50% 50%"); out(c2,e5+0.4,0.1)
out(ma,e5,0.1)
# =========================== 6. 3 PARTIES (profil) ===========================
e6=T(13.45)
sf=img('side_flex',e5,e6,110,500,620,3,"up",0.4); sfx('whoosh-short',e5)
sfc=img('side_flex_tf',T(12.4),e6,110,500,620,4,"fade",0.1)
tw(f'tl.set("#{sfc}i",{{opacity:0}},{r3(T(12.7))});tl.set("#{sfc}i",{{opacity:1}},{r3(T(12.9))});')
n3=txt("3",T(12.4),e6,444,263,190,"t big",anim="ghost",d=0.4)
pa=txt("PARTIES",T(12.4),e6,444,475,530,anim="ghost",d=0.6)
for k in (sf,sfc,n3,pa): out(k,e6,0.05)
# =========================== 7. BICEPS / TRICEPS / AVANT-BRAS ===========================
e7=T(16.45)
r1=circ('biceps_close_bi',e6,e7,241,369,165,0.55,0.30,430,6,anim="left",d=0.3)
b1=lab("BICEPS",e6,e7,622,369,232,9,"left",0.35)
r2=circ('side_flex_t',T(14.4),e7,630,867,160,0.25,0.58,430,6,anim="right",d=0.3)
b2=lab("TRICEPS",T(14.6),e7,232,867,232,9,"ghost",0.3); sfx('whoosh-short',T(14.4))
r3_=circ('side_flex_fa',T(15.4),e7,170,1387,160,0.64,0.80,500,6,anim="left",d=0.3)
b3=lab("AVANT-BRAS",T(15.6),e7,545,1387,300,9,"ghost",0.3); sfx('whoosh-short',T(15.4))
for k in (r1,b1,r2,b2,r3_,b3): out(k,e7,0.05)
# =========================== 8. 3 SEULS EXERCICES (main) ===========================
e8=T(19.45)
hd=img('hand_three',e7,e8,185,650,520,3,"ghost",0.5)
s3=txt("3",T(16.9),e8,444,220,170,"t big",anim="type",d=0.2)
s4=txt("SEULS",T(17.0),e8,444,402,275,anim="type",d=0.25)
s5=txt("EXERCICES",T(17.2),e8,444,560,700,anim="type",d=0.35)
for k in (hd,s3,s4,s5): out(k,e8,0.05)
# =========================== 9. #1 TRACTIONS SUPINATION ===========================
e9=T(21.45)
h1=txt("#1",e8,e9,444,705,300,"t big",anim="ghost",d=0.35)
h1b=txt("TRACTIONS<br>SUPINATION",T(19.9),e9,444,965,445,"t sm",anim="ghost",d=0.3,ref="SUPINATION")
for k in (h1,h1b): out(k,e9,0.05)
# =========================== 10-11. TRACTIONS ===========================
e11=T(33.45)
HW=980; HX=-46; HY=700
hl=img('hang_low',e9,T(24.0),HX,HY,HW,3,"up",0.45); sfx('whoosh-short',e9)
da=dashes(T(22.4),T(24.0),150,700,555)
hh=img('hang_low_h',T(23.3),T(24.0),HX,HY,HW,4,"fade",0.25)
AN=json.load(open('ana/anim.json'))
def vid(name,s,d,z=4,tf=''): EL.append(f'<video id="{nid("v")}" class="clip" muted playsinline src="assets/{name}.mp4" data-start="{r3(s)}" data-duration="{r3(d)}" data-track-index="{20+N[0]%3}" style="position:absolute;z-index:{z};left:0;top:0;width:1080px;height:1920px;mix-blend-mode:multiply;{tf}"></video>')
vid('pull_anim',*AN['pull'],tf='transform-origin:50% 0;transform:translateY(14px) scale(0.985);')
t1=tri(T(25.0),T(26.9),200,560,160,-20)
ct=txt("CONTRÔLEZ",T(26.9),T(28.3),444,522,735,anim="ghost",d=0.35)
hl2=img('hang_low',AN['pull'][0]+AN['pull'][1],e11,HX,HY,HW,3)
hb=img('hang_low_bi',T(30.4),e11,HX,HY,HW,4,"fade",0.3)
hbf=img('hang_low_bifa',T(31.4),e11,HX,HY,HW,5,"fade",0.3)
fl=clip('<img src="assets/p/fire.png" style="width:100%">',T(31.9),e11,6,f"left:{X(290)}px;top:{Y(880)}px;width:{L(310)}px;"); anim_(fl,T(31.9),"grow",0.3)
tw(f'tl.to("#{fl}i",{{scaleY:1.08,transformOrigin:"50% 100%",duration:0.18,repeat:6,yoyo:true}},{r3(T(32.2))});')
br=txt("BRÛLER",T(31.9),e11,444,490,750,anim="ghost",d=0.4); sfx('sparkle',T(31.9),0.2)
for k in (hl2,hb,hbf,fl,br): out(k,e11,0.05)
# =========================== 12. #2 POMPES DIAMANT ===========================
e12=T(34.95)
h2=txt("#2",e11,e12,444,690,300,"t big",anim="ghost",d=0.35)
h2b=txt("POMPES<br>DIAMANT",T(33.95),e12,444,970,340,"t sm",anim="ghost",d=0.3,ref="DIAMANT")
for k in (h2,h2b): out(k,e12,0.05)
# =========================== 13-15. POMPES ===========================
e15=T(42.0)
PUW=600; PUX=150; PUY=720; HEADX=745; HEADY=1110
pu=clip('<img src="assets/push_top_d.png" style="width:1080px;height:1920px;display:block">',e12,T(38.45),3,"left:0;top:0;width:1080px;height:1920px;mix-blend-mode:multiply;"); anim_(pu,e12,"right",0.3); sfx('whoosh-short',e12)

dm=circ('diamond',T(35.45),T(37.6),446,569,328,0.50,0.62,820,6,bg="#fff",bw=9,anim="grow",d=0.3)
out(dm,T(37.6),0.3)
dl=svg('<line x1="0" y1="60" x2="330" y2="0" stroke="#0b0b0b" stroke-width="8" stroke-dasharray="24 14"/>',T(37.9),T(38.6),380,750,330,60,7,"type",0.3)
vid('push_anim',*AN['push'],z=3,tf='transform-origin:50% 0;transform:translateY(12px) scale(0.985);')
cl=txt("CONTRÔLANT",T(39.45),T(41.45),444,660,720,anim="ghost",d=0.35)
t2=tri(T(40.3),T(41.45),HEADX,HEADY,70,180)
# =========================== 16. #1 VARIANTE (profil, triceps) ===========================
e16=T(45.45)
vid('push_loop',*AN['loop'],z=4,tf=f'transform-origin:50% 0;transform:translateY(-{L(100)}px) scale(0.72);')
sv=img('side_flex',e15,e16,140,760,620,3,"up",0.45)
svt=img('side_flex_t',T(44.95),e16,140,760,620,4,"fade",0.3)
v1=txt("#1",T(42.95),e16,444,297,296,"t big",anim="ghost",d=0.3)
v2=txt("VARIANTE",T(43.0),e16,444,458,570,anim="type",d=0.4)
for k in (sv,svt,v1,v2): out(k,e16,0.05)
# =========================== 17. #3 TOWEL HANG ===========================
e17=T(47.45)
h3=txt("#3",T(45.95),e17,444,705,300,"t big",anim="ghost",d=0.35)
h3b=txt("TOWEL<br>HANG",T(46.45),e17,444,964,254,"t sm",anim="ghost",d=0.3,ref="TOWEL")
for k in (h3,h3b): out(k,e17,0.05)
# =========================== 18. DEAD HANG ===========================
e18=T(49.45)
dh=img('dead_hang',e17,e18,-131,640,1150,3,"up",0.35); sfx('whoosh-short',e17)
move(dh,T(47.95),0,-130,1,0.3)
dt=txt("DEAD<br>HANG",T(47.95),e18,444,255,520,anim="ghost",d=0.3,ref="HANG")
TMW=820
tm1=timer([(e17,'00:00'),(T(48.45),'00:01')],e18,444,1153,830)
for k in [dh,dt]+tm1: tw(f'tl.to("#{k}i",{{x:-1100,duration:0.4,ease:"power2.in"}},{r3(T(49.05))});')
# =========================== 19. TOWEL HANG (gros plan) ===========================
e19=T(51.45)
TCW=900
tc=clip(f'<div style="width:{L(888)}px;height:{L(1200)}px;overflow:hidden;position:relative"><img src="assets/p/towel_full.png" style="position:absolute;left:{L((888-TCW)/2)}px;top:0;width:{L(TCW)}px"></div>',T(49.05),e19,3,f"left:{X(0)}px;top:{Y(470)}px;")
anim_(tc,T(49.05),"right",0.4)
tt_=txt("TOWEL<br>HANG",T(49.45),e19,444,255,520,"t red",anim="ghost",d=0.3,ref="HANG")
tm2=timer([(T(49.45),'00:00'),(T(50.0),'00:01'),(T(50.9),'00:02')],e19,444,1196,830)
t3=tri(T(50.45),e19,93,729,80,90); t4=tri(T(50.45),e19,790,729,80,-90)
for k in [tc,tt_,t3,t4]+tm2: out(k,e19,0.05)
# =========================== 20. SERVIETTES -> SUSPENDU ===========================
e20=T(58.45)
TFW=640; TFX=124; TFY=335
tb=img('towels_bar',e19,T(53.9),TFX-6,TFY,TFW*1.02,3,"fade",0.3)
tf=img('towel_full',T(53.45),e20,TFX,TFY,TFW,4,"fade",0.6)
move(tf,T(55.4),0,25,0.72,0.4,"50% 0%")
tfa=img('towel_full_fa',T(55.95),e20,TFX,TFY,TFW,5,"fade",0.3)
move(tfa,T(55.4),0,25,0.72,0.0,"50% 0%")
w1=txt("TOUT",T(57.45),e20,444,547,520,"t big",z=2,anim="ghost",d=0.2)
w2=txt("VOTRE",T(57.75),e20,444,870,560,"t big",z=2,anim="ghost",d=0.2)
w3=txt("POIDS",T(58.0),e20,444,1210,560,"t big",z=2,anim="ghost",d=0.2)
for k in (tb,tf,tfa,w1,w2,w3): out(k,e20,0.05)
# =========================== 21. CHRONO + POINTEUR + AVANT-BRAS ===========================
e21=MW('enregistrez')-0.05
ts=img('towel_full_fa',e20,e21,374,100,300,3,"fade",0.15)
tm3=timer([(e20,'00:03'),(T(59.4),'00:04'),(T(60.4),'00:05'),(T(61.3),'00:06'),(T(62.1),'00:07'),(T(62.9),'00:08')],e21,444,547,571)
po=img('pointing',e20,T(61.45),-70,620,760,4,"left",0.3); sfx('whoosh-short',e20)
fa=img('forearms',T(61.45),e21,150,820,760,4,"right",0.3)
faf=img('forearms_fa',T(61.95),e21,150,820,760,5,"fade",0.3)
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
