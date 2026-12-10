# Génère hf/index.html : copie à l'identique de la réf « 3 exercices jambes » (calisthenicsbonhomme).
# usage: python3 -I tools/build.py ana/anchors.json [voix.wav|-] [clip_pistol.mp4]
# Coordonnées en px ÉCRAN de la réf (888 de large) -> reel 1080x1920 (affiché « cover » 990x1760, rogné 51 px).
# Textes : police Nimbus Sans Narrow Bold (= Helvetica Condensed Black) ; taille calée pour que le texte DE LA RÉF
# (data-ref) ait la largeur mesurée dans la réf (data-fit) -> même corps de lettre que l'original.
import json,sys,os,html as H_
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
def P(n,x0,y0,w,fx,fy): W,H=size(n); return (x0+w*fx, y0+w*H/W*fy)
H=lambda n,w: hgt(n,w)
# ---------- primitives ----------
def anim_(i,s,anim,d=0.3):
    if anim=="ghost": tw(f'tl.fromTo("#{i}i",{{opacity:0.22}},{{opacity:1,duration:{d}}},{r3(s)});')
    elif anim=="grow": tw(f'tl.fromTo("#{i}i",{{scale:0.05}},{{scale:1,duration:{d},ease:"power2.out"}},{r3(s)});')
    elif anim=="left": tw(f'tl.fromTo("#{i}i",{{x:-1100}},{{x:0,duration:{d},ease:"power2.out"}},{r3(s)});')
    elif anim=="right": tw(f'tl.fromTo("#{i}i",{{x:1100}},{{x:0,duration:{d},ease:"power2.out"}},{r3(s)});')
    elif anim=="down": tw(f'tl.fromTo("#{i}i",{{y:-90,clipPath:"inset(100% 0 0 0)"}},{{y:0,clipPath:"inset(0% 0 0 0)",duration:{d},ease:"power2.out"}},{r3(s)});')
    elif anim=="up": tw(f'tl.fromTo("#{i}i",{{y:900}},{{y:0,duration:{d},ease:"power2.out"}},{r3(s)});')
def txt(t,s,e,cx,cy,w,ref=None,cls="t",z=6,anim="ghost",d=0.3):
    """texte centré sur (cx,cy) écran ; w = largeur écran mesurée du texte de la réf `ref` (défaut t)"""
    r=H_.escape(ref or t.replace('<br>',' '),quote=True)
    i=clip(f'<div class="{cls}" data-fit="{L(w)}" data-ref="{r}">{t}</div>',s,e,z,f"left:{X(cx)}px;top:{Y(cy)}px;transform:translate(-50%,-50%);")
    if anim: anim_(i,s,anim,d)
    return i
def img(n,s,e,x0,y0,w,z=3,anim=None,d=0.3,extra="",op=1):
    i=clip(f'<img src="assets/p/{n}.png" style="width:100%;display:block;opacity:{op}">{extra}',s,e,z,f"left:{X(x0)}px;top:{Y(y0)}px;width:{L(w)}px;")
    if anim: anim_(i,s,anim,d)
    return i
def out(i,t,d=0.15): tw(f'tl.to("#{i}i",{{opacity:0,duration:{d}}},{r3(t-d)});')
def slide_out(i,t,dx,d=0.25): tw(f'tl.to("#{i}i",{{x:{dx},duration:{d},ease:"power2.in"}},{r3(t)});')
def move(i,t,x=0,y=0,sc=1,d=0.4,origin="0 0",ease="power2.inOut"):
    tw(f'tl.to("#{i}i",{{x:{L(x)},y:{L(y)},scale:{sc},transformOrigin:"{origin}",duration:{d},ease:"{ease}"}},{r3(t)});')
def lines(segs,s,e,z=5,w=2.6,d=0.35):
    ps=''.join(f'<path d="M{X(x1)} {Y(y1)} L{X(x2)} {Y(y2)}" pathLength="1"/>' for x1,y1,x2,y2 in segs)
    i=clip(f'<svg width="1080" height="1920" viewBox="0 0 1080 1920"><g fill="none" stroke="#111" stroke-width="{L(w)}" stroke-linecap="round" stroke-dasharray="1" stroke-dashoffset="1" class="ln">{ps}</g></svg>',s,e,z,"left:0;top:0;")
    tw(f'tl.to("#{i}i .ln",{{strokeDashoffset:0,duration:{d},ease:"power2.out"}},{r3(s)});')
    return i

