# Génère hf/index.html (copie à l'identique de la réf « variantes de pompes »).
# usage: python3 -I tools/build.py ana/anchors.json [voix.wav]
# anchors.json = {clé: temps en s}. v1 = temps de la réf (ana/anchors_ref.json) ; voix user = tools/anchors.py.
import json,sys,subprocess
A=json.load(open(sys.argv[1])); VOICE=sys.argv[2] if len(sys.argv)>2 else None
def a(k): return A[k]
END=round(A['end'],3)
# réf = écran 888x1920, reel affiché en « cover » 990x1760 (rogné 51 px de chaque côté)
SC=0.9167
def X(x): return round((x+51)/SC)
def Y(y): return round(y/SC)
def L(v): return round(v/SC)
EL=[];TW=[];AU=[];N=[0]
def nid(p): N[0]+=1; return f"{p}{N[0]}"
def clip(html,s,e,z=2,style=""):
    i=nid("e")
    EL.append(f'<div id="{i}" class="clip" data-start="{round(s,3)}" data-duration="{round(e-s,3)}" data-track-index="{z}" style="position:absolute;z-index:{z};{style}"><div class="in" id="{i}i">{html}</div></div>')
    return i
def tw(x): TW.append(x)
LAST=[-9]
def sfx(name,t,vol=0.35):
    if t-LAST[0]<0.12: return
    LAST[0]=t; k=len(AU)
    AU.append(f'<audio id="sfx{k}" class="clip" data-start="{round(t,3)}" data-track-index="{100+k%4}" data-volume="{vol}" src="assets/sfx/{name}.mp3"></audio>')

# perso qui fait des répétitions : 2 dessins (haut/bas) alternés
def perso(base,s,e,cx,top,w,z=3,period=1.1,group=None):
    st=f"left:{cx-w/2}px;top:{top}px;width:{w}px;"
    up=f'<img class="up" src="assets/p/{base}_up.png" style="width:100%;display:block">'
    dn=f'<img class="dn" src="assets/p/{base}_down.png" style="position:absolute;left:0;bottom:0;width:100%;opacity:0">'
    i=clip(f'<div style="position:relative">{up}{dn}</div>',s,e,z,st)
    t=s+period/2
    while t<e:
        tw(f'tl.set("#{i}i .dn",{{opacity:1}},{round(t,3)});tl.set("#{i}i .up",{{opacity:0}},{round(t,3)});tl.set("#{i}i .dn",{{opacity:0}},{round(min(t+period/2,e),3)});tl.set("#{i}i .up",{{opacity:1}},{round(min(t+period/2,e),3)});')
        t+=period
    return i
def text(html,s,e,top,size,z=5,color="#0a0a0a",cls="t",extra=""):
    return clip(f'<div class="{cls}" style="font-size:{size}px;color:{color};{extra}">{html}</div>',s,e,z,f"left:0;width:1080px;top:{top}px;text-align:center;")
def fade_grey(i,s,d=0.3):  # apparition gris clair -> couleur (comme la réf)
    tw(f'tl.fromTo("#{i}i",{{opacity:0}},{{opacity:1,duration:{d}}},{round(s,3)});')
def pop(i,s,d=0.22):
    tw(f'tl.fromTo("#{i}i",{{scale:0.6,opacity:0}},{{scale:1,opacity:1,duration:{d},ease:"back.out(2)"}},{round(s,3)});')
def out(i,s,d=0.25):
    tw(f'tl.to("#{i}i",{{opacity:0,duration:{d}}},{round(s,3)});')
COL={'PECTORAUX':'#b3122b','TRICEPS':'#2f7d1f','ÉPAULES':'#2c5d6c','ABDO':'#7a6a2a'}
def lab(pct,mus,s,e,y,cx=None,show_pct=None):
    c=COL['ABDO' if mus.startswith('ABDO') else mus]
    m=mus if not mus.startswith('ABDO') else '<span style="display:inline-block;font-size:.62em;line-height:.95;vertical-align:middle;text-align:left">ABDOMINAUX<br>OBLIQUES</span>'
    pc=f'<span class="pc">{pct}% </span>'
    i=clip(f'<div class="lab">{pc}<span style="color:{c}">{m}</span></div>',s,e,6,f"left:{X(204) if cx is None else cx}px;top:{y}px;")
    fade_grey(i,s,0.35)
    if show_pct: tw(f'tl.fromTo("#{i}i .pc",{{opacity:0}},{{opacity:1,duration:0.2}},{round(show_pct,3)});')
    return i
