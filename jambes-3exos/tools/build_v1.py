# Génère hf/index.html : copie à l'identique de la réf « 3 exercices jambes » (calisthenicsbonhomme).
# usage: python3 -I tools/build.py ana/anchors.json [voix.wav] [clip_pistol.mp4]
# Coordonnées en px ÉCRAN de la réf (888 de large) -> reel 1080x1920 (affiché « cover » 990x1760, rogné 51 px).
import json,sys,os
from PIL import Image
A=json.load(open(sys.argv[1])); VOICE=sys.argv[2] if len(sys.argv)>2 and sys.argv[2]!='-' else None
CLIP=sys.argv[3] if len(sys.argv)>3 else None
def a(k): return A[k]
END=round(A['end'],3)
SC=0.9167
def X(x): return round((x+51)/SC)
def Y(y): return round(y/SC)
def L(v): return round(v/SC)
EL=[];TW=[];AU=[];N=[0]
def nid(p): N[0]+=1; return f"{p}{N[0]}"
def r3(v): return round(v,3)
def clip(html,s,e,z=2,style=""):
    i=nid("e")
    EL.append(f'<div id="{i}" class="clip" data-start="{r3(s)}" data-duration="{r3(max(e-s,0.04))}" data-track-index="{z}" style="position:absolute;z-index:{z};{style}"><div class="in" id="{i}i">{html}</div></div>')
    return i
def tw(x): TW.append(x)
LAST=[-9]
def sfx(name,t,vol=0.3):
    if t-LAST[0]<0.15: return
    LAST[0]=t; k=len(AU)
    AU.append(f'<audio id="sfx{k}" class="clip" data-start="{r3(t)}" data-duration="1.0" data-track-index="{100+k%4}" data-volume="{vol}" src="assets/sfx/{name}.mp3"></audio>')
SZ={}
def size(n):
    if n not in SZ: SZ[n]=Image.open(f'hf/assets/p/{n}.png').size
    return SZ[n]
def hgt(n,w): W,H=size(n); return w*H/W
# ---------- primitives ----------
def txt(t,s,e,cx,cy,fs,cls="t",z=6,anim="ghost"):
    """texte centré sur (cx,cy) écran, taille fs (px écran)"""
    i=clip(f'<div class="{cls}" style="font-size:{L(fs*1.04)}px">{t}</div>',s,e,z,f"left:{X(cx)}px;top:{Y(cy)}px;transform:translate(-50%,-50%);")
    if anim=="ghost": ghost(i,s)
    elif anim=="pop": pop(i,s)
    return i
def img(n,s,e,x0,y0,w,z=3,extra=""):
    return clip(f'<img src="assets/p/{n}.png" style="width:100%;display:block">{extra}',s,e,z,f"left:{X(x0)}px;top:{Y(y0)}px;width:{L(w)}px;")
def ghost(i,s,d=0.35):  # apparition gris clair -> noir (réf)
    tw(f'tl.fromTo("#{i}i",{{opacity:0.25,filter:"brightness(2.2)"}},{{opacity:1,filter:"brightness(1)",duration:{d}}},{r3(s)});')
def pop(i,s,d=0.3): tw(f'tl.fromTo("#{i}i",{{scale:0.2,opacity:0}},{{scale:1,opacity:1,duration:{d},ease:"back.out(1.6)"}},{r3(s)});')
def fadein(i,s,d=0.25): tw(f'tl.fromTo("#{i}i",{{opacity:0}},{{opacity:1,duration:{d}}},{r3(s)});')
def out(i,t,d=0.2): tw(f'tl.to("#{i}i",{{opacity:0,duration:{d}}},{r3(t-d)});')
def slide(i,s,dx=0,dy=0,d=0.35,ease="power3.out"):
    tw(f'tl.fromTo("#{i}i",{{x:{L(dx)},y:{L(dy)}}},{{x:0,y:0,duration:{d},ease:"{ease}"}},{r3(s)});')
def move(i,t,x=0,y=0,sc=1,d=0.4,origin="0 0"):
    tw(f'tl.to("#{i}i",{{x:{L(x)},y:{L(y)},scale:{sc},transformOrigin:"{origin}",duration:{d},ease:"power2.inOut"}},{r3(t)});')