# ================= 1. ACCROCHE =================
e1=a('trompe')
t1=txt("TU CROIS",a('hook'),e1,444,207,461,"VOUS PENSEZ",anim="grow",d=0.2)
t2=txt("IMPOSSIBLE",a('impossible'),e1,444,348,582,anim="grow",d=0.15)
bw=1020; bu=img('bust',a('hook'),e1,-230,770,bw,3,"left",0.15)
move(t1,a('stand_in'),0,-92,0.81,0.25,"50% 50%"); move(t2,a('stand_in'),0,-124,0.81,0.25,"50% 50%")
move(bu,a('stand_in'),-40,70,0.72,0.25)
sw=360; st=img('stand',a('stand_in'),e1,485,262,sw,4,"right",0.25); sfx('whoosh-short',a('stand_in'))
m1=txt("MUSCLÉES",a('muscles'),e1,262,543,387,"MUSCLÉS",anim="left",d=0.25)
m2=txt("PUISSANTES",a('puissantes'),e1,210,756,387,"MUSCLÉS",anim="left",d=0.4)
q=txt("?",a('quest'),e1,388,1012,40,"?",anim="grow",d=0.15)
v=lines([(560,1172,647,1367),(772,1160,647,1367)],a('poids1'),e1,5,3.0,0.25)
pc=txt("POIDS<br>DU CORPS",a('poids1'),e1,650,1488,320,"DU CORPS","t it",anim="ghost",d=0.3)
for k in (t1,t2,bu,st,m1,m2,q,v,pc): out(k,e1,0.04)
# ================= 2. ALORS LÀ, TU TE TROMPES (coupes sèches) =================
e2=a('salle_in')
s1=txt("Alors là,",a('trompe'),e2,444,803,490,"VOUS VOUS TROMPEZ","serif",anim=None)
s2=txt("TU TE TROMPES",a('trompe2'),e2,444,860,490,"VOUS VOUS TROMPEZ","serif",anim=None)
# ================= 3. SALLE / CHARGES / SOLIDES =================
e3=a('scale')+0.45
pw=600; po=img('point',a('salle_in'),e3,222-0.10*pw,900,pw,4,"up",0.45); sfx('whoosh-short',a('salle_in'))
move(po,a('charges'),354,0,1,0.3)
move(po,a('solides_in'),258,219,1,0.3)
pr=img('press',a('salle_in')+0.1,a('solides_in')+0.3,122,455,205,3,"grow",0.3)
sa=txt("SALLE",a('salle_txt'),a('solides_in')+0.3,200,401,146,anim="grow",d=0.12)
ch=txt("CHARGES<br>LOURDES",a('charges'),a('solides_in')+0.3,667,431,224,"CHARGES",anim="right",d=0.3)
PL=''.join(f'<div class="plate" style="position:absolute;left:{L(cx-667-68)}px;top:{L(cy-557)}px;width:{L(122)}px;height:{L(122)}px"><span style="font-size:{L(38)}px">{kg}<small>kg</small></span></div>' for kg,cx,cy in ((10,679,494),(20,606,635),(30,762,623)))
pl=clip(f'<div style="position:relative;width:1px;height:1px">{PL}</div>',a('charges'),a('solides_in')+0.3,4,f"left:{X(667)}px;top:{Y(557)}px;")
anim_(pl,a('charges'),"right",0.3)
for k in (pr,sa): slide_out(k,a('solides_in'),-700)
for k in (ch,pl): slide_out(k,a('solides_in'),700)
so=img('stand',a('solides_in'),e3,332,345,230,3,"grow",0.4); sfx('whoosh-short',a('solides_in'))
sot=txt("SOLIDES",a('solides_txt'),e3,444,809,241,cls="t wo",anim="ghost")
for k in (po,so,sot): tw(f'tl.to("#{k}i",{{x:-1100,duration:0.4,ease:"power2.inOut"}},{r3(a("scale"))});')
# ================= 4. POIDS DU CORPS -> JAMBES =================
e4=a('three')
scw=340; sc=img('scale',a('scale'),e4,444-scw/2,337,scw,3)
tw(f'tl.fromTo("#{sc}i",{{x:1100}},{{x:0,duration:0.4,ease:"power2.inOut"}},{r3(a("scale"))});'); sfx('whoosh-short',a('scale'))
pd=txt("POIDS DU CORPS",a('poids2'),e4,444,1086,355,anim="grow",d=0.4)
move(sc,a('shrink'),(scw-170)/2,-89,0.5,0.3)
move(pd,a('shrink'),0,-394,0.82,0.3,"50% 50%")
ar=clip(f'<svg width="{L(70)}" height="{L(160)}" viewBox="0 0 70 160"><path d="M22 4 H48 V100 H66 L35 154 L4 100 H22 Z" fill="#fff" stroke="#333" stroke-width="4" stroke-linejoin="round"/></svg>',a('arrow'),e4,4,f"left:{X(444-35)}px;top:{Y(781)}px;")
tw(f'tl.fromTo("#{ar}i",{{opacity:0,y:-60}},{{opacity:1,y:0,duration:0.3}},{a("arrow")});')
SW,SH=size('stand'); lw=205; cut=0.40
lg=clip(f'<div style="width:{L(lw)}px;height:{L(lw*SH/SW*(1-cut))}px;overflow:hidden;position:relative"><img src="assets/p/stand.png" style="position:absolute;left:0;top:-{L(lw*SH/SW*cut)}px;width:100%"></div>',a('arrow')-0.1,e4,3,f"left:{X(444-lw/2)}px;top:{Y(1000)}px;")
tw(f'tl.fromTo("#{lg}i",{{scale:0.1,transformOrigin:"50% 50%"}},{{scale:1,duration:0.6,ease:"power2.out"}},{r3(a("arrow")-0.1)});')
mu=txt("MUSCLÉES",a('musc2'),e4,444,1154,213,"MUSCLÉS","t wo",anim="ghost")
dc=txt("DESSINÉES",a('correct'),e4,444,1243,277,"CORRECTES","t wo",anim="ghost")
for k in (sc,pd,ar,lg,mu,dc): out(k,e4,0.04)
# ================= 5. 3 EXERCICES JAMBES (coupe sèche) =================
e5=a('n1')
ex=txt("3 EXERCICES<br>JAMBES",a('three'),e5,444,850,497,"3 EXERCICES",anim=None); out(ex,e5,0.04)
# ================= 6. PISTOL SQUAT =================
e6=a('n2')
ti=txt("1. PISTOL SQUAT",a('n1'),e6,444,195,457,anim=None); sfx('whoosh-short',a('n1'))
if CLIP:
    EL.append(f'<video id="vpis" class="clip" muted playsinline src="assets/{os.path.basename(CLIP)}" data-start="{a("n1")}" data-duration="{r3(a("pistol")+0.4-a("n1"))}" data-track-index="20" style="position:absolute;z-index:4;left:{X(46)}px;top:{Y(646)}px;width:{L(795)}px;height:{L(444)}px;object-fit:cover;border-radius:{L(22)}px"></video>')
    VB='#vpis'
