# Anime les dessins existants par articulation (aucune image générée) -> hf/assets/rig/<nom>_NN.webp
# plank/scap : 0..N-1. knees : -N+1..N-1 (kneesR_NN vers la droite, kneesL_NN vers la gauche).
# usage (dans abdos-essai-v2) : python3 tools/rig.py [plank|scap|knees|red] [pas]
import sys,os,glob,numpy as np
from PIL import Image
from scipy.ndimage import map_coordinates,gaussian_filter
from concurrent.futures import ProcessPoolExecutor
OUT='hf/assets/rig';C='hf/assets/cut/';N=40
def sm(x,a,b): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def load(p):
    a=np.asarray(Image.open(p).convert('RGBA')).astype(np.float32)/255; a=a.copy(); a[...,:3]*=a[...,3:]; return a
def grid(a): return np.meshgrid(np.arange(a.shape[1],dtype=np.float32),np.arange(a.shape[0],dtype=np.float32))
def samp(a,sx,sy): return np.dstack([np.clip(map_coordinates(a[...,k],[sy,sx],order=3,mode='constant',prefilter=True),0,1) for k in range(4)])
def over(t,b): return t+b*(1-t[...,3:])
def save(o,p):
    al=np.clip(o[...,3:],0,1); rgb=np.where(al>1e-3,o[...,:3]/np.maximum(al,1e-4),0)
    Image.fromarray((np.clip(np.dstack([rgb,al]),0,1)*255+.5).astype(np.uint8),'RGBA').save(p,quality=90)
def tint(a,x,y,cx,cy,rx,ry,ang,q):
    """rougit la peau DANS le corps (le masque suit ensuite la déformation)"""
    c,s=np.cos(np.radians(ang)),np.sin(np.radians(ang)); u=(c*(x-cx)+s*(y-cy))/rx; v=(-s*(x-cx)+c*(y-cy))/ry
    m=(1-sm(np.hypot(u,v),.35,1))*q; al=np.maximum(a[...,3],1e-4); lum=a[...,:3].mean(2)/al
    m=m*sm(lum,.17,.32); b=a.copy()
    for k,g in enumerate((1.25,.28,.28)): b[...,k]=a[...,k]*(1-m)+np.clip(lum*g+(.12 if k==0 else 0),0,1)*al*m
    return b
# ---------- planche : jambes droites (pivot pieds), buste droit (pivot épaule), pli à la taille
def plank(k,red=0):
    a=load(C+'08_plank_up.png')[:880]; x,y=grid(a); D=84*k/(N-1)
    # ombre au sol fixe, séparée du corps
    ly=np.interp(x[0],[0,129,130,150,300,928],[2000,2000,801,797,770,770])[None]
    m=(y>ly)[...,None]; sh=a*m; body=a*(1-m)
    if red: body=tint(body,x,y,588,598,85,40,-28,red)
    f=np.interp(np.arange(928),[0,120,470,700,928],[0,0,1,0,0]); f=gaussian_filter(f,26); f=f*sm(np.arange(928),125,240); f[720:]=0; f=gaussian_filter(f,4); f[:125]=0
    b=samp(body,x,y-D*f[None])
    return over(b,sh)
# ---------- pompe d'omoplates : tête et poitrine descendent entre des bras fixes
def scap(k):
    a=np.pad(load(C+'12_pushup_scap.png')[:860],((40,0),(0,0),(0,0))); x,y=grid(a); D=-20+60*k/(N-1)
    f=(1-sm(np.abs(x-460),95,330))*(1-np.clip((y-300)/440,0,1)**1.3)
    return samp(a,x,y-D*f)