def lines(segs,s,e,z=5,w=3.2,dash=False,d=0.35):
    """traits fins noirs (px écran) qui se dessinent"""
    ps=''.join(f'<path d="M{X(x1)} {Y(y1)} L{X(x2)} {Y(y2)}" pathLength="1"/>' for x1,y1,x2,y2 in segs)
    i=clip(f'<svg width="1080" height="1920" viewBox="0 0 1080 1920"><g fill="none" stroke="#111" stroke-width="{L(w)}" stroke-linecap="round" stroke-dasharray="1" stroke-dashoffset="1" class="ln">{ps}</g></svg>',s,e,z,"left:0;top:0;")
    tw(f'tl.to("#{i}i .ln",{{strokeDashoffset:0,duration:{d},ease:"power2.out"}},{r3(s)});')
    return i
def lbl(t,s,e,cx,cy,seg,fs=34):
    """étiquette muscle + trait vers le muscle"""
    l=lines([seg],s,e,5,2.6); i=txt(t,s,e,cx,cy,fs,"t lb"); sfx('click-soft',s,0.25); return [l,i]
def P(n,x0,y0,w,fx,fy): W,H=size(n); return (x0+w*fx, y0+w*H/W*fy)
H=lambda n,w: hgt(n,w)

# ================= 1. ACCROCHE =================
e1=a('trompe')
t1=txt("TU CROIS",a('hook'),e1,444,206,72,"t",6,"pop")
t2=txt("IMPOSSIBLE",a('impossible'),e1,444,348,108,"t",6,"pop")
bw=930; bu=img('bust',a('hook'),e1,-169,745,bw,3)
slide(bu,a('hook'),0,300,0.4)
move(t1,a('stand_in'),0,-92,0.8,0.35,"50% 50%"); move(t2,a('stand_in'),0,-124,0.78,0.35,"50% 50%")
move(bu,a('stand_in'),-87,72,0.75,0.4)
sw=328; st=img('stand',a('stand_in'),e1,480,266,sw,4); slide(st,a('stand_in'),520,-200,0.4); sfx('whoosh-short',a('stand_in'))
m1=txt("MUSCLÉES",a('muscles'),e1,262,543,86)
m2=txt("PUISSANTES",a('puissantes'),e1,210,756,86); slide(m2,a('puissantes'),-300,0,0.3)
q=txt("?",a('quest'),e1,388,1012,96,"t",6,"pop")
v=lines([(568,1172,647,1367),(772,1160,647,1367)],a('poids1'),e1,5,3.2)
pc=txt("POIDS<br>DU CORPS",a('poids1')+0.1,e1,650,1488,66,"t it")
for k in (t1,t2,bu,st,m1,m2,q,v,pc): out(k,e1,0.12)
# ================= 2. ALORS LÀ, TU TE TROMPES =================
e2=a('salle_in')
s1=txt("Alors là,",a('trompe'),e2,444,786,56,"serif",6,"fade"); fadein(s1,a('trompe'),0.15)
s2=txt("TU TE TROMPES",a('trompe2'),e2,444,840,56,"serif",6,"fade"); fadein(s2,a('trompe2'),0.15)
# ================= 3. SALLE / CHARGES / SOLIDES =================
e3=a('scale')
pw=780; po=img('point',a('salle_in'),e3,240-0.10*pw,970,pw,4)
slide(po,a('salle_in'),0,700,0.45); sfx('whoosh-short',a('salle_in'))
tw(f'tl.to("#{po}i",{{x:{L(150)},y:{L(-50)},duration:{r3(a("solides_in")-a("salle_in")-0.5)},ease:"none"}},{r3(a("salle_in")+0.45)});')
move(po,a('solides_in'),150,90,1,0.45)
pr=img('press',a('salle_in')+0.15,a('solides_in'),100,455,290,3); pop(pr,a('salle_in')+0.15,0.35)
sa=txt("SALLE",a('salle_txt'),a('solides_in'),200,401,52)
ch=txt("CHARGES<br>LOURDES",a('charges'),a('solides_in'),667,431,50)
def plate(kg,cx,cy,r,t):
    i=clip(f'<div class="plate" style="width:{L(2*r)}px;height:{L(2*r)}px"><span style="font-size:{L(r*0.62)}px">{kg}<small>kg</small></span></div>',t,a('solides_in'),4,f"left:{X(cx-r)}px;top:{Y(cy-r)}px;")
    pop(i,t,0.3); return i