else:
    vb=clip(f'<div class="vbox"><div class="ph"><img src="assets/p/pistol.png"><span>TA VIDÉO<br>PISTOL SQUAT</span></div></div>',a('n1'),a('pistol')+0.4,4,f"left:{X(46)}px;top:{Y(646)}px;")
    VB=f'#{vb}i'
tw(f'tl.fromTo("{VB}",{{scale:0.06,transformOrigin:"50% 50%"}},{{scale:1,duration:0.9,ease:"power2.out"}},{a("n1")});')
tw(f'tl.to("{VB}",{{y:{L(-260)},scale:0.18,transformOrigin:"50% 0%",duration:0.45,ease:"power2.in"}},{a("pistol")});tl.to("{VB}",{{opacity:0,duration:0.15}},{r3(a("pistol")+0.4)});')
cp=txt("COMPLET",a('complet'),a('pistol')+0.4,444,568,327,anim="down",d=0.25)
ef=txt("EFFICACE",a('efficace'),a('pistol')+0.4,444,1150,330,anim="down",d=0.25)
move(cp,a('pistol'),0,-120,0.2,0.4,"50% 0%"); out(cp,a('pistol')+0.4,0.3); out(ef,a('pistol')+0.4,0.4)
# groupe perso + étiquettes (rétrécit à TOTALITÉ)
G=[];GT=[]
def gl(k,seg):
    x1,y1,x2,y2=seg; G.append(f'<svg class="g{k}" style="position:absolute;left:0;top:0" width="1080" height="1920"><path d="M{X(x1)} {Y(y1)} L{X(x2)} {Y(y2)}" pathLength="1" fill="none" stroke="#111" stroke-width="{L(2.4)}" stroke-dasharray="1" stroke-dashoffset="1"/></svg>')