# ---------- genoux : bassin qui bascule, cuisses vers l'avant, tibias qui pendent
PX,PY=434,628
def knees(k):
    a=load('tools/dead_hang.png')
    x,y=grid(a); q=abs(k)/(N-1); s=1 if k>=0 else -1
    if q: a=tint(a,x,y,PX+s*78,PY-52,58,95,s*8,.85*sm(q,.25,.9))
    # bas du short relevé sur le dessin (distance à l'axe -> hauteur)
    d=np.abs(x-434); hem=np.interp(d,[0,24,36,50,70,85,100,110,120,130],[845,845,848,850,848,845,840,834,830,830]).astype(np.float32)
    leg=np.clip(y-hem,0,1); top=a*(1-np.clip(y-hem-3*max(0,1-20*q),0,1))[...,None]
    aa=np.clip(gaussian_filter(a[...,3],1.3)*2.4-1.4,0,1); la=a*(aa/np.maximum(a[...,3],1e-3)).clip(0,1)[...,None]  # jambes sans liseré blanc
    TH=np.radians(20*q)*s
    th=TH*sm(y,PY-230,PY+40); c,sn=np.cos(th),np.sin(th); dx,dy=x-PX,y-PY
    u=c*dx-sn*dy; v=sn*dx+c*dy; k1=1-.40*q; v=np.where(v>0,v/k1,v)
    out=samp(top,PX+u,PY+v); sho=out[...,3].copy()   # l'arrondi du genou ne s'applique que devant le short
    ct,st=np.cos(TH),np.sin(TH); ph=np.radians(7*q)*s; cp,sp=np.cos(ph),np.sin(ph); sc=1+.07*q
    for side in ((1,-1) if s>0 else (-1,1)):
        L=la*(leg*((x-434)*side>0)*((np.abs((x-434)*side-62)<60)|(y>875)))[...,None]
        ax=434+side*62; cut=48*q+14*sm(q,0,.05); ay=836
        rx,ry=(ax-PX),(ay-PY)*k1+14*sm(q,0,.05)-24*sm(q,0,.35)-32*q          # sommet du genou dans le repère du bassin
        Dx=PX+ct*rx+st*ry; Dy=PY-st*rx+ct*ry
        X,Y=x-Dx,y-Dy; U=(cp*X-sp*Y)/sc; V=(sp*X+cp*Y)/sc
        p=samp(L,ax+U,ay+cut+V)
        if 0<q<.45:   # peau prolongée SOUS le short : jamais de vide à l'ourlet
            un=samp(L,ax+U,ay+cut+np.maximum(V,8))*((V>-50)&(V<10))[...,None]; out=over(out,un)
        # sommet arrondi du genou quand la cuisse pointe vers l'avant
        ry=max(58*q_s(q),1)   # l'arrondi du genou se creuse avec la montée
        d=np.hypot(U/57,np.minimum(V-ry,0)/ry); capm=np.clip((1-d)*min(40,ry),0,1) if q else 1
        capm=np.where(V>=ry,1,1-sho*(1-capm))*np.clip(V+1,0,1)
        out=over(p*capm[...,None],out)
    return out
def torso():
    a=load(C+'06_torso_side.png'); x,y=grid(a); return tint(a,x,y,560,540,105,170,12,.75)*np.clip(y/(.22*a.shape[0]),0,1)[...,None]  # même fondu du cou que la scène
def q_s(q): return float(np.clip(q/.2,0,1))
def job(t):
    n,k=t
    if n=='plank': save(plank(k),f'{OUT}/plank_{k:02d}.webp')
    if n=='red': save(plank(0,.8),f'{OUT}/plank_red.webp')
    if n=='torso': save(torso(),f'{OUT}/torso_red.webp')
    if n=='scap': save(scap(k),f'{OUT}/scap_{k:02d}.webp')
    if n=='knees': save(knees(k),f"{OUT}/knees{'R' if k>=0 else 'L'}_{abs(k):02d}.webp")
if __name__=='__main__':
    os.makedirs(OUT,exist_ok=True); w=sys.argv[1:2] or ['plank','scap','knees','red','torso']; st=int(sys.argv[2]) if len(sys.argv)>2 else 1
    J=[]
    for n in w: J+=[(n,k) for k in (range(-N+1,N,st) if n=='knees' else [0] if n in ('red','torso') else range(0,N,st))]
    with ProcessPoolExecutor(4) as e: list(e.map(job,J))