def bignum(n,s,e,left,top,size=900):
    if n in (2,3): size=700; top+=230; left+=40
    i=clip(f'<div class="num">{n}</div>',s,e,2,f"left:{left}px;top:{top}px;font-size:{size}px;")
    tw(f'tl.fromTo("#{i}i",{{y:-1400}},{{y:0,duration:0.32,ease:"power3.out"}},{round(s,3)});')
    sfx('whoosh-short',s,0.45)
    return i
def arc(txt,s,e,cx,cy,r,size=74):
    # texte en arc au-dessus d'un centre, espacement selon la largeur réelle des lettres (Anton)
    import math
    from PIL import ImageFont
    F=ImageFont.truetype('hf/assets/fonts/Anton.ttf',size)
    ws=[F.getlength(ch)+6 for ch in txt]; tot=sum(ws); span=math.degrees(tot/r); h=''; acc=0
    for ch,w in zip(txt,ws):
        ang=-span/2+math.degrees((acc+w/2)/r); acc+=w
        h+=f'<span style="position:absolute;left:0;top:0;transform:rotate({ang:.2f}deg) translateY(-{r}px);transform-origin:0 0;display:block;width:0;text-align:center"><span style="display:inline-block;transform:translateX(-50%)">{"&nbsp;" if ch==" " else ch}</span></span>'
    i=clip(f'<div class="t" style="position:relative;font-size:{size}px;letter-spacing:0">{h}</div>',s,e,7,f"left:{cx}px;top:{cy}px;")
    tw(f'tl.fromTo("#{i}i",{{opacity:0}},{{opacity:1,duration:0.3}},{round(s,3)});')
    return i