def gt(k,t,cx,cy,w,ref=None): G.append(f'<div class="g{k} t" data-fit="{L(w)}" data-ref="{ref or t.replace("<br>"," ")}" style="position:absolute;left:{X(cx)}px;top:{Y(cy)}px;transform:translate(-50%,-50%)">{t}</div>')
pw2=265; px0=444-pw2*0.54; py0=578
G.append(f'<img class="gpi" src="assets/p/pistol.png" style="position:absolute;left:{X(px0)}px;top:{Y(py0)}px;width:{L(pw2)}px">')
def pp(fx,fy): return P('pistol',px0,py0,pw2,fx,fy)
LBS=[("QUADRICEPS",'quad',(213,1118),(0.78,0.51),231,None),("FESSIERS",'fess',(160,795),(0.18,0.50),178,None),
    ("ISCHIOS<br>JAMBIERS",'isch',(142,966),(0.27,0.66),149,"ISCHIOS"),("MOLLETS",'moll',(300,1303),(0.27,0.80),150,None),("CHEVILLES",'chev',(690,1173),(0.33,0.94),180,None)]
for k,(t,key,(lx,ly),(fx,fy),w,ref) in enumerate(LBS):
    mx,my=pp(fx,fy); gl(k,(lx+(w/2+8 if lx<444 else -w/2-8),ly,mx,my)); gt(k,t,lx,ly,w,ref); GT.append((k,a(key)))
pi=clip(''.join(G),a('pistol'),e6,3,"left:0;top:0;width:1080px;height:1920px;")
tw(f'tl.fromTo("#{pi}i",{{scale:0.08,transformOrigin:"{X(444)}px {Y(870)}px"}},{{scale:1,duration:0.5,ease:"power2.out"}},{a("pistol")});')
for k,t in GT:
    tw(f'tl.set("#{pi}i .g{k}",{{opacity:0}},{a("pistol")});tl.fromTo("#{pi}i div.g{k}",{{opacity:0.22}},{{opacity:1,duration:0.35}},{r3(t)});tl.set("#{pi}i svg.g{k}",{{opacity:1}},{r3(t)});tl.to("#{pi}i svg.g{k} path",{{strokeDashoffset:0,duration:0.3}},{r3(t)});')
to=txt("TOTALITÉ",a('total'),a('compl'),444,582,476,anim="grow",d=0.35)
tw(f'tl.to("#{pi}i",{{scale:0.6,transformOrigin:"{X(422)}px {Y(855)}px",duration:0.35,ease:"power2.inOut"}},{a("total")});')
for k,_ in GT: tw(f'tl.to("#{pi}i .g{k}",{{opacity:0.22,duration:0.2}},{r3(a("compl")-0.35)});tl.to("#{pi}i .g{k}",{{opacity:0,duration:0.1}},{r3(a("compl")-0.1)});')
tw(f'tl.to("#{to}i",{{scale:0.05,duration:0.3,ease:"power2.in"}},{r3(a("compl")-0.35)});'); out(to,a('compl'),0.05)
tw(f'tl.to("#{pi}i",{{scale:1,duration:0.35,ease:"power2.inOut"}},{r3(a("compl")-0.35)});')
co=txt("COMPLIQUÉ",a('compl'),e6,444,515,362,anim="ghost",d=0.4)
fx1,fy1=pp(0.30,0.88)
fo=lines([(fx1,fy1,277,1215)],a('force'),e6,5,2.4); fot=txt("FORCE",a('force'),e6,277,1250,117)
eq=lines([(fx1+8,fy1,596,1205)],a('equi'),e6,5,2.4); eqt=txt("ÉQUILIBRE",a('equi'),e6,596,1240,192)
for k in (ti,pi,co,fo,fot,eq,eqt): out(k,e6,0.04)
# ================= 7. SQUAT SAUTÉ (fondu enchaîné squat <-> saut, comme la réf) =================
e7=a('n3')
t7=txt("2. SQUAT SAUTÉ",a('n2'),e7,444,197,447,anim=None); sfx('whoosh-short',a('n2'))
sqw=330; sqx=444-sqw/2; sqy=1040-H('squat',sqw)
jw=363; jx=444-jw/2; jy=1105-H('jump',jw)
SQ=img('squat',a('n2'),a('jump_static')+0.7,sqx,sqy,sqw,4)
JP=img('jump',a('n2'),e7,jx,jy,jw,3)
tw(f'tl.set("#{JP}i",{{opacity:0}},{a("n2")});tl.fromTo("#{SQ}i",{{opacity:0.15}},{{opacity:1,duration:0.5}},{a("n2")});')
t=a('n2')+0.55; up=True; hold=0.25; xf=0.45
while t+xf<=a('sq_static')-0.1:
    A_,B_=(SQ,JP) if up else (JP,SQ)
    tw(f'tl.to("#{A_}i",{{opacity:0,duration:{xf},ease:"none"}},{r3(t)});tl.to("#{B_}i",{{opacity:1,duration:{xf},ease:"none"}},{r3(t)});')
    if up: sfx('whoosh-short',t,0.15)
    up=not up; t+=xf+hold
