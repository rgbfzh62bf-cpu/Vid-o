# Prises choisies -> plan.json (bornes énergie, pauses internes >0.22 s coupées, cadrage visage par plan)
import json, wave, numpy as np, cv2, sys
B='/home/user/Vid-o/top10-epaules/'; R=B+'raw/'
w=wave.open(R+'a.wav'); a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
hop=160; e=np.sqrt(np.convolve(a**2,np.ones(hop)/hop,'same')[::hop]); db=20*np.log10(e+1e-9); th=np.percentile(db,10)+14
S=[('intro',13.87,18.22),('n10',21.81,24.21),('l3',29.25,32.58),('l4',35.2,36.14),('n9',42.20,44.63),('l6',54.06,57.06),
   ('l7',62.06,63.82),('n8',68.41,71.07),('l10',88.98,93.26),('l11a',104.26,109.49),('l11b',113.01,114.42),
   ('n7',122.9,124.53),('l13a',133.86,135.22),('l13b',135.75,139.82),('n6',171.22,173.17),('l15a',186.69,189.48),('l15b',208.69,211.78),
   ('l16',218.15,223.60),('l17',230.40,235.92),('n5',240.51,243.90),('l19',248.95,252.63),('l20',257.69,261.13),
   ('n4',267.33,270.94),('l22a',317.05,320.38),('l22b',323.46,326.51),('l23a',363.40,365.05),('l23b',365.56,369.64),
   ('l24',374.29,376.86),('n3',392.33,395.89),('l27',408.23,410.85),('l28',415.87,417.84),('n2',428.55,431.37),
   ('l30',441.74,444.60),('l31a',457.58,460.42),('l31b',464.07,466.11),('n1pre',470.35,473.07),('l33',490.26,493.87),
   ('l34',503.48,508.03),('n1',512.33,515.26),('cta1',522.87,525.14),('cta2',530.79,533.78),('cta3',537.77,540.47)]
def snap(s0,s1):
    # resserre/étend aux bornes de parole réelles
    i0,i1=int(s0*100),int(s1*100); sp=db>th
    j=i0
    while j<i1 and not sp[j]: j+=1
    k=i1
    while k>j and not sp[k-1]: k-=1
    return j/100,k/100
P0,P1,GAP,KEEP=0.04,0.07,0.22,0.06
cas=cv2.CascadeClassifier(cv2.data.haarcascades+'haarcascade_frontalface_default.xml')
cap=cv2.VideoCapture(R+'IMG_1612.MOV')
def facemed(t0,t1):
    F=[]
    for t in np.linspace(t0+0.2,t1-0.2,4):
        cap.set(cv2.CAP_PROP_POS_MSEC,t*1000); ok,im=cap.read()
        if not ok: continue
        if im.shape[1]>im.shape[0]: im=cv2.rotate(im,cv2.ROTATE_90_CLOCKWISE)
        sm=cv2.resize(im,(540,960)); g=cv2.cvtColor(sm,cv2.COLOR_BGR2GRAY)
        f=cas.detectMultiScale(g,1.1,6,minSize=(70,70))
        if len(f): x,y,ww,hh=max(f,key=lambda r:r[2]); F.append(((x+ww/2)*4,(y+hh/2)*4,ww*4))
    return np.median(np.array(F),0) if F else None
TX,TY,TW=698,991,461   # visage cible (sortie 1080x1920), mesuré sur la réf
out=[];T=0;cuts=0
for sid,s0,s1 in S:
    s0,s1=snap(s0,s1)
    f=facemed(s0,s1); sc=max(TW/f[2],min(1.12*TW/f[2],TX/f[0])); cw,ch=1080/sc,1920/sc
    cx=min(max(f[0]-TX/sc,0),2160-cw); cy=min(max(f[1]-TY/sc,0),3840-ch)
    crop=[round(cw),round(ch),round(cx),round(cy)]
    i0,i1=int(s0*100),int(s1*100); sil=db[i0:i1]<th
    parts=[];st=s0;j=0;n=len(sil)
    while j<n:
        if sil[j]:
            k=j
            while k<n and sil[k]: k+=1
            if (k-j)/100>=GAP and j>0 and k<n: parts.append((st,s0+j/100+KEEP/2)); st=s0+k/100-KEEP/2; cuts+=1
            j=k
        else: j+=1
    parts.append((st,s1))
    for m,(p,q) in enumerate(parts):
        a0=p-(P0 if m==0 else 0); a1=q+(P1 if m==len(parts)-1 else 0)
        out.append({'id':f'{sid}_{m}','src_in':round(a0,3),'src_out':round(a1,3),'start':round(T,3),'crop':crop}); T+=a1-a0; out[-1]['end']=round(T,3)
    print(sid,round(s0,2),round(s1,2),'face',f.round(),'crop',crop,flush=True)
json.dump(out,open(B+'plan.json','w'),indent=1)
print('pauses coupées',cuts,'plans',len(out),'total',round(T,2))
