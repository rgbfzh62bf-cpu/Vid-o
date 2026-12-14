"""DA « couleur du haut » : détecte la couleur du vêtement dans la vidéo caméra et l'applique comme couleur d'accent.
Usage : python3 tools/accent.py            -> détecte sur assets/facecam.mp4 et applique
        python3 tools/accent.py "#F2C200"  -> force une couleur
Haut sans couleur (noir/blanc/gris uni) -> accent blanc (style A)."""
import sys, json, subprocess, colorsys, pathlib, glob, numpy as np
P=pathlib.Path(__file__).resolve().parent.parent; J=P/'accent.json'
cur=json.load(open(J))['accent'] if J.exists() else '#E3262E'
def detect():
    cols=[]
    for t in (3,15,30):
        raw=subprocess.run(['ffmpeg','-v','error','-ss',str(t),'-i',str(P/'assets/facecam.mp4'),'-frames:v','1',
            '-vf','crop=680:520:200:1300,scale=170:130','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
        if raw: cols.append(np.frombuffer(raw,np.uint8).reshape(-1,3)/255.)
    px=np.concatenate(cols); hsv=np.array([colorsys.rgb_to_hsv(*p) for p in px])
    m=(hsv[:,1]>0.45)&(hsv[:,2]>0.3)
    if m.mean()<0.02: return '#FFFFFF', m.mean()
    h=hsv[m,0]; hist,edges=np.histogram(h,bins=36,range=(0,1)); k=hist.argmax(); sel=m.copy(); sel[m]=(h>=edges[k]-0.03)&(h<=edges[k+1]+0.03)
    hh=float(np.median(hsv[sel,0])); r,g,b=colorsys.hsv_to_rgb(hh,0.85,0.92)  # couleur vive, lisible
    return '#%02X%02X%02X'%(int(r*255),int(g*255),int(b*255)), m.mean()
new,share=(sys.argv[1].upper(),None) if len(sys.argv)>1 else detect()
for f in glob.glob(str(P/'compositions/*.html'))+[str(P/'tools/captions.tpl.html')]:
    s=open(f).read(); s2=s.replace(cur,new).replace(cur.lower(),new); open(f,'w').write(s2)
json.dump({'accent':new},open(J,'w'))
print('accent',cur,'->',new,'(part colorée %.1f%%)'%(share*100) if share is not None else '')