S0=0
# ---------- 1. accroche « POMPES » ----------
s=a('hook'); e=a('chest')
i=perso('side',s,a('title')+0.1,540,Y(640),760,3)
tw(f'tl.fromTo("#{i}i",{{x:-1000,filter:"blur(18px)"}},{{x:0,filter:"blur(0px)",duration:0.3,ease:"power3.out"}},{s});'); sfx('whoosh-short',s,0.4)
i=perso('side',a('title'),a('trompez'),X(440),Y(330),L(330),3)
t=text('POMPES',a('title'),a('trompez'),Y(380),190,5,extra="letter-spacing:0")
tw(f'tl.fromTo("#{t}i",{{opacity:0,color:"#bdbdbd"}},{{opacity:1,color:"#0a0a0a",duration:0.4}},{a("title")});')
c=clip('<div style="position:relative"><img src="assets/p/chest.png" style="width:100%;display:block"><div class="glow"></div></div>',a('chest'),a('trompez'),4,f"left:{X(445)-480}px;top:830px;width:960px;")
tw(f'tl.fromTo("#{c}i",{{y:1300}},{{y:0,duration:0.45,ease:"power3.out"}},{a("chest")});'); sfx('whoosh-short',a('chest'),0.35)
tw(f'tl.fromTo("#{c}i .glow",{{opacity:0}},{{opacity:1,duration:0.3}},{a("arrow")-0.15});')
ar=clip('<svg width="200" height="200" viewBox="0 0 100 100"><path d="M8 8 L62 62 L72 44 L92 92 L44 72 L62 62" fill="#e8141c" stroke="#e8141c" stroke-width="10" stroke-linejoin="round"/></svg>',a('arrow'),a('trompez'),6,f"left:{X(100)}px;top:{Y(960)}px;")
tw(f'tl.fromTo("#{ar}i",{{opacity:0,x:-40,y:-40}},{{opacity:1,x:0,y:0,duration:0.3}},{a("arrow")});')
# ---------- 2. « GROSSE ERREUR » ----------
s=a('trompez'); e=a('classique')
t1=text('GROSSE',s,e,Y(790),95); fade_grey(t1,s,0.25)
t2=text('ERREUR',a('erreur'),e,Y(790)+98,95); fade_grey(t2,a('erreur'),0.25)
# ---------- 3. CLASSIQUE + % ----------
s=a('classique'); e=a('variantes')
g='<div style="position:relative;width:1080px;height:700px">'
g+=f'<div class="t grey" style="position:absolute;left:0;width:1080px;top:0;text-align:center;font-size:157px">CLASSIQUE</div>'
g+=f'<img src="assets/p/side_up.png" style="position:absolute;left:{X(160)}px;top:{L(70)}px;width:{L(572)}px">'
g+=f'<svg style="position:absolute;left:0;top:0" width="1080" height="700"><g stroke="#111" stroke-width="5" stroke-dasharray="14 10" fill="none">'
g+=f'<line class="d1" x1="{X(320)}" y1="{L(220)}" x2="{X(400)}" y2="{L(470)}"/><line class="d2" x1="{X(330)}" y1="{L(220)}" x2="{X(610)}" y2="{L(400)}"/><line class="d3" x1="{X(315)}" y1="{L(220)}" x2="{X(150)}" y2="{L(420)}"/></g></svg>'
def small(cls,p,m,x,y,c): return f'<div class="{cls}" style="position:absolute;left:{x-150}px;top:{y}px;width:300px;text-align:center;font:400 44px/1 Anton;color:#111">{p}%<br><span style="color:{c}">{m}</span></div>'
g+=small('l1',55,'PECTORAUX',X(400),L(478),COL['PECTORAUX'])+small('l2',30,'TRICEPS',X(612),L(404),COL['TRICEPS'])+small('l3',15,'ÉPAULES',X(145),L(425),COL['ÉPAULES'])
g+='</div>'
cg=clip(g,s,e,3,f"left:0;top:{Y(636)}px;")
tw(f'tl.fromTo("#{cg}i img",{{opacity:0,x:-300}},{{opacity:1,x:0,duration:0.3}},{s});')
tw(f'tl.fromTo("#{cg}i .grey",{{opacity:0}},{{opacity:1,duration:0.4}},{a("classique_t")});')
for k,key in ((1,'p55'),(2,'p30'),(3,'p15')):
    tw(f'tl.fromTo("#{cg}i .d{k}",{{opacity:0}},{{opacity:1,duration:0.3}},{a(key)-0.3});')
    tw(f'tl.fromTo("#{cg}i .l{k}",{{opacity:0}},{{opacity:1,duration:0.35}},{a(key)});'); sfx('pop',a(key),0.2)
tw(f'tl.to("#{cg}i",{{scale:0.56,y:{Y(1180)-Y(636)-120},transformOrigin:"50% 0%",duration:0.5,ease:"power2.inOut"}},{a("front")});')
# pompe de face qui tombe + cadre flouté
bx=clip(f'<div class="box"><div class="blurtxt">LA MEILLEURE</div></div>',a('front'),e,6,f"left:{X(214)}px;top:{Y(330)}px;width:{L(430)}px;")
tw(f'tl.fromTo("#{bx}i",{{y:-700}},{{y:0,duration:0.45,ease:"power3.out"}},{a("front")+0.25});')
fp=perso('front',a('front'),e,X(428),Y(530),280,4,1.0)
tw(f'tl.fromTo("#{fp}i",{{y:-900}},{{y:0,duration:0.45,ease:"power3.out"}},{a("front")});'); sfx('whoosh-short',a('front'),0.4)
# ---------- 4. LES VARIANTES + ? ----------
s=a('variantes'); e=a('n1')
t=text('LES VARIANTES<br>DE POMPES À CONNAÎTRE<br>ET MAÎTRISER',s,e,Y(735),90,5,extra="line-height:1.05")
tw(f'tl.fromTo("#{t}i",{{clipPath:"inset(0 100% 0 0)"}},{{clipPath:"inset(0 0% 0 0)",duration:0.35,ease:"none"}},{s});')
for k,(cx,cy,dx) in enumerate(((196,286,-700),(650,464,700),(186,1243,-700),(643,1436,700))):
    q=clip('<div class="qm">?</div>',s+0.1*k,e,6,f"left:{X(cx)-L(125)}px;top:{Y(cy)-L(125)}px;width:{L(250)}px;height:{L(250)}px;")
    tw(f'tl.fromTo("#{q}i",{{x:{dx},rotation:{-360 if dx<0 else 360}}},{{x:0,rotation:0,duration:0.5,ease:"power3.out"}},{s+0.1*k});')
