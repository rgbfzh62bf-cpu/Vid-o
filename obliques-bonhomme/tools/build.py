# Génère hf/index.html depuis ana/words*.json. usage: build.py words.json voix.wav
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
END=round(W[-1]['e']+1.7,3)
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
S=[]  # (start) list to compute ends
def sc(*k): return T(*k)
A={}
A['l1']=0; A['vs']=sc(1,'des'); A['abs']=sc(1,'zappent'); A['zoom']=sc(1,'ces'); A['trash']=sc(1,'enorme')
A['potato']=sc(2,'votre'); A['front']=sc(3,'si'); A['side']=sc(3,'il'); A['zones']=sc(4,'les')
A['hand']=sc(5,'pour'); A['t1']=sc(6,'un'); A['plank']=sc(7,'oubliez'); A['t2']=sc(10,'deux')
A['scap']=sc(11,'parfait'); A['push']=sc(12,'en'); A['disco']=sc(13,'daccord'); A['t3']=sc(14,'trois')
A['hang']=sc(14,'corps'); A['best']=sc(16,'des'); A['abo']=sc(17,'abonnez'); A['bonus']=sc(17,'lexercice'); A['seance']=sc(17,'la'); A['yt']=sc(17,'je')
order=sorted(A.items(),key=lambda kv:kv[1]); nxt={k:(order[i+1][1] if i+1<len(order) else END) for i,(k,v) in enumerate(order)}
def R(k): return A[k],nxt[k]
# 1 — 90%
s,e=R('l1'); bg(s,e,'#fff'); h=img('01_hang_back',s,e,540,330,1000,2,None); TW.append(f'tl.to("#{h}i",{{opacity:0.3,duration:0.25}},{s+0.05});'); text('90%',s+0.05,e,300,300,5,'pop',color='#8a8a8a')
# VS
s,e=R('vs'); bg(s,e,'#fff')
clip('<div style="width:1080px;height:1920px;background:#8a8a8a;clip-path:polygon(0 0,100% 0,100% 18%,0 82%)"><img src="assets/cut/obj_barbell.png" style="width:900px;margin:160px 0 0 40px"></div>',s,e,2,"left:0;top:0;")
i=clip('<div class="t" style="font-size:330px;font-style:italic;background:linear-gradient(90deg,#fff,#111);-webkit-background-clip:text;color:transparent">VS</div>',s,e,5,"left:420px;top:1250px;"); anim(i,s+0.1,'right',0.3)
# abdos rouges + flèches
s,e=R('abs'); bg(s,e,'#fff'); img('04_front_red_obliques',s,e,540,-60,1650,2,'zoomout'); chevrons(s+0.1,e,1420,'#111')
# zoom cercle + flèches rouges
s,e=R('zoom'); bg(s,e,'#fff')
for x in (220,540,860): clip('<div style="width:120px;height:900px;background:linear-gradient(#fff0,#f0505088)"></div><svg width="200" height="120" style="margin-left:-40px"><polygon points="0,0 200,0 100,110" fill="#f05050aa"/></svg>',s,e,1,f"left:{x-60}px;top:250px;")
circ('04_front_red_obliques',s,e,540,1150,860,50,78,2.6,4)
# poubelle
s,e=R('trash'); bg(s,e,'#fff'); img('03_front_hands_head',s,e,250,500,650,1,None,extra="opacity:.18"); img('obj_trash',s,e,540,900,600,3)
label('<span style="color:#e01b24;font-size:80px;vertical-align:middle">✕</span> JAMAIS TRAVAILLÉS',s+0.2,e,190,1380,6)
c=circ('04_front_red_obliques',s,e,540,700,420,50,78,2.6,4); TW.append(f'tl.fromTo("#{c}i",{{y:-300}},{{y:200,duration:{round(e-s,3)},ease:"power1.in"}},{s});')
xmark(T(1,'erreur'),e,700,880,150)
# 2 patate
s,e=R('potato'); bg(s,e,'#000'); img('02_potato',s,e,540,560,640,2,'pop')
text('POMME DE TERRE',s+0.15,e,330,120,5,'pop',color='#fff',italic=True)
text('TOUTE MOLLE',T(2,'toute'),e,1330,120,5,'pop',color='#fff',italic=True)
# 3 face + ABDOS
s,e=R('front'); bg(s,e,'#fff'); img('03_front_hands_head',s,e,540,-60,1650,2,'zoomout')
chevrons(T(3,'serree'),e,1420,'#2ecc40'); text('ABDOS',T(3,'abdos'),e,1580,150,color='#fff')
s,e=R('side'); bg(s,e,'#fff'); img('06_torso_side',s,e,600,560,1300,2,'up',extra="-webkit-mask-image:linear-gradient(#0000 0,#000 22%)")
text('3',T(3,'trois'),e,90,300,5,'pop'); text('ZONES',T(3,'zones'),e,420,130); glow(T(3,'zones'),e,720,1350,300,500)
# 4 trois zones
s,e=R('zones'); bg(s,e,'#fff')
circ('05_front_red_serratus',s,e,250,420,380,72,42,2.4); label('DENTELÉ ANTÉRIEUR',s+0.1,e,470,390)
circ('04_front_red_obliques',T(4,'loblique'),e,830,900,380,75,72,2.4); label('OBLIQUE EXTERNE',T(4,'loblique')+0.1,e,110,870)
circ('04_front_red_obliques',T(4,'linterne'),e,250,1380,380,28,72,2.4); label('OBLIQUE INTERNE',T(4,'linterne')+0.1,e,470,1350)
# 5 main 3
s,e=R('hand'); bg(s,e,'#fff')
text('3',s,e,90,300,5,'pop'); text('EXERCICES',T(5,'exercices'),e,410,140)
for k,(src,cy,zx,zy,zm) in enumerate((('08_plank_up',800,50,60,1.25),('11_pushup_top',1180,50,55,1.3),('01_hang_back',1560,50,30,1.15))):
    t0=min(s+0.15+0.2*k,e-0.2); circ(src,t0,e,540,cy,360,zx,zy,zm,4)
    i=clip(f'<div class="num">{k+1}</div>',t0,e,6,f'left:{300 if k%2==0 else 670}px;top:{cy-55}px;'); anim(i,t0,'pop')
