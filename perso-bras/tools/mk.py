# dessins/*.png -> hf/assets/p/*.png : détourage + teinte réf + nettoyage + rognage ; variantes colorées (masques couleur des éditions RunComfy)
import numpy as np, subprocess, os
from PIL import Image, ImageDraw
from scipy import ndimage
D='dessins/'; O='hf/assets/p/'; os.makedirs(O,exist_ok=True)
X=[0,33,82,128,159,180,202,223,255]; Y=[0,15,45,62,72,80,92,110,150]; LUT=np.interp(np.arange(256),X,Y)
COL={'r':(132,72,75),'g':(45,100,46),'b':(69,86,128)}
def cut(path,ns=0):
    im=np.asarray(Image.open(path).convert('RGB')).astype(np.float32); lum=im.min(axis=2)
    near=lum>222; lab,_=ndimage.label(near)
    border=set(np.unique(np.concatenate([lab[0],lab[-1],lab[:,0],lab[:,-1]])))-{0}
    bg=np.isin(lab,list(border))
    sizes=ndimage.sum(near,lab,range(1,lab.max()+1)); means=ndimage.mean(lum,lab,range(1,lab.max()+1))
    bg|=np.isin(lab,[i+1 for i,(n,mu) in enumerate(zip(sizes,means)) if n>1500 and mu>242])
    bg=ndimage.binary_dilation(bg,iterations=1)
    a=np.where(bg,np.clip((250-lum)/28,0,1),1.0)
    # garde les gros morceaux seulement (vire traces d'UI)
    fg=a>0.3; l2,n2=ndimage.label(fg)
    if n2>1:
        s2=ndimage.sum(fg,l2,range(1,n2+1)); keep=[i+1 for i,s in enumerate(s2) if s>0.02*s2.max()]
        a=a*ndimage.binary_dilation(np.isin(l2,keep),iterations=3)
    if ns:
        ys=np.where(a.max(1)>0.3)[0]; y0=int(ys[-1]-(ys[-1]-ys[0])*ns); a[y0:][lum[y0:]>185]=0
    a=ndimage.gaussian_filter(a,0.6)
    t=np.stack([LUT[im[...,c].astype(np.uint8)] for c in range(3)],-1)
    return t,a,im
def hue_masks(path,shape):
    c=Image.open(path).convert('RGB').resize((shape[1],shape[0]))
    h=np.asarray(c.convert('HSV')).astype(int); s=h[...,1]>90; v=h[...,2]>60
    H=h[...,0]
    return {'r':s&v&((H>=235)|(H<12)),'g':s&v&(H>=55)&(H<115),'b':s&v&(H>=135)&(H<185)}
def paint(t,a,mask,col):
    m=ndimage.gaussian_filter(ndimage.binary_opening(mask,iterations=2).astype(np.float32),2.0)*0.92
    L=t.mean(2); ref=np.median(L[mask]) if mask.sum() else 60
    sh=np.clip(L/ref,0.45,1.6)[...,None]*np.array(col,np.float32)
    return t*(1-m[...,None])+np.clip(sh,0,255)*m[...,None]
def save(name,t,a,box):
    rgba=np.dstack([np.clip(t,0,255),a*255]).astype(np.uint8)
    Image.fromarray(rgba,'RGBA').crop(box).save(O+name+'.png')
def bbox(a,crop=None,pad=6):
    if crop: a=a.copy(); x0,y0,x1,y1=crop; m=np.zeros_like(a); m[y0:y1,x0:x1]=1; a*=m
    ys,xs=np.where(a>0.05); return (max(xs.min()-pad,0),max(ys.min()-pad,0),min(xs.max()+pad,a.shape[1]),min(ys.max()+pad,a.shape[0]))
# base -> (crop région, variantes {nom:(image couleur, {hue source: couleur cible})})
SPEC={
 'back_flex':(None,{'bi':(None,None)}),
 'biceps_close':(None,{'bi':('biceps_close_bi',{'r':'r'})}),
 'curl':((0,0,9999,760),{}),
 'side_flex':(None,{'tf':('side_flex_tri_fa',{'b':'b','g':'g','r':'r'}),'t':('side_flex_tri_fa',{'b':'b'}),'fa':('side_flex_tri_fa',{'g':'g'})}),
 'hand_three':(None,{}),'diamond':(None,{}),
 'hang_low':(None,{'h':('hang_low_hands',{'r':'r'}),'bi':('hang_low_bi_fa',{'r':'r'}),'bifa':('hang_low_bi_fa',{'r':'r','g':'g'})}),
 'pull_top':(None,{}),'pushup_top':(None,{}),'pushup_down':(None,{}),'dead_hang':(None,{}),
 'towel_full':(None,{'fa':('towel_full_fa',{'r':'r'})}),'towels_bar':(None,{}),
 'pointing':(None,{}),'forearms':((0,300,9999,9999),{'fa':('forearms_fa',{'g':'g'})}),'front_hold':(None,{}),
}
NS={}
for k,(crop,var) in SPEC.items():
    t,a,im=cut(D+k+'.png',NS.get(k,0)); box=bbox(a,crop)
    if crop: x0,y0,x1,y1=crop; m=np.zeros_like(a); m[y0:y1,x0:x1]=1; a=a*m
    save(k,t,a,box)
    for v,(cimg,mp) in var.items():
        tt=t.copy()
        if cimg is None:  # back_flex : bras (épaule->coude) dessiné à la main
            mk=Image.new('L',(a.shape[1],a.shape[0]),0)
            ImageDraw.Draw(mk).polygon([(495,292),(580,285),(588,232),(598,198),(628,190),(652,330),(648,392),(570,392),(500,382),(468,350)],fill=255)
            tt=paint(tt,a,(np.asarray(mk)>0)&(a>0.5),COL['r'])
        else:
            M=hue_masks(D+'col/'+cimg+'.png',a.shape)
            for src,dst in mp.items(): tt=paint(tt,a,M[src]&(a>0.5),COL[dst])
        save(f'{k}_{v}',tt,a,box)
    print(k,box,list(var))