pl=[plate(10,675,557,68,a('charges')+0.15),plate(20,600,700,68,a('charges')+0.3),plate(30,760,680,68,a('charges')+0.45)]
for k in [pr,sa,ch]+pl: out(k,a('solides_in'),0.15)
so=img('stand',a('solides_in'),e3,344,344,200,3); slide(so,a('solides_in'),0,-500,0.4); sfx('whoosh-short',a('solides_in'))
sot=txt("SOLIDES",a('solides_txt'),e3,444,809,72,"t wo")
for k in (po,so,sot): out(k,e3,0.15)
# ================= 4. POIDS DU CORPS -> JAMBES =================
e4=a('three')
scw=340; sc=img('scale',a('scale'),e4,444-scw/2,337,scw,3)
slide(sc,a('scale'),-500,0,0.45); sfx('whoosh-short',a('scale'))
pd=txt("POIDS DU CORPS",a('poids2'),e4,444,1086,66)
move(sc,a('shrink'),(scw-170)/2,-89,0.5,0.4)
move(pd,a('shrink'),0,-394,0.55,0.4,"50% 50%")
ar=clip(f'<svg width="{L(70)}" height="{L(160)}" viewBox="0 0 70 160"><path d="M22 4 H48 V100 H66 L35 154 L4 100 H22 Z" fill="#fff" stroke="#333" stroke-width="4" stroke-linejoin="round"/></svg>',a('arrow'),e4,4,f"left:{X(444-35)}px;top:{Y(781)}px;")
tw(f'tl.fromTo("#{ar}i",{{opacity:0,y:-40}},{{opacity:1,y:0,duration:0.3}},{a("arrow")});')
# jambes = bas du dessin « stand » (short -> pieds)
SW,SH=size('stand'); lw=205; cut=0.40
lg=clip(f'<div style="width:{L(lw)}px;height:{L(lw*SH/SW*(1-cut))}px;overflow:hidden;position:relative"><img src="assets/p/stand.png" style="position:absolute;left:0;top:-{L(lw*SH/SW*cut)}px;width:100%"></div>',a('arrow')+0.15,e4,3,f"left:{X(444-lw/2)}px;top:{Y(1000)}px;")
pop(lg,a('arrow')+0.15,0.35); sfx('pop',a('arrow')+0.15,0.25)
mu=txt("MUSCLÉES",a('musc2'),e4,444,1154,52,"t wo")
dc=txt("DESSINÉES",a('correct'),e4,444,1243,52,"t wo")
for k in (sc,pd,ar,lg,mu,dc): out(k,e4,0.15)
# ================= 5. 3 EXERCICES JAMBES =================
e5=a('n1')
ex=txt("3 EXERCICES<br>JAMBES",a('three'),e5,444,850,98,"t",6,"pop"); out(ex,e5,0.15); sfx('whoosh-short',a('three'))
# ================= 6. PISTOL SQUAT =================
e6=a('n2')
ti=txt("1. PISTOL SQUAT",a('n1'),e6,444,195,72); sfx('whoosh-short',a('n1'))
if CLIP:  # vidéo user = clip HF (lecture synchro), animée comme la boîte
    EL.append(f'<video id="vpis" class="clip" muted playsinline src="assets/{os.path.basename(CLIP)}" data-start="{a("n1")}" data-duration="{r3(a("pistol")+0.4-a("n1"))}" data-track-index="20" style="position:absolute;z-index:4;left:{X(46)}px;top:{Y(646)}px;width:{L(795)}px;height:{L(444)}px;object-fit:cover;border-radius:{L(26)}px"></video>')
    vb='vpis'; TW.append(f'tl.fromTo("#vpis",{{scale:0.25,transformOrigin:"50% 50%"}},{{scale:1,duration:0.7,ease:"power2.out"}},{a("n1")});')
    TW.append(f'tl.to("#vpis",{{y:{L(-200)},scale:0.3,transformOrigin:"50% 0%",duration:0.4,ease:"power2.inOut"}},{a("pistol")});tl.to("#vpis",{{opacity:0,duration:0.35}},{r3(a("pistol")+0.05)});')
