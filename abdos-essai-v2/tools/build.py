# Réel d'essai V2 (48 s). usage (dans abdos-essai-v2) : python3 tools/build.py ana/words.json voix.wav
import json,sys,re,unicodedata
W=json.load(open(sys.argv[1])); VOICE=sys.argv[2]
def norm(w):
    w=unicodedata.normalize('NFD',w.lower()); w=''.join(c for c in w if unicodedata.category(c)!='Mn'); return re.sub(r'[^a-z0-9%]','',w)
def T(line,key,n=1):
    k=norm(key); c=0
    for x in W:
        if x['line']==line and norm(x['w']).startswith(k):
            c+=1
            if c==n: return x['s']
    raise SystemExit(f"anchor? {line} {key}")
def E(line,key,n=1):
    k=norm(key); c=0
    for x in W:
        if x['line']==line and norm(x['w']).startswith(k):
            c+=1
            if c==n: return x['e']
END=round(W[-1]['e']+0.7,3)
import subprocess
VD=round(float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','hf/assets/'+VOICE],capture_output=True,text=True).stdout),3)
END=max(END,VD)
EL=[];TW=[];N=[0]
def nid(p): N[0]+=1; return f"{p}{N[0]}"
def clip(html,start,end,z=1,style="",cls=""):
    i=nid("e"); d=round(end-start,3)
    if d<0.04: print("WARN clip skipped",start,end,html[:60]); EL.append(f'<div id="{i}" class="clip" data-start="{round(start,3)}" data-duration="0.04" style="display:none"><div class="in" id="{i}i"></div></div>'); return i
    EL.append(f'<div id="{i}" class="clip {cls}" data-start="{round(start,3)}" data-duration="{d}" data-track-index="{z}" style="position:absolute;z-index:{z};{style}"><div class="in" id="{i}i">{html}</div></div>')
    return i
AU=[];LAST=[-9]
def sfx(name,t,vol=0.4):
    if t-LAST[0]<0.15: return
    LAST[0]=t; k=len(AU)
    AU.append(f'<audio id="sfx{k}" class="clip" data-start="{round(t,3)}" data-track-index="{100+k%4}" data-volume="{vol}" src="assets/sfx/{name}.mp3"></audio>')
SFXMAP={'pop':('pop',0.25),'up':('whoosh-short',0.35),'left':('whoosh-short',0.35),'right':('whoosh-short',0.35),'zoomout':('whoosh-short',0.3),'down':('sparkle',0.5),'type':('click-soft',0.3)}
def anim(i,start,kind,dur=0.18):
    s=round(start,3); t=f"#{i}i"
    if kind in SFXMAP: sfx(SFXMAP[kind][0],start,SFXMAP[kind][1])
    if kind=='pop': TW.append(f'tl.fromTo("{t}",{{scale:0.6,opacity:0}},{{scale:1,opacity:1,duration:{dur},ease:"back.out(2.2)"}},{s});')
    elif kind=='fade': TW.append(f'tl.fromTo("{t}",{{opacity:0}},{{opacity:1,duration:{dur}}},{s});')
    elif kind=='type': TW.append(f'tl.fromTo("{t}",{{clipPath:"inset(0 100% 0 0)"}},{{clipPath:"inset(0 0% 0 0)",duration:{dur},ease:"none"}},{s});')
    elif kind=='up': TW.append(f'tl.fromTo("{t}",{{y:900}},{{y:0,duration:{dur},ease:"power3.out"}},{s});')
    elif kind=='down': TW.append(f'tl.fromTo("{t}",{{y:-700}},{{y:0,duration:{dur},ease:"bounce.out"}},{s});')
    elif kind=='left': TW.append(f'tl.fromTo("{t}",{{x:-1100}},{{x:0,duration:{dur},ease:"power3.out"}},{s});')
    elif kind=='right': TW.append(f'tl.fromTo("{t}",{{x:1100}},{{x:0,duration:{dur},ease:"power3.out"}},{s});')
    elif kind=='zoomout': TW.append(f'tl.fromTo("{t}",{{scale:1.35,filter:"blur(14px)"}},{{scale:1,filter:"blur(0px)",duration:{dur},ease:"power2.out"}},{s});')
    elif kind=='grey': TW.append(f'tl.to("{t}",{{color:"#bdbdbd",duration:0.25}},{s});')
def img(src,start,end,x,y,w,z=2,a='pop',flip=False,extra=""):
    st=f"left:{x-w/2}px;top:{y}px;width:{w}px;"
    tr="transform:scaleX(-1);" if flip else ""
    i=clip(f'<img src="assets/cut/{src}.png" style="width:100%;display:block;{tr}{extra}">',start,end,z,st)
    if a: anim(i,start,a,0.22 if a=='pop' else 0.35)
    return i
def text(t,start,end,y,size=150,z=5,a='type',color="#0a0a0a",italic=False,x=540,dur=None,grey=None,shadow=False):
    sh="text-shadow:6px 6px 0 #000;" if shadow else ""
    st=f"left:0;width:1080px;top:{y}px;text-align:center;"
    i=clip(f'<div class="t" style="font-size:{size}px;color:{color};{"font-style:italic;" if italic else ""}{sh}">{t}</div>',start,end,z,st)
    anim(i,start,a,dur or (0.28 if a=='type' else 0.2))
    if grey: anim(i,grey,'grey')
    return i
def circ(src,start,end,cx,cy,d,fx,fy,zoom,z=4,a='pop',red=False,q=False):
    st=f"left:{cx-d/2}px;top:{cy-d/2}px;width:{d}px;height:{d}px;"
    bg=f"background:#fff url(assets/cut/{src}.png) no-repeat;background-size:{zoom*100}% auto;background-position:{fx}% {fy}%;"
    qq=f'<div style="position:absolute;left:0;top:{d*0.27}px;width:{d}px;text-align:center;color:#fff;font:900 {int(d*0.38)}px Montserrat">?</div>' if q else ''
    i=clip(f'<div class="circ" style="position:relative;width:{d}px;height:{d}px;{bg}">{qq}</div>',start,end,z,st)
    if a: anim(i,start,a)
    return i
def label(t,start,end,x,y,z=6):
    i=clip(f'<div class="lab">{t}</div>',start,end,z,f"left:{x}px;top:{y}px;"); anim(i,start,'pop'); return i
def tri(start,end,x,y,s=110,dir='down',color="#111",z=6):
    rot={'down':0,'up':180,'left':90,'right':-90}[dir]
    i=clip(f'<svg width="{s}" height="{s}" viewBox="0 0 10 10" style="transform:rotate({rot}deg)"><polygon points="0,1 10,1 5,9.5" fill="{color}"/></svg>',start,end,z,f"left:{x-s/2}px;top:{y-s/2}px;")
    anim(i,start,'pop'); return i
def xmark(start,end,x,y,s=120,z=7):
    i=clip(f'<svg width="{s}" height="{s}" viewBox="0 0 10 10"><path d="M1.5 1.5L8.5 8.5M8.5 1.5L1.5 8.5" stroke="#e01b24" stroke-width="2.2" stroke-linecap="round"/></svg>',start,end,z,f"left:{x-s/2}px;top:{y-s/2}px;")
    anim(i,start,'pop'); return i
def dash(start,end,x1,y1,x2,y2,z=6,color="#111"):
    i=clip(f'<svg width="1080" height="1920"><line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="9" stroke-dasharray="26 18"/></svg>',start,end,z,"left:0;top:0;")
    anim(i,start,'type',0.3); return i
def arrow(start,end,x,y,flip=False,z=6,color="#111"):
    tr="transform:scaleX(-1);" if flip else ""
    i=clip(f'<svg width="300" height="300" viewBox="0 0 100 100" style="{tr}"><path d="M10 90 Q 70 85 80 25" fill="none" stroke="{color}" stroke-width="11" stroke-linecap="round"/><polygon points="62,30 80,5 96,32" fill="{color}"/></svg>',start,end,z,f"left:{x}px;top:{y}px;")
    anim(i,start,'pop'); return i
def chevrons(start,end,y,color,z=6,inward=True):
    for x,d in ((150,'right'),(930,'left')):
        tri(start,end,x,y,120,d if inward else ('left' if d=='right' else 'right'),color,z)
def glow(start,end,x,y,w,h,z=3):
    i=clip(f'<div style="width:{w}px;height:{h}px;border-radius:50%;background:radial-gradient(closest-side,rgba(230,20,30,.75),rgba(230,20,30,0));mix-blend-mode:multiply"></div>',start,end,z,f"left:{x-w/2}px;top:{y-h/2}px;")
    anim(i,start,'fade',0.3); return i
def bg(start,end,color):
    clip("",start,end,0,f"left:0;top:0;width:1080px;height:1920px;background:{color};")
def ytlogo(start,end,x,y,z=6):
    i=clip('<svg width="260" height="184" viewBox="0 0 26 18.4"><rect width="26" height="18.4" rx="4.5" fill="#e01b24"/><polygon points="10.4,5.2 10.4,13.2 17.4,9.2" fill="#fff"/></svg>',start,end,z,f"left:{x-130}px;top:{y}px;")
    anim(i,start,'fade',0.4); return i

# ---------------- scènes ----------------
RED='#e01b24'
def pose(keys,t):
    """keys = [(temps, position, ease)] ; ease 'up' = effort (part vite, se pose), 'down' = descente retenue"""
    if t<=keys[0][0]: return keys[0][1]
    for a,b in zip(keys,keys[1:]):
        if t<b[0]:
            u=(t-a[0])/(b[0]-a[0]); e=b[2] if len(b)>2 else 'down'
            u=u*u*u*(u*(6*u-15)+10) if e=='down' else 1-(1-u*u*(3-2*u))**1.35
            return a[1]+(b[1]-a[1])*u
    return keys[-1][1]
def rig(name,start,end,x,y,w,keys,z=3,enter='pop',breath=1.3,shake=None):
    """poses 0-39 (knees : -39 à 39). breath = respiration, jamais figé ; shake = (début, amplitude) tremblement musculaire"""
    import math
    seq=[]; f0=math.ceil(start*30-1e-6); lo=-39 if name=='knees' else 0
    for f in range(f0,math.ceil(end*30)):
        t=f/30; p=pose(keys,t)
        p+=(0 if name=='knees' else breath)*(math.sin(2*math.pi*t/2.6) if name!='plank' else 1-math.cos(2*math.pi*t/2.6))
        if shake and t>shake[0]: p+=shake[1]*(math.sin(t*57)+.6*math.sin(t*83))*min(1,(t-shake[0])*3)
        seq.append((t,max(lo,min(39,int(round(p))))))
    used=sorted({p for _,p in seq}); fn=lambda p:(f"kneesR_{p:02d}" if p>=0 else f"kneesL_{-p:02d}") if name=='knees' else f"{name}_{p:02d}"
    ix={p:n for n,p in enumerate(used)}
    fr=''.join(f'<img id="RID{n}" src="assets/rig/{fn(p)}.webp" style="{"position:absolute;left:0;top:0;" if n else ""}width:100%;display:block;opacity:{int(p==seq[0][1])}">' for p,n in ix.items())
    i=clip(fr,start,end,z,f"left:{x-w/2}px;top:{y}px;width:{w}px;"); EL[-1]=EL[-1].replace('RID',i+'f')
    if enter: anim(i,start,enter,0.35 if enter=='up' else .22)
    if name=='knees': TW.append(f'tl.fromTo("#{i} img",{{scaleY:1,transformOrigin:"50% 10%"}},{{scaleY:1.007,duration:1.2,ease:"sine.inOut",yoyo:true,repeat:{int((end-start)/1.2)}}},{start:.3f});')
    cur=seq[0][1]
    for t,p in seq:
        if p!=cur: TW.append(f'tl.set("#{i}f{ix[cur]}",{{opacity:0}},{t-.004:.4f});tl.set("#{i}f{ix[p]}",{{opacity:1}},{t-.004:.4f});'); cur=p
    return i
def still(src,s,e,x,y,w,z,d=.3): i=clip(f'<img src="assets/rig/{src}.webp" style="width:100%;display:block">',s,e,z,f"left:{x-w/2}px;top:{y}px;width:{w}px;"); anim(i,s,'fade',d); return i
def zoom(i,s,e,a,b): TW.append(f'tl.fromTo("#{i}i",{{scale:{a}}},{{scale:{b},duration:{e-s:.3f},ease:"none"}},{s:.3f});')
def lab2(t,s,e,x,y,size=50): i=clip(f'<div class="lab" style="font-size:{size}px;line-height:1.12">{t}</div>',s,e,7,f"left:{x}px;top:{y}px;"); anim(i,s,'pop'); return i
def num(k,s,e,x,y): i=clip(f'<div class="num">{k}</div>',s,e,8,f"left:{x-55}px;top:{y-55}px;"); anim(i,s,'pop')
B=dict(potato=0,front=T(3,'si'),side=T(3,'il'),zones=T(4,'les'),hand=T(5,'trois'),t1=T(6,'un'),plank=T(8,'calez'),burn=T(9,'au'),t2=T(10,'deux'),scap=T(11,'parfait'),push=T(12,'en'),t3=T(14,'trois'),hang=T(14,'corps'),abo=T(17,'abonnez'),recap=T(17,'et'))
o=sorted(B.items(),key=lambda k:k[1]); NX={k:(o[i+1][1] if i+1<len(o) else END) for i,(k,_) in enumerate(o)}
A=B; nxt=NX
def R(k): return B[k],NX[k]
# 1 — accroche : titre + patate dès l'image 0
s,e=R('potato'); bg(s,e,'#000')
clip(f'<div class="t" style="font-size:70px;line-height:1.14;color:#fff">TU TRAVAILLES<br>ENCORE TES ABDOS</div><div class="t" style="font-size:78px;line-height:1.25;color:#fff;margin-top:14px"><span style="background:{RED};padding:0 26px 6px;border-radius:16px">SANS CES 3 MUSCLES</span></div>',s,e,6,"left:0;width:1080px;top:236px;text-align:center;")
i=img('02_potato',s,e,540,600,640,2,None)
po=T(2,'pomme'); mo=T(2,'molle')
TW.append(f'tl.fromTo("#{i}i",{{scale:1}},{{scale:1.06,duration:{po-.02:.3f},ease:"none"}},0);tl.to("#{i}i",{{scale:1.2,duration:.12,ease:"power3.out"}},{po});')
TW.append(f'tl.set("#{i}i",{{transformOrigin:"50% 100%"}},{mo-.02});')
for k,(sx,sy) in enumerate(((1.36,1.02),(1.1,1.26),(1.28,1.12),(1.2,1.2))): TW.append(f'tl.to("#{i}i",{{scaleX:{sx},scaleY:{sy},duration:.09,ease:"sine.inOut"}},{mo+.09*k:.3f});')
sfx('pop',po,.35)
# 2 — promesse
s,e=R('front'); bg(s,e,'#fff'); i=img('03_front_hands_head',s,e,540,220,1420,2,None); zoom(i,s,e,1.0,1.08); sfx('whoosh-short',s,.35)
se=T(3,'serree'); ab=T(3,'abdos'); chevrons(se,ab,1130,'#2ecc40')
i=img('04_front_red_obliques',ab,e,540,220,1420,3,None); zoom(i,ab,e,1.12,1.18); sfx('pop',ab,.3)
s,e=R('side'); bg(s,e,'#fff'); img('06_torso_side',s,e,600,520,1190,2,'up',extra="-webkit-mask-image:linear-gradient(#0000 0,#000 22%)")
i=text('<span style="font-size:230px;vertical-align:-24px">3</span> ZONES',T(3,'trois'),e,260,130,5,'pop'); still('torso_red',T(3,'zones'),e,600,520,1190,4)
# 3 — les trois muscles
s,e=R('zones'); bg(s,e,'#fff')
for k,(src,t0,fx,fy,tx) in enumerate((('05_front_red_serratus',s,72,42,'DENTELÉ<br>ANTÉRIEUR'),('04_front_red_obliques',T(4,'loblique'),75,72,'OBLIQUE<br>EXTERNE'),('04_front_red_obliques',T(4,'linterne'),28,72,'OBLIQUE<br>INTERNE'))):
    cy=420+370*k; circ(src,t0,e,300,cy,330,fx,fy,2.4); num(k+1,t0,e,165,cy-120); lab2(tx,t0+.08,e,500,cy-80,56)
# 4 — 3 exercices
s,e=R('hand'); bg(s,e,'#fff'); text('3 EXERCICES',s,e,270,120,5,'pop')
for k,(src,cy,zx,zy,zm) in enumerate((('../rig/plank_00',600,50,82,1.15),('../rig/scap_13',910,50,50,1.15),('../rig/kneesR_32',1220,50,40,1.05))):
    t0=s+.12+.2*k; st=f"left:400px;top:{cy-140}px;width:280px;height:280px;"
    webp=src.replace('../rig/','assets/rig/')+'.webp'
    i=clip(f'<div class="circ" style="width:280px;height:280px;background:#fff url({webp}) {zx}% {zy}% / {zm*100}% auto no-repeat"></div>',t0,e,4,st); anim(i,t0,'pop'); num(k+1,t0,e,390 if k%2==0 else 690,cy)
def title(n,a,b,s,e): text('#'+str(n),s,e,240,190,5,'pop'); text(a,s+.18,e,440,76); text(b,s+.36,e,528,76)
# 5 — planche
s,e=R('t1'); bg(s,e,'#fff'); title(1,'PLANCHE LATÉRALE','AVEC DESCENTE',s,e); rig('plank',s,e,540,430,960,[(s,0)],enter='up')
s,e=R('plank'); bg(s,e,'#fff'); la=T(8,'laissez'); so=T(8,'sol'); pu=T(8,'puis'); ha=T(8,'haut'); st=T(8,'serrant')
rig('plank',s,e,540,430,960,[(s,0),(la+.1,0),(so+.35,39,'down'),(pu+.05,39),(st-.05,0,'up')],enter=None)
text('PIEDS EMPILÉS',T(8,'pieds'),la,300,100,5,'pop')
text('DESCENDS',la,pu,300,120,5,'type'); tri(la,pu,420,800,110,'down',RED); text('REMONTE',pu,st,300,120,5,'type'); tri(pu,st,420,800,110,'up','#2ecc40'); text('SERRE FORT',st,e,300,120,5,'pop',color=RED); still('plank_red',st,e,540,430,960,4,.25)
# 6 — brûlure
s,e=R('burn'); bg(s,e,'#fff'); br=T(9,'brule'); ma=T(9,'maudire')
img('obj_fire',br,e,540,480,820,2,'pop'); 
ks=[(s,0),(s+.85,39,'down'),(s+1.5,0,'up'),(s+2.35,39,'down'),(e-.05,6,'up')]
rig('plank',s,e,540,430,960,ks,enter=None,shake=(br,.9))
text('10 REPS',s,br,290,150,5,'pop'); text('ÇA BRÛLE',br,e,290,150,5,'pop',color=RED)
# 7 — pompes d'omoplates
s,e=R('t2'); bg(s,e,'#fff'); title(2,'POMPES','D’OMOPLATES',s,e); rig('scap',s,e,540,570,820,[(s,13)],enter='up')
s,e=R('scap'); bg(s,e,'#fff'); cf=T(11,'confond'); circ('05_front_red_serratus',s,cf,540,860,680,72,42,2.6); text('DENTELÉS',s+.1,cf,290,140,5,'pop',color=RED)
bg(cf,e,'#fff'); img('06_torso_side',cf,e,540,420,1240,4,None); text('PAS LES CÔTES',cf,e,270,105,8,'pop'); xmark(T(11,'cotes')-.15,e,660,1000,400,8)
s,e=R('push'); bg(s,e,'#fff'); la=T(12,'laissez'); om=T(12,'omoplates'); rp=T(12,'repoussez'); ar=T(12,'arrondir')
rig('scap',s,e,540,520,860,[(s,13),(la,13),(om+.1,39,'down'),(rp+.05,39),(ar+.25,0,'up')],enter=None)
text('BRAS TENDUS',T(12,'sans'),la,290,120,5,'pop',color='#1fa834'); text('DESCENDS',la,T(12,'pincant'),290,120,5,'type'); text('PINCE',T(12,'pincant'),rp,290,150,5,'pop',color=RED); text('REPOUSSE',rp,e,290,130,5,'type')
for x in (150,930): tri(la,rp,x,720,100,'down',RED); tri(rp,e,x,720,100,'up','#2ecc40')
# 8 — relevé de genoux
s,e=R('t3'); bg(s,e,'#fff'); title(3,'RELEVÉ DE GENOUX','EN DIAGONALE',s,e); rig('knees',s,e,540,650,540,[(s,0)],enter='up')
s,e=R('hang'); bg(s,e,'#fff'); m=T(14,'montez'); l=T(14,'laissezles'); sa=T(14,'sans'); c=T(15,'changez')
text('CORPS GAINÉ',s,m,240,110,5,'pop'); text('MONTE',m,l,240,120,5,'type'); text('SANS ÉLAN',l,c,240,110,5,'type'); text('CHANGE DE CÔTÉ',c,e,240,92,5,'pop',color=RED)
rig('knees',s,e,540,370,770,[(s,0),(m,0),(m+.95,39,'up'),(l,39),(sa+.35,0,'down'),(c+.05,0),(c+.85,-39,'up'),(c+1.05,-39),(e,-5,'down')],enter=None)
# 9 — CTA + récap à enregistrer
def subbtn(s,e,y,size): i=clip(f'<div class="sub" style="font-size:{size}px">S\'ABONNER</div>',s,e,8,f"left:0;width:1080px;top:{y}px;text-align:center;"); anim(i,s,'pop'); return i
s,e=R('abo'); bg(s,e,'#fff'); img('perso_ref',s,e,540,430,1300,3,None); subbtn(s,e,250,84); sfx('whoosh-short',s,.35)
s,e=R('recap'); bg(s,e,'#fff'); text('TA SÉANCE ABDOS',s,e,250,92,5,'pop')
for k,(src,zx,zy,zm,tx) in enumerate((('plank_00',50,82,1.12,'PLANCHE<br>LATÉRALE'),('scap_13',50,50,1.1,'POMPES<br>D’OMOPLATES'),('kneesR_32',50,40,1.0,'GENOUX EN<br>DIAGONALE'))):
    t0=s+.12+.18*k; cy=510+265*k
    i=clip(f'<div class="circ" style="width:235px;height:235px;background:#fff url(assets/rig/{src}.webp) {zx}% {zy}% / {zm*100}% auto no-repeat"></div>',t0,e,4,f"left:170px;top:{cy-118}px;"); anim(i,t0,'pop'); num(k+1,t0,e,175,cy-80)
    i=clip(f'<div class="t" style="font-size:62px;line-height:1.1;text-align:left">{tx}</div>',t0,e,5,f"left:450px;top:{cy-68}px;"); anim(i,t0,'fade')
co=T(17,'conseils'); b=subbtn(co,e,1190,64); TW.append(f'tl.to("#{b}i",{{scale:0.88,yoyo:true,repeat:1,duration:0.12}},{T(17,"compte")});')
i=clip('<div style="font:800 40px Montserrat,sans-serif;color:#333">@alexis_blqcoaching</div>',co,e,8,"left:0;width:1080px;top:1335px;text-align:center;"); anim(i,co,'fade')
# ---------------- sous-titres (mot actif en rouge) ----------------
g=[];G=[]
for x in W:
    if g and (g[-1]['line']!=x['line'] or len(' '.join(q['w'] for q in g+[x]))>19 or g[-1]['w'][-1] in ',.' or len(g)==4): G.append(g); g=[]
    g.append(x)
G.append(g)
for k,g in enumerate(G):
    s=g[0]['s']; e=G[k+1][0]['s'] if k+1<len(G) else END-.15
    if e-s<.05: raise SystemExit(f'groupe trop court {g}')
    e=min(e,g[-1]['e']+.5); j=nid('c')
    sp=' '.join(f'<span id="{j}w{n}">{x["w"].strip(",.")}</span>' for n,x in enumerate(g))
    EL.append(f'<div id="{j}" class="clip cap" data-start="{s}" data-duration="{e-s:.3f}" data-track-index="50"><div>{sp}</div></div>')
    for n,x in enumerate(g):
        TW.append(f'tl.set("#{j}w{n}",{{color:"#ff5a5f"}},{x["s"]});')
        if n+1<len(g): TW.append(f'tl.set("#{j}w{n}",{{color:"#fff"}},{g[n+1]["s"]});')

html=f'''<!doctype html>
<html lang="fr"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920">
<script src="assets/gsap.min.js"></script>
<style>
@font-face{{font-family:DSEG7;src:url('assets/fonts/DSEG7Classic-Bold.woff2')}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden;background:#fff}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:#fff;font-family:'Montserrat',sans-serif}}
.t{{font-weight:900;line-height:1;letter-spacing:-2px}}
.circ{{border-radius:50%;border:9px solid #111;box-shadow:0 6px 14px rgba(0,0,0,.25)}}
.lab{{background:#fff;border:6px solid #111;box-shadow:9px 9px 0 #111;padding:16px 26px;font:900 52px 'Montserrat',sans-serif;white-space:nowrap}}
.num{{width:110px;height:110px;border-radius:50%;border:7px solid #111;background:#fff;font:900 64px/96px 'Montserrat',sans-serif;text-align:center}}
.cap{{position:absolute;left:0;top:1405px;width:1080px;text-align:center;z-index:60}}
.cap>div{{display:inline-block;background:#111;color:#fff;border-radius:22px;padding:14px 32px 18px;font:800 58px/1.1 'Montserrat',sans-serif;white-space:nowrap}}
.in{{transform-origin:50% 50%}}
.phone{{width:640px;height:1280px;border-radius:80px;background:#111;padding:22px;box-shadow:0 30px 60px rgba(0,0,0,.3)}}
.scr{{width:100%;height:100%;border-radius:60px;background:#fff;overflow:hidden}}
.sub{{display:inline-block;background:#e01b24;color:#fff;font-family:'Montserrat';font-weight:900;padding:28px 70px;border-radius:999px;box-shadow:0 10px 0 #8f0f15}}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{END}" data-width="1080" data-height="1920" data-fps="30" data-layout-allow-overlap data-layout-allow-overflow>
<audio id="voix" class="clip" data-start="0" data-duration="{VD}" data-track-index="90" src="assets/{VOICE}"></audio>
<audio id="musique" class="clip" data-start="0" data-duration="{END}" data-track-index="91" data-volume="0.12" data-fade-out="1" src="assets/music/beat_loop.mp3"></audio>
{chr(10).join(AU)}
{chr(10).join(EL)}
</div>
<script>
const tl=gsap.timeline({{paused:true}});
{chr(10).join(TW)}
tl.set({{}},{{}},{END});
window.__timelines["main"]=tl;
</script></body></html>'''
open('hf/index.html','w').write(html); json.dump({k:[round(v,2),round(nxt[k],2)] for k,v in A.items()},open('ana/scenes.json','w')); print("ok",len(EL),"éléments, durée",END)