tw(f'tl.to("#{JP}i",{{opacity:0,duration:0.3}},{r3(max(t,a("sq_static")-0.3))});tl.to("#{SQ}i",{{opacity:1,duration:0.3}},{r3(max(t,a("sq_static")-0.3))});')
cl=P('squat',sqx,sqy,sqw,0.14,0.83); cr=P('squat',sqx,sqy,sqw,0.86,0.83)
sl=lines([(cl[0]+10,cl[1],170,1065),(cl[0]+18,cl[1]+25,235,1150)],a('lines'),a('inter'),5,2.4,0.4)
sr=lines([(cr[0]-10,cr[1],718,1065),(cr[0]-18,cr[1]+25,655,1150)],min(a('lines')+0.6,a('inter')-0.4),a('inter'),5,2.4,0.4)
it=txt("INTÉRESSANT",a('inter'),a('jump_static'),446,861,709,z=3,anim="grow",d=0.25)
tw(f'tl.to("#{it}i",{{opacity:0.25,duration:0.25}},{r3(a("inter")+1.6)});')
out(it,a('jump_static'),0.1)
tw(f'tl.to("#{SQ}i",{{opacity:0,duration:0.7,ease:"none"}},{a("jump_static")});tl.fromTo("#{JP}i",{{opacity:0}},{{opacity:1,duration:0.7,ease:"none"}},{a("jump_static")});')
c1=P('jump',jx,jy,jw,0.38,0.80); c2=P('jump',jx,jy,jw,0.66,0.80)
ml=lines([(c1[0],c1[1],470,1270),(c2[0],c2[1],482,1270)],max(a('jump_static')+0.3,a('moll2')-0.35),e7,5,2.4,0.4)
mo=txt("MOLLETS",a('moll2'),e7,476,1306,248)
xp=txt("EXPLOSIVITÉ",a('explo'),e7,195,756,252); pu=txt("PUISSANCE",a('puiss'),e7,700,756,252,"EXPLOSIVITÉ")
for k in (t7,JP,ml,mo,xp,pu): out(k,e7,0.04)
# ================= 8. CHAISE MURALE =================
e8=a('cta')
t8=txt("3. CHAISE MURALE",a('n3'),e8,444,195,518,anim=None); sfx('whoosh-short',a('n3'))
ww=430; wx=444-ww/2; wy=1172-H('wall',ww)
WA=img('wall',a('n3'),e8,wx,wy,ww,3,"ghost",0.7,f'<div class="red" style="left:30%;top:49%;width:52%;height:15%"></div><div class="red" style="left:62%;top:50%;width:24%;height:17%"></div>')
move(WA,a('wall_small')-0.3,(142-wx),(390-wy-50),0.5,1.3)
ar2=clip(f'<svg width="{L(70)}" height="{L(36)}" viewBox="0 0 70 36"><path d="M4 12 H44 V4 L66 18 L44 32 V24 H4 Z" fill="#fff" stroke="#888" stroke-width="3" stroke-linejoin="round"/></svg>',a('arrow2'),a('wall_big')+0.5,4,f"left:{X(444-35)}px;top:{Y(525)}px;")
anim_(ar2,a('arrow2'),"ghost",0.3)
s2w=175; s2x=708-s2w/2; s2y=729-H('squat',s2w)
j2w=200; j2x=702-j2w/2; j2y=s2y+H('squat',s2w)*0.62-H('jump',j2w)*0.66
JG=img('jump',a('arrow2'),a('wall_big')+0.5,j2x,j2y,j2w,2,op=0.3)
SQ2=img('squat',a('arrow2'),a('wall_big')+0.5,s2x,s2y,s2w,3)
for k in (JG,SQ2): anim_(k,a('arrow2'),"right",0.2)
n1_=txt("TU N'AURAS",a('naurez'),a('wall_big')+0.5,444,923,390,"VOUS N'AUREZ",anim="ghost",d=0.12)
n2_=txt("LITTÉRALEMENT",a('litt'),a('wall_big')+0.5,444,1054,671,anim="ghost",d=0.12)
n3_=txt("PLUS DE",a('plusde'),a('wall_big')+0.5,444,1225,490,anim="ghost",d=0.12)
n4_=txt("JAMBES",a('jambes'),a('wall_big')+0.5,444,1448,795,anim="grow",d=0.15); sfx('pop',a('jambes'),0.3)
for k in (ar2,SQ2,JG,n1_,n2_,n3_,n4_): tw(f'tl.to("#{k}i",{{opacity:0.15,duration:0.4}},{a("wall_big")});'); out(k,a('wall_big')+0.5,0.1)
move(WA,a('wall_big'),0,0,1,0.6)
iso=txt("ISOMÉTRIQUE",a('iso'),e8,444,1262,419,anim="ghost",d=0.4)
tw(f'tl.fromTo("#{WA}i .red",{{opacity:0}},{{opacity:1,duration:0.6}},{a("red")});')
hy=txt("L'HYPERTROPHIE",a('hyper'),e8,444,508,522,anim="ghost",d=0.4)
for k in (t8,WA,iso,hy): out(k,e8,0.04)
# ================= 9. CTA =================
e9=END
c1_=txt("PROGRAMMES",a('cta'),e9,444,235,560,"PROGRAMMMES",anim="grow",d=1.0); sfx('whoosh-short',a('cta'))
c2_=txt("100%",a('pct'),e9,444,440,295,cls="t c100",anim="grow",d=0.5)
tw(f'tl.fromTo("#{c2_}i",{{rotation:-18}},{{rotation:0,duration:0.5,ease:"power2.out"}},{r3(a("pct"))});')
c3_=txt("PERSONNALISÉS",a('perso'),e9,444,585,550,anim="grow",d=0.5)
b1=clip('<div class="card"><img src="assets/p/book1.jpg"></div>',a('cta')+0.05,e9,4,f"left:{X(85)}px;top:{Y(709)}px;"); anim_(b1,a('cta')+0.05,"up",1.1)
b2=clip('<div class="card dk"><img src="assets/p/book2.jpg"></div>',a('cta')+0.25,e9,4,f"left:{X(514)}px;top:{Y(709)}px;"); anim_(b2,a('cta')+0.25,"up",1.1)
ex1=txt("EXACTEMENT<br>ADAPTÉS À TON PROFIL",a('exact'),e9,444,1250,509,"ADAPTÉ À VOTRE PROFIL","t it",anim="ghost",d=0.35)
bio=clip(f'<div class="bio"><div class="b1"><span class="t" data-fit="{L(132)}" data-ref="AVEC">AVEC</span></div><div class="b2"><span class="t" data-fit="{L(363)}" data-ref="LE LIEN EN BIO">LE LIEN EN BIO</span></div></div>',a('bio'),e9,7,f"left:{X(444)}px;top:{Y(1580)}px;transform:translate(-50%,-50%);")
anim_(bio,a('bio'),"up",0.3); sfx('pop',a('bio'),0.3)
ALL=(c1_,c2_,c3_,b1,b2,ex1,bio)
for k in ALL: tw(f'tl.to("#{k}i",{{scale:0.03,y:{L(-120)},transformOrigin:"50% 50%",duration:0.4,ease:"power2.in"}},{a("endout")});')
for k in ALL: out(k,a('endout')+0.45,0.05)