sfx('whoosh-short',s+0.1,0.35)
# ---------- 5. variantes 1 à 4 ----------
def variante(n,base,name,keys,labs,stay,num_pos,name_mode,big,small_,inset=None,arrows=None,period=1.1):
    s=a(keys[0]); e=a(keys[1])
    bignum(n,s,a(keys[3]),*num_pos)
    if name_mode=='vert':
        nm=clip(f'<div class="t" style="font-size:70px;writing-mode:vertical-rl;letter-spacing:0">{name}</div>',a(keys[2]),a(keys[3]),3,f"left:{X(505)}px;top:{Y(455)}px;")
        tw(f'tl.fromTo("#{nm}i",{{clipPath:"inset(0 0 100% 0)"}},{{clipPath:"inset(0 0 0% 0)",duration:0.3,ease:"none"}},{a(keys[2])});')
    elif name_mode=='diag':
        nm=clip(f'<div class="t" style="font-size:76px;letter-spacing:0;transform:rotate(-75deg);transform-origin:0 0;white-space:nowrap">{name}</div>',a(keys[2]),a(keys[3]),3,f"left:{X(170)}px;top:{Y(860)}px;")
        tw(f'tl.fromTo("#{nm}i",{{opacity:0}},{{opacity:1,duration:0.3}},{a(keys[2])});')
    else:
        arc(name,a(keys[2]),a(keys[3]),X(445),790,330,96)
    p=perso(base,s,e,big[0],big[1],big[2],4,period)
    tw(f'tl.fromTo("#{p}i",{{x:-800}},{{x:0,duration:0.35,ease:"power3.out"}},{s});')
    tw(f'tl.to("#{p}i",{{x:{small_[0]-big[0]},y:{small_[1]-big[1]},scale:{small_[2]/big[2]},transformOrigin:"50% 0%",duration:0.4,ease:"power2.inOut"}},{a(keys[3])});')
    if stay: tw(f'tl.to("#{p}i",{{x:0,y:{L(40)},scale:1,duration:0.45,ease:"power2.inOut"}},{a(stay)});')
    ids=[]
    for k,(pct,mus,key,pre) in enumerate(labs):
        y=Y(304+200*k)
        i=lab(pct,mus,a(pre) if pre else a(key),e,y,show_pct=a(key) if pre else None); ids.append(i); sfx('pop',a(key),0.2)
    if stay:
        for i in ids[1:]: out(i,a(stay),0.3)
        tw(f'tl.to("#{ids[0]}i",{{y:{L(60)},duration:0.4}},{a(stay)});')
    if inset:
        im=clip(f'<div class="inset" style="background:{inset[1]};width:{L(inset[3][2])}px;height:{L(inset[3][3])}px"></div>',a(inset[0]),a(inset[2]),5,f"left:{X(inset[3][0])}px;top:{Y(inset[3][1])}px;width:{L(inset[3][2])}px;height:{L(inset[3][3])}px;")
        tw(f'tl.fromTo("#{im}i",{{opacity:0,y:60}},{{opacity:1,y:0,duration:0.35}},{a(inset[0])});')
        tw(f'tl.to("#{im}i",{{opacity:0,duration:0.3}},{a(inset[2])-0.3});')
        vs,ve=a(inset[0]),a(inset[2]);vw,vh=L(inset[3][2]),L(inset[3][3])
        EL.append(f'<video id="vid{n}" class="clip" muted playsinline src="assets/clips/{base}.mp4" data-start="{round(vs,3)}" data-duration="{round(ve-vs,3)}" data-track-index="{20+n}" style="position:absolute;z-index:6;left:{X(inset[3][0])}px;top:{Y(inset[3][1])}px;width:{vw}px;height:{vh}px;object-fit:cover;border-radius:22px"></video>')
        tw(f'tl.fromTo("#vid{n}",{{opacity:0,y:60}},{{opacity:1,y:0,duration:0.35}},{vs});')
        tw(f'tl.to("#vid{n}",{{opacity:0,duration:0.3}},{ve-0.3});')
    if arrows:
        r=clip('<svg width="150" height="105" viewBox="0 0 80 56"><path d="M0 18 H44 V0 L80 28 L44 56 V38 H0 Z" fill="#e8141c"/></svg>',a(arrows[0]),e,7,f"left:{X(25)}px;top:{Y(318)}px;")
        tw(f'tl.fromTo("#{r}i",{{opacity:0}},{{opacity:1,duration:0.2}},{a(arrows[0])});')
        for k in (1,2):
            tw(f'tl.to("#{r}i",{{y:{L(200)*k},duration:0.25}},{a(arrows[0])+0.55*k});')