else:
    vb=clip(f'<div class="vbox"><div class="ph"><img src="assets/p/pistol.png"><span>TA VIDÉO<br>PISTOL SQUAT</span></div></div>',a('n1'),a('pistol')+0.4,4,f"left:{X(46)}px;top:{Y(646)}px;")
    tw(f'tl.fromTo("#{vb}i",{{scale:0.25,transformOrigin:"50% 50%"}},{{scale:1,duration:0.7,ease:"power2.out"}},{a("n1")});')
cp=txt("COMPLET",a('complet'),a('pistol')+0.4,444,568,72)
ef=txt("EFFICACE",a('efficace'),a('pistol')+0.4,444,1150,72)
for k in ((cp,ef) if CLIP else (vb,cp,ef)): move(k,a('pistol'),0,-200,0.3,0.4,"50% 0%"); out(k,a('pistol')+0.4,0.35)
# perso pistol + étiquettes (groupe qui rétrécit à TOTALITÉ)
pw2=300; px0=444-pw2/2; py0=586
G=[];GT=[]
def gimg(n,x0,y0,w): G.append(f'<img class="gpi" src="assets/p/{n}.png" style="position:absolute;left:{X(x0)}px;top:{Y(y0)}px;width:{L(w)}px">')
def gl(k,seg,t):
    x1,y1,x2,y2=seg; G.append(f'<svg class="g{k}" style="position:absolute;left:0;top:0" width="1080" height="1920"><path d="M{X(x1)} {Y(y1)} L{X(x2)} {Y(y2)}" pathLength="1" fill="none" stroke="#111" stroke-width="{L(2.6)}" stroke-dasharray="1" stroke-dashoffset="1"/></svg>')
def gt(k,t,cx,cy,fs=34): G.append(f'<div class="g{k} t lb" style="position:absolute;left:{X(cx)}px;top:{Y(cy)}px;transform:translate(-50%,-50%);font-size:{L(fs*1.04)}px">{t}</div>')
pw2=250; px0=444-pw2/2; py0=575
gimg('pistol',px0,py0,pw2)
def pp(fx,fy): return P('pistol',px0,py0,pw2,fx,fy)
for k,(t,key,(lx,ly),(fx,fy)) in enumerate([("QUADRICEPS",'quad',(213,1118),(0.78,0.51)),("FESSIERS",'fess',(160,795),(0.18,0.50)),
    ("ISCHIOS<br>JAMBIERS",'isch',(142,966),(0.27,0.66)),("MOLLETS",'moll',(300,1400),(0.27,0.80)),("CHEVILLES",'chev',(700,1330),(0.33,0.94))]):
    mx,my=pp(fx,fy); gl(k,(lx+(55 if lx<444 else -55),ly,mx,my),a(key)); gt(k,t,lx,ly); GT.append((k,a(key)))
pi=clip(''.join(G),a('pistol'),e6,3,"left:0;top:0;width:1080px;height:1920px;")
fadein(pi,a('pistol'),0.35)
for k,t in GT:
    tw(f'tl.set("#{pi}i .g{k}",{{opacity:0}},{a("pistol")});tl.fromTo("#{pi}i div.g{k}",{{opacity:0.25,filter:"brightness(2.2)"}},{{opacity:1,filter:"brightness(1)",duration:0.35}},{r3(t)});tl.set("#{pi}i svg.g{k}",{{opacity:1}},{r3(t)});tl.to("#{pi}i svg.g{k} path",{{strokeDashoffset:0,duration:0.35}},{r3(t)});')
    sfx('click-soft',t,0.25)