# 6 titre #1
s,e=R('t1'); bg(s,e,'#fff'); text('#1',s,e,650,230,5,'pop'); text('PLANCHE LATÉRALE',T(6,'planche'),e,920,80); text('AVEC DESCENTE',T(6,'avec'),e,1020,80)
# 7-9 planche
s,e=R('plank'); bg(s,e,'#fff')
calez=T(8,'calez'); lai=T(8,'laissez'); pou=T(8,'poussez'); au=T(9,'au'); bru=T(9,'brule'); chg=T(9,'changer')
img('08_plank_up',s,lai,540,520,1150,3,'left'); img('09_plank_down',lai,pou,540,520,1150,3,'fade')
img('08_plank_up',pou,chg,540,520,1150,3,'fade'); img('08_plank_up',chg,e,540,520,1150,3,'fade',flip=True)
secs=int(calez-s)+1
for k in range(secs):
    t0=s+k; t1=min(s+k+1,calez)
    if t1>t0: clip(f'<div class="t" style="font-family:DSEG7;font-size:200px;font-weight:700;letter-spacing:0">00:{k:02d}</div>',t0,t1,5,"left:0;width:1080px;top:300px;text-align:center;")
text('CALEZ-VOUS',calez,au,380,130,grey=calez+1.2)
dash(T(8,'pieds'),lai,120,1120,520,980); tri(lai,pou,640,930,110,'down'); tri(pou,au,640,930,110,'up',"#888"); glow(T(8,'serrant'),au,560,970,380,240)
circ('10_regret',au,e,420,640,520,50,40,1.3,5)
img('obj_fire',bru,e,540,600,800,2,'pop')
for k,(cx,cy) in enumerate(((150,250),(900,330),(170,1450),(880,1500),(540,1650))):
    circ('10_regret',bru+0.08*k,e,cx,cy,300,50,40,1.3,5)