# n, base, nom, (début, fin, nom, réduction), étiquettes (pct, muscle, clé %, clé apparition boîte), clé regroupement
variante(1,'diamond','POMPES DIAMANT',('n1','n2','n1_nom','n1_red'),[(65,'TRICEPS','v1_65','n1_box'),(25,'PECTORAUX','v1_25',None),(10,'ÉPAULES','v1_10',None)],'v1_stay',
         (X(240),Y(380)),'vert',(X(460),Y(800),L(650)),(X(446),Y(1030),L(580)))
variante(2,'pike','POMPES PIQUÉES',('n2','n3','n2_nom','n2_red'),[(55,'ÉPAULES','v2_55',None),(25,'PECTORAUX','v2_25',None),(15,'TRICEPS','v2_15',None)],'v2_stay',
         (X(120),Y(330)),'arc',(X(440),Y(800),L(520)),(X(446),Y(960),L(340)),inset=('v2_ins','#e9e4dc','v2_stay',(261,1286,371,285)))
variante(3,'spider','POMPES SPIDERMAN',('n3','n4','n3_nom','n3_red'),[(45,'PECTORAUX','v3_45',None),(25,'TRICEPS','v3_25',None),(30,'ABDOMINAUX','v3_30',None)],None,
         (X(250),Y(330)),'arc',(X(460),Y(800),L(610)),(X(446),Y(960),L(400)),inset=('v3_ins','#2b2f36','v3_out',(143,1279,589,292)),arrows=('v3_arr',))
variante(4,'front','POMPES LARGES',('n4','cta','n4_nom','n4_red'),[(65,'PECTORAUX','v4_65',None),(20,'TRICEPS','v4_20',None),(15,'ÉPAULES','v4_15',None)],'v4_stay',
         (X(230),Y(400)),'diag',(X(400),Y(700),L(520)),(X(455),Y(946),L(270)),period=1.0)
# ---------- 6. CTA ----------
s=a('cta'); e=END
bgp=clip('<img src="assets/p/front_up.png" style="width:100%;filter:blur(14px);opacity:.45">',s,e,1,f"left:{X(180)}px;top:{Y(700)}px;width:{L(520)}px;")
t=text('PASSE SUR',s,e,Y(205),100); tw(f'tl.fromTo("#{t}i",{{y:-300,opacity:0}},{{y:0,opacity:1,duration:0.35}},{s});')
t2=clip('<div class="t" style="font-size:%dpx;color:#c8102e;transform:rotate(-6deg)">MON SITE</div>'%100,s+0.4,e,5,f"left:0;width:1080px;top:{Y(400)}px;text-align:center;"); pop(t2,s+0.4)
t3=text('ET ABONNE-TOI',s+0.6,e,Y(545),100); fade_grey(t3,s+0.6)
ph=lambda dark:f'<div class="mock {"dk" if dark else ""}"><div class="scr"><div class="mt">WWW.ALEXIS-<br>COACHING.FR</div><img src="assets/p/chest.png"></div></div>'
m1=clip(ph(False),s,e,4,"left:130px;top:725px;"); m2=clip(ph(True),s,e,4,"left:528px;top:725px;")
tw(f'tl.fromTo("#{m1}i",{{x:-500,y:500}},{{x:0,y:0,duration:0.6,ease:"power3.out"}},{s});'); tw(f'tl.fromTo("#{m2}i",{{x:500,y:500}},{{x:0,y:0,duration:0.6,ease:"power3.out"}},{s});')
sb=text('*POUR NE RIEN RATER DE LA SUITE*',a('cta_sub'),e,Y(1200),46,5,extra="font-style:italic;letter-spacing:0")
tw(f'tl.fromTo("#{sb}i",{{clipPath:"inset(0 100% 0 0)"}},{{clipPath:"inset(0 0% 0 0)",duration:0.5,ease:"none"}},{a("cta_sub")});')
pl=clip(f'<div class="pill">AVEC LE LIEN EN BIO</div>',a('cta_pill'),e,6,f"left:0;width:1080px;top:{Y(1393)}px;text-align:center;")
tw(f'tl.fromTo("#{pl}i",{{y:300}},{{y:0,duration:0.35,ease:"power3.out"}},{a("cta_pill")});'); sfx('pop',a('cta_pill'),0.3)