to=txt("TOTALITÉ",a('total'),a('compl'),444,582,124,"t",7,"pop")
tw(f'tl.to("#{pi}i",{{scale:0.62,transformOrigin:"{X(444)}px {Y(1172)}px",duration:0.4,ease:"power2.inOut"}},{a("total")});')
for k,_ in GT: tw(f'tl.to("#{pi}i .g{k}",{{opacity:0,duration:0.25}},{r3(a("compl")-0.25)});')
out(to,a('compl'),0.25)
tw(f'tl.to("#{pi}i",{{scale:1,duration:0.4,ease:"power2.inOut"}},{a("compl")});')
co=txt("COMPLIQUÉ",a('compl'),e6,444,515,72)
fx1,fy1=pp(0.30,0.88)
fo=lines([(fx1,fy1,277,1215)],a('force'),e6,5,2.6); fot=txt("FORCE",a('force'),e6,277,1250,34,"t lb")
eq=lines([(fx1+8,fy1,596,1205)],a('equi'),e6,5,2.6); eqt=txt("ÉQUILIBRE",a('equi'),e6,596,1240,34,"t lb")
for k in (ti,pi,co,fo,fot,eq,eqt): out(k,e6,0.15)
# ================= 7. SQUAT SAUTÉ =================
e7=a('n3')
t7=txt("2. SQUAT SAUTÉ",a('n2'),e7,444,197,72); sfx('whoosh-short',a('n2'))
sqw=330; sqx=444-sqw/2; sqy=1040-H('squat',sqw)
jw=205; jx=444-jw/2; jy=1110-H('jump',jw)
SQ=clip(f'<img src="assets/p/squat.png" style="width:100%;display:block">',a('n2'),a('jump_static')+0.3,3,f"left:{X(sqx)}px;top:{Y(sqy)}px;width:{L(sqw)}px;")
JP=clip(f'<img src="assets/p/jump.png" style="width:100%;display:block">',a('n2'),e7,3,f"left:{X(jx)}px;top:{Y(jy)}px;width:{L(jw)}px;")
GH=clip(f'<img src="assets/p/jump.png" style="width:100%;display:block">',a('n2'),a('sq_static'),2,f"left:{X(jx)}px;top:{Y(jy)}px;width:{L(jw)}px;")
tw(f'tl.set("#{JP}i",{{opacity:0}},{a("n2")});tl.set("#{GH}i",{{opacity:0}},{a("n2")});')
# boucle squat <-> saut avec traînée fantôme (réf)
t=a('n2'); per=0.8; up=False
tw(f'tl.fromTo("#{SQ}i",{{opacity:0.3}},{{opacity:1,duration:0.3}},{r3(t)});')
t+=0.35
while t+per/2<=a('sq_static'):
    tw(f'tl.to("#{SQ}i",{{opacity:0.25,duration:0.12}},{r3(t)});tl.fromTo("#{JP}i",{{opacity:0,y:{L(90)}}},{{opacity:1,y:0,duration:0.28,ease:"power2.out"}},{r3(t)});tl.set("#{GH}i",{{opacity:0}},{r3(t)});')
    tw(f'tl.to("#{SQ}i",{{opacity:0,duration:0.15}},{r3(t+0.2)});')
    t2_=t+per/2
    tw(f'tl.to("#{JP}i",{{opacity:0,y:{L(90)},duration:0.28,ease:"power2.in"}},{r3(t2_)});tl.fromTo("#{GH}i",{{opacity:0.35}},{{opacity:0,duration:0.45}},{r3(t2_)});tl.fromTo("#{SQ}i",{{opacity:0.3}},{{opacity:1,duration:0.3}},{r3(t2_+0.05)});')
    sfx('whoosh-short',t,0.18); t+=per