# 10 #2
s,e=R('t2'); bg(s,e,'#fff'); text('#2',s,e,650,230,5,'pop'); text("POMPES D'OMOPLATES",T(10,'pompes'),e,920,85)
# 11 dentelés
s,e=R('scap'); bg(s,e,'#fff'); label("POMPE D'OMOPLATES",s,e,250,180); img('11_pushup_top',s,e,540,300,560,2)
text('=',s+0.3,e,820,200,5,'pop'); circ('05_front_red_serratus',s+0.5,e,540,1350,520,72,42,2.4)
cf=T(11,'confond'); bg(cf,e,'#fff'); img('06_torso_side',cf,e,540,380,1250,7,'up'); xmark(cf+0.25,e,640,1000,420,8); label('CÔTES',cf+0.25,e,640,1300,8)
# 12 pompe
s,e=R('push'); bg(s,e,'#fff'); la=T(12,'laissez'); rp=T(12,'repoussez')
img('11_pushup_top',s,la,540,500,900,2,'zoomout'); img('12_pushup_scap',la,rp,540,500,900,2,None); img('11_pushup_top',rp,e,540,500,900,2,None)
xmark(T(12,'sans'),la,260,1020,170); xmark(T(12,'sans'),la,820,1020,170)
tri(la,rp,540,330,140,'down'); circ('01_hang_back',T(12,'omoplates'),rp,540,240,330,50,35,2.2)
tri(rp,e,540,330,140,'up'); text('REPOUSSEZ',rp,e,1300,140); circ('06_torso_side',T(12,'arrondir'),e,540,200,330,55,30,2.2)
# 13 disco
s,e=R('disco'); bg(s,e,'#fff'); img('obj_disco',s,e,540,0,520,3,'down')
ma=T(13,'mais')
for k in range(int((ma-s)/0.35)+1):
    t0=s+k*0.35; t1=min(t0+0.35,ma)
    if t1>t0: clip(f'<img src="assets/cut/{"11_pushup_top" if k%2==0 else "12_pushup_scap"}.png" style="width:760px">',t0,t1,2,"left:160px;top:700px;")
img('perso_ref',ma,e,540,640,900,6,'right')
# 14 #3
s,e=R('t3'); bg(s,e,'#fff'); text('#3',s,e,650,230,5,'pop'); text('RELEVÉS DE GENOUX',min(s+0.2,e-0.35),e,920,85); text('OBLIQUES',min(s+0.4,e-0.2),e,1020,85)
# hang
s,e=R('hang'); bg(s,e,'#fff'); mo=T(14,'montez'); lr=T(14,'laissezles'); ch=T(15,'changez'); cf=E(15,'fois')
H='01_hang_back'; RO="transform-origin:50% 9%;transform:rotate({}deg)"
img(H,s,mo,540,180,1000,2,'fade'); tri(s+0.1,mo,150,330,120,'left'); dash(T(14,'gaine'),mo,330,700,330,1500)
img(H,mo,lr,540,180,1000,2,None,extra=RO.format(-9)); arrow(mo,lr,600,1250); glow(mo,lr,700,900,260,420)
img(H,lr,ch,540,180,1000,2,None)
img(H,ch,cf,540,180,1000,2,None,extra=RO.format(9)); arrow(ch,cf,180,1250,flip=True); glow(ch,cf,380,900,260,420)
img(H,cf,e,540,180,1000,2,None)
# 16 meilleur
s,e=R('best'); bg(s,e,'#fff'); img('01_hang_back',s,e,540,330,900,2,None)
text('RIEN NE BAT',T(16,'rien'),e,120,150,grey=T(16,'rien')+1.4)
ob=T(16,'obliques'); de=T(16,'dentel')
dash(ob,e,690,930,850,1450); circ('04_front_red_obliques',ob,e,850,1500,330,72,72,2.6)
dash(de,e,486,753,330,800); circ('05_front_red_serratus',de,e,190,880,330,72,42,2.6)
# 17 bonus / séance / youtube
s,e=R('bonus'); bg(s,e,'#fff'); circ('bonus_sil',s,e,540,800,460,50,50,1.0,q=True); text('BONUS',T(17,'bonus'),e,1080,120)
s,e=R('seance'); bg(s,e,'#fff'); circ('bonus_sil',s,e,540,1500,400,50,50,1.0,a=None,q=True); text('SÉANCE',s,e,180,170)
for k,(src,x) in enumerate((('08_plank_up',250),('11_pushup_top',540),('01_hang_back',830))):
    t0=min(s+0.15+0.18*k,e-0.5); img(src,t0,e,x,470,330,4)
    i=clip(f'<div class="num">{k+1}</div>',t0,e,6,f"left:{x-55}px;top:930px;"); anim(i,t0,'pop')