voice=f'<audio id="voix" class="clip" data-start="0" data-duration="{END}" data-track-index="90" src="assets/{VOICE}"></audio>' if VOICE else ''
html=f'''<!doctype html>
<html lang="fr"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920">
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
@font-face{{font-family:Anton;src:url('assets/fonts/Anton.ttf')}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden;background:#fff}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:#fff;font-family:Anton,sans-serif}}
.t{{font-family:Anton;font-weight:400;line-height:1.02;color:#0a0a0a;letter-spacing:.5px}}
.grey{{color:#a9a9a9}}
.num{{font-family:Anton;color:#a9a9a9;line-height:.8;transform:scaleX(1.3);transform-origin:0 0}}
.lab{{display:inline-block;background:#fff;border:8px solid #111;box-shadow:10px 10px 0 #111;padding:30px 34px;font:400 66px/1 Anton;color:#111;white-space:nowrap;min-width:500px;text-align:center}}
.box{{height:150px;background:#fff;border:{L(6)}px solid #111;box-shadow:{L(6)}px {L(6)}px 0 #111;overflow:hidden;display:flex;align-items:center;justify-content:center}}
.blurtxt{{font:400 {L(60)}px Anton;color:#888;filter:blur(9px)}}
.qm{{width:100%;height:100%;border-radius:50%;border:{L(9)}px solid #111;background:repeating-conic-gradient(#8c8c8c 0 25%,#a4a4a4 0 50%) 0 0/48px 48px;display:flex;align-items:center;justify-content:center;font:400 {L(150)}px Anton;color:#fff;-webkit-text-stroke:6px #111}}
.glow{{position:absolute;left:22%;top:31%;width:66%;height:17%;border-radius:50%;background:radial-gradient(closest-side,rgba(235,20,30,.85),rgba(235,20,30,.45) 60%,rgba(235,20,30,0));mix-blend-mode:multiply}}
.inset{{width:100%;height:100%;border-radius:22px;overflow:hidden;display:flex;align-items:center;justify-content:center;box-shadow:0 8px 20px rgba(0,0,0,.25)}}
.inset video{{width:100%;height:100%;object-fit:cover}}
.mock{{width:290px;height:440px;border-radius:34px;background:#d9d9d9;padding:18px}}
.mock.dk{{background:#111}}
.mock .scr{{width:100%;height:100%;background:#fff;border-radius:14px;overflow:hidden;text-align:center;font:400 48px/1 Anton;color:#111;padding-top:24px}}
.mock img{{width:70%;margin-top:8px}}
.mt{{font-size:38px;line-height:1.05}} .mb{{font-size:25px;letter-spacing:-0.5px;margin-top:-6px;background:#111;color:#fff;padding:4px 0}}
.pill{{display:inline-block;background:#0a0a0a;color:#fff;font:italic 400 60px/1 Anton;padding:30px 40px;border-radius:20px}}
.in{{transform-origin:50% 50%}}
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