tw(f'tl.set("#{JP}i",{{opacity:0,y:0}},{a("sq_static")});tl.set("#{SQ}i",{{opacity:1}},{a("sq_static")});')
cl=P('squat',sqx,sqy,sqw,0.24,0.80); cr=P('squat',sqx,sqy,sqw,0.80,0.80)
sl=lines([(cl[0],cl[1],170,1065),(cl[0]+6,cl[1]+20,235,1150),(cr[0],cr[1],690,1065),(cr[0]-6,cr[1]+20,640,1150)],a('lines'),a('jump_static'),5,2.6,d=0.5)
it=txt("INTÉRESSANT",a('inter'),a('jump_static'),444,690,96,"t",7)
tw(f'tl.to("#{it}i",{{opacity:0.25,duration:0.3}},{r3(a("inter")+1.0)});')
for k in (sl,it): out(k,a('jump_static'),0.2)
tw(f'tl.to("#{SQ}i",{{opacity:0,duration:0.25}},{a("jump_static")});tl.fromTo("#{JP}i",{{opacity:0.25,y:{L(80)}}},{{opacity:1,y:0,duration:0.4,ease:"power2.out"}},{a("jump_static")});')
c1=P('jump',jx,jy,jw,0.33,0.80); c2=P('jump',jx,jy,jw,0.70,0.80)
ml=lines([(c1[0],c1[1],476,1270),(c2[0],c2[1],482,1270)],a('moll2'),e7,5,2.6); mo=txt("MOLLETS",a('moll2'),e7,476,1306,52)
xp=txt("EXPLOSIVITÉ",a('explo'),e7,195,756,44); pu=txt("PUISSANCE",a('puiss'),e7,700,756,44)
for k in (t7,JP,ml,mo,xp,pu): out(k,e7,0.15)
# ================= 8. CHAISE MURALE =================
e8=a('cta')
t8=txt("3. CHAISE MURALE",a('n3'),e8,444,195,72); sfx('whoosh-short',a('n3'))
ww=430; wx=444-ww/2; wy=1172-H('wall',ww)
WA=img('wall',a('n3'),e8,wx,wy,ww,3,f'<div class="red" style="left:30%;top:49%;width:52%;height:15%"></div><div class="red" style="left:62%;top:50%;width:24%;height:17%"></div>'); ghost(WA,a('n3'),0.45)
sw2=0.55
move(WA,a('wall_small'),(142-wx),(390-wy-50),0.5,0.45)
ar2=clip(f'<svg width="{L(70)}" height="{L(36)}" viewBox="0 0 70 36"><path d="M4 12 H44 V4 L66 18 L44 32 V24 H4 Z" fill="#fff" stroke="#888" stroke-width="3" stroke-linejoin="round"/></svg>',a('arrow2'),a('wall_big'),4,f"left:{X(444-35)}px;top:{Y(525)}px;"); fadein(ar2,a('arrow2'))
s2w=200; s2x=700-s2w/2; s2y=710-H('squat',s2w)
SQ2=clip(f'<img src="assets/p/squat.png" style="width:100%;display:block">',a('arrow2'),a('wall_big'),3,f"left:{X(s2x)}px;top:{Y(s2y)}px;width:{L(s2w)}px;")
j2w=115; JG=clip(f'<img src="assets/p/jump.png" style="width:100%;display:block;opacity:.35">',a('arrow2'),a('wall_big'),2,f"left:{X(700-j2w*0.5)}px;top:{Y(s2y-120)}px;width:{L(j2w)}px;")
for k in (SQ2,JG): fadein(k,a('arrow2'),0.3)
tw(f'tl.fromTo("#{JG}i",{{y:{L(60)}}},{{y:0,duration:0.4,repeat:3,yoyo:true,ease:"sine.inOut"}},{r3(a("arrow2"))});')
n1_=txt("TU N'AURAS",a('naurez'),a('wall_big'),444,923,64)
n2_=txt("LITTÉRALEMENT",a('litt'),a('wall_big'),444,1054,104)
n3_=txt("PLUS DE",a('plusde'),a('wall_big'),444,1225,146,"t",6,"pop")
n4_=txt("JAMBES",a('jambes'),a('wall_big'),444,1448,220,"t",6,"pop"); sfx('pop',a('jambes'),0.3)
for k in (ar2,SQ2,JG,n1_,n2_,n3_,n4_): out(k,a('wall_big'),0.15)
move(WA,a('wall_big'),0,0,1,0.45)
iso=txt("ISOMÉTRIQUE",a('iso'),e8,444,1262,72)
tw(f'tl.fromTo("#{WA}i .red",{{opacity:0}},{{opacity:1,duration:0.6}},{a("red")});')
hy=txt("L'HYPERTROPHIE",a('hyper'),e8,444,508,68)
for k in (t8,WA,iso,hy): out(k,e8,0.15)
# ================= 9. CTA =================
e9=END
c1_=txt("PROGRAMMES",a('cta'),e9,444,241,72); sfx('whoosh-short',a('cta'))
c2_=txt("100%",a('pct'),e9,444,444,160,"t red100",6,"pop")
c3_=txt("PERSONNALISÉS",a('perso'),e9,444,589,72)
def book(dark,x0,t):
    cls="book dk" if dark else "book"
    i=clip(f'<div class="{cls}"><div class="bt">PROGRAMME<br>100 %<br>PERSONNALISÉ</div><img src="assets/p/stand.png"><div class="bs">ALEXIS-COACHING.FR</div></div>',t,e9,4,f"left:{X(x0)}px;top:{Y(717)}px;")
    tw(f'tl.fromTo("#{i}i",{{y:{L(900)},rotation:{-8 if dark else 8}}},{{y:0,rotation:0,duration:0.55,ease:"power3.out"}},{r3(t)});'); return i