voice=f'<audio id="voix" class="clip" data-start="0" data-duration="{END}" data-track-index="90" data-volume="1" src="assets/{os.path.basename(VOICE)}"></audio>' if VOICE else ''
html=f'''<!DOCTYPE html><html><head><meta charset="utf-8">
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
@font-face{{font-family:HC;src:url('assets/fonts/NimbusNarrowB.otf')}}
@font-face{{font-family:HCI;src:url('assets/fonts/NimbusNarrowBI.otf')}}
@font-face{{font-family:CP;src:url('assets/fonts/ChakraPetch-Bold.ttf')}}
html,body{{margin:0;background:#fff}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:#fff;font-family:HC,sans-serif}}
.t{{position:relative;top:.135em;font-family:HC;color:#0b0b0b;text-align:center;line-height:1.0;white-space:nowrap;-webkit-text-stroke:.045em #0b0b0b;paint-order:stroke fill;letter-spacing:.012em}}
.t.it{{font-family:HCI}}
.t.wo{{color:#fff;-webkit-text-stroke:.09em #1a1a1a}}
.t.c100{{font-family:CP;color:#c0161f;-webkit-text-stroke:0;letter-spacing:-.02em}}
.serif{{font-family:"Liberation Serif","Times New Roman",serif;color:#111;text-align:center;white-space:nowrap;line-height:1}}
.plate{{border-radius:50%;background:radial-gradient(circle,#666 0 14%,#2b2b2b 15% 21%,#4a4a4a 22% 68%,#383838 69% 74%,#4d4d4d 75%);display:flex;align-items:center;justify-content:center;box-shadow:0 4px 8px rgba(0,0,0,.35)}}
.plate span{{font-family:HC;color:#eee;margin-top:-38%;line-height:.9;text-align:center}} .plate small{{font-size:.45em;display:block}}
.vbox{{width:{L(795)}px;height:{L(444)}px;border-radius:{L(22)}px;overflow:hidden;background:#ddd}}
.ph{{position:relative;width:100%;height:100%;background:linear-gradient(#ece7e0,#c9a27a 70%,#a8754a)}}
.ph img{{position:absolute;left:8%;bottom:4%;height:92%}} .ph span{{position:absolute;right:6%;top:38%;font:{L(38)}px/1.1 HC;color:#fff;text-align:center;-webkit-text-stroke:2px #111;paint-order:stroke fill}}
.red{{position:absolute;border-radius:50%;background:radial-gradient(closest-side,rgba(230,20,25,.9),rgba(230,20,25,.55) 60%,rgba(230,20,25,0));mix-blend-mode:multiply;opacity:0}}
.card{{width:{L(290)}px;height:{L(391)}px;border-radius:{L(16)}px;overflow:hidden;background:#cfcfcf}}
.card img{{width:100%;height:100%;object-fit:cover;display:block}} .card.dk{{background:#080808}}
.bio{{display:flex;flex-direction:column;align-items:center}}
.bio>div{{background:#0b0b0b;border-radius:{L(8)}px;padding:{L(2)}px {L(16)}px}} .bio .b1{{margin-bottom:-{L(4)}px}}
.bio .t{{color:#fff;-webkit-text-stroke:.03em #fff;display:block}}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{END}" data-width="1080" data-height="1920" data-fps="30" data-layout-allow-overlap data-layout-allow-overflow>
{voice}
<audio id="musique" class="clip" data-start="0" data-duration="{END}" data-track-index="91" data-volume="0.10" data-fade-out="1" src="assets/music/beat_loop.mp3"></audio>
{chr(10).join(AU)}
{chr(10).join(EL)}
</div>
<script>
// taille de police : le texte de la réf (data-ref) doit faire data-fit px de large
function fitAll(){{const m=document.createElement('span');m.style.cssText='position:absolute;visibility:hidden;white-space:nowrap;font-size:100px';document.getElementById('root').appendChild(m);
document.querySelectorAll('[data-fit]').forEach(el=>{{m.className=el.className;m.textContent=el.dataset.ref;const w=m.getBoundingClientRect().width;el.style.fontSize=(100*(+el.dataset.fit)/w).toFixed(2)+'px';}});m.remove();}}
fitAll();Promise.all(['100px HC','100px HCI','100px CP'].map(f=>document.fonts.load(f))).then(fitAll);document.fonts.ready.then(fitAll);
const tl=gsap.timeline({{paused:true}});
{chr(10).join(TW)}
tl.set({{}},{{}},{END});
window.__timelines["main"]=tl;
</script></body></html>'''
open('hf/index.html','w').write(html); print("ok",len(EL),"éléments, durée",END)