def subbtn(start,end,x,y,z=8,size=70):
    i=clip(f'<div class="sub" style="font-size:{size}px">S\'ABONNER</div>',start,end,z,f"left:0;width:1080px;top:{y}px;text-align:center;"); anim(i,start,'pop'); return i
s,e=R('abo'); bg(s,e,'#fff'); img('perso_ref',s,e,540,520,1100,3,'up'); subbtn(s+0.15,e,540,260,8,90)
s,e=R('yt'); bg(s,e,'#fff')
th=''.join(f'<div style="width:190px;height:190px;background:#eee url(assets/cut/{n}.png) 50% {y}%/{z}% auto no-repeat"></div>' for n,y,z in (('08_plank_up',60,170),('11_pushup_top',50,160),('01_hang_back',30,150),('04_front_red_obliques',60,190),('02_potato',40,140),('06_torso_side',50,160),('09_plank_down',60,170),('12_pushup_scap',50,160),('03_front_hands_head',30,150),('05_front_red_serratus',40,190),('perso_ref',20,150),('10_regret',50,130)))
ph=f'''<div class="phone"><div class="scr"><div style="display:flex;align-items:center;gap:28px;padding:40px 30px 20px">
<div style="width:170px;height:170px;border-radius:50%;border:5px solid #e01b24;background:#ddd url(assets/cut/perso_ref.png) 50% 4%/260% auto no-repeat"></div>
<div style="font:800 34px Montserrat;color:#111">@alexis_blqcoaching</div></div>
<div style="display:grid;grid-template-columns:repeat(3,190px);gap:6px;justify-content:center;margin-top:130px">{th}</div></div></div>'''
i=clip(ph,s,e,4,"left:220px;top:560px;"); anim(i,s,'up',0.4)
text('PLUS DE CONSEILS',T(17,'plein'),e,150,92,5,'type')
b=subbtn(T(17,'compte')-0.2,e,540,860,8,62); TW.append(f'tl.to("#{b}i",{{scale:0.88,yoyo:true,repeat:1,duration:0.12}},{T(17,"compte")+0.25});')

html=f'''<!doctype html>
<html lang="fr"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920">
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
@font-face{{font-family:DSEG7;src:url('assets/fonts/DSEG7Classic-Bold.woff2')}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden;background:#fff}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:#fff;font-family:'Montserrat',sans-serif}}
.t{{font-weight:900;line-height:1;letter-spacing:-2px}}
.circ{{border-radius:50%;border:9px solid #111;box-shadow:0 6px 14px rgba(0,0,0,.25)}}
.lab{{background:#fff;border:6px solid #111;box-shadow:9px 9px 0 #111;padding:16px 26px;font:900 52px 'Montserrat',sans-serif;white-space:nowrap}}
.num{{width:110px;height:110px;border-radius:50%;border:7px solid #111;background:#fff;font:900 64px/96px 'Montserrat',sans-serif;text-align:center}}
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