b1=book(False,89,a('cta')+0.05); b2=book(True,515,a('cta')+0.2)
ex1=txt("EXACTEMENT<br>ADAPTÉS À TON PROFIL",a('exact'),e9,444,1253,46,"t it")
bio=clip(f'<div class="bio" style="font-size:{L(50)}px">AVEC<br>LE LIEN EN BIO</div>',a('bio'),e9,7,f"left:{X(444)}px;top:{Y(1580)}px;transform:translate(-50%,-50%);")
pop(bio,a('bio'),0.35); sfx('pop',a('bio'),0.3)
for k in (c1_,c2_,c3_,b1,b2,ex1,bio): move(k,a('endout'),0,0,0.2,0.4,"50% 50%")
for k in (c1_,c2_,c3_,b1,b2,ex1,bio): out(k,e9-0.02,0.2)

voice=f'<audio id="voix" class="clip" data-start="0" data-duration="{END}" data-track-index="90" data-volume="1" src="assets/{os.path.basename(VOICE)}"></audio>' if VOICE else ''
html=f'''<!DOCTYPE html><html><head><meta charset="utf-8">
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
@font-face{{font-family:Anton;src:url('assets/fonts/Anton.ttf')}}
html,body{{margin:0;background:#fff}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:#fff;font-family:Anton,sans-serif}}
.t{{font-family:Anton;color:#0b0b0b;text-align:center;line-height:1.02;white-space:nowrap;text-transform:uppercase;letter-spacing:.035em}}
.t.it{{font-style:italic;transform:skewX(-8deg)}}
.t.lb{{line-height:1.05}}
.t.wo{{color:#fff;-webkit-text-stroke:{L(2.5)}px #111;paint-order:stroke fill}}
.t.red100{{color:#c8102e;letter-spacing:-2px}}
.serif{{font-family:"Liberation Serif","Times New Roman",serif;color:#111;text-align:center;white-space:nowrap}}
.plate{{border-radius:50%;background:radial-gradient(circle,#555 0 17%,#2b2b2b 18% 23%,#4a4a4a 24% 70%,#333 71%);display:flex;align-items:center;justify-content:center;box-shadow:0 4px 8px rgba(0,0,0,.35)}}
.plate span{{font-family:Anton;color:#eee;margin-top:-35%;line-height:1}} .plate small{{font-size:.45em;display:block;text-align:center}}
.vbox{{width:{L(795)}px;height:{L(444)}px;border-radius:{L(26)}px;overflow:hidden;background:#ddd}}
.ph{{position:relative;width:100%;height:100%;background:linear-gradient(#ece7e0,#c9a27a 70%,#a8754a)}}
.ph img{{position:absolute;left:8%;bottom:4%;height:92%}} .ph span{{position:absolute;right:6%;top:38%;font:{L(38)}px/1.1 Anton;color:#fff;text-align:center;-webkit-text-stroke:2px #111;paint-order:stroke fill}}
.red{{position:absolute;border-radius:50%;background:radial-gradient(closest-side,rgba(230,20,25,.85),rgba(230,20,25,.5) 60%,rgba(230,20,25,0));mix-blend-mode:multiply;opacity:0;filter:saturate(1.4)}}
.book{{position:relative;width:{L(284)}px;height:{L(383)}px;border-radius:{L(14)}px;background:#d9d9d9;box-shadow:inset {L(-10)}px 0 {L(18)}px rgba(0,0,0,.25);overflow:hidden}}
.book .bt{{position:absolute;left:0;right:0;top:{L(30)}px;font:{L(22)}px/1.1 Anton;color:#111;text-align:center}}
.book img{{position:absolute;left:50%;bottom:{L(28)}px;height:58%;transform:translateX(-50%)}}
.book .bs{{position:absolute;left:0;right:0;bottom:{L(8)}px;font:{L(12)}px Anton;color:#c8102e;text-align:center}}
.book.dk{{background:#111;padding:0}} .book.dk::before{{content:"";position:absolute;inset:{L(18)}px;background:#f4f4f4;border-radius:{L(6)}px}}
.book.dk .bt,.book.dk img,.book.dk .bs{{z-index:1}}
.bio{{background:#0b0b0b;color:#fff;font-family:Anton;text-align:center;line-height:1.05;padding:{L(8)}px {L(18)}px;border-radius:{L(6)}px;white-space:nowrap}}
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
