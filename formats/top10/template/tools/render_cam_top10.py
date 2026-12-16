# plan.json -> assets/facecam.mp4 (1080x1920 30fps, netteté, -14 LUFS). Pas d'étirement : le rush a déjà de la place en haut.
import json, subprocess, os
B=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'; R=B+'raw/'; os.makedirs(R+'seg',exist_ok=True)
P=json.load(open(B+'plan.json')); L=[]
# Cadrage = réf épaules 16/12 (mesuré haar sur 186 images) : visage centre x690 y979, largeur 462 px, zoom alterné ±3 % par phrase (réf p10-p90 430-491).
# raw/faces.json = centre visage (x,y,largeur) par plan, échelle 1080x1920 (détection OpenCV)
F=json.load(open(R+"faces.json")); TY=979; TX=690; REFW=462; ALT=[0.97,1.03]; PAD=0  # sans miroir
sent=[]; [sent.append(q['id'].rsplit('_',1)[0]) for q in P if q['id'].rsplit('_',1)[0] not in sent]
ZS={}
for i,sid in enumerate(sent):
    segs=[q for q in P if q['id'].rsplit('_',1)[0]==sid]
    ZS[sid]=REFW/(sum(F[q['id']][2] for q in segs)/len(segs))*ALT[i%2]
print({k:round(v,2) for k,v in ZS.items()})
def geo(sid,fx,fy):
    z=ZS[sid]; w,h=1080/z,1920/z; x0=max(-PAD,min(1080-w,fx-TX/z))+PAD; y0=max(0,min(1920-h,fy-TY/z))
    return (f"scale=1080:1920:flags=lanczos,"
            f"crop={w:.1f}:{h:.1f}:{x0:.1f}:{y0:.1f},scale=1080:1920:flags=lanczos")
import sys
if "--dry" in sys.argv: sys.exit()
for s in P:
    import math; d=math.ceil((s['src_out']-s['src_in'])*30-1e-6)/30; o=R+f"seg/{s['id']}.mp4"
    L.append(f"file '{o}'")
    if "--reuse" in sys.argv and os.path.exists(o): continue   # --reuse : ne refait que les morceaux supprimés
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(s['src_in']),'-t',f'{d:.3f}','-i',R+s['src'],
      '-filter_complex',f"[0:v]{geo(s['id'].rsplit('_',1)[0],*F[s['id']][:2])},unsharp=5:5:0.5:5:5:0,fps=30,format=yuv420p[v];[0:a]aresample=48000,apad,atrim=0:{d:.3f}[au]",
      '-map','[v]','-map','[au]','-c:v','libx264','-crf','14','-preset','medium','-c:a','pcm_s16le','-t',f'{d:.4f}',o],check=True)
open(R+'seg/list.txt','w').write('\n'.join(L))
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',R+'seg/list.txt','-c:v','libx264','-crf','14','-preset','medium','-pix_fmt','yuv420p',
  '-af','loudnorm=I=-14:TP=-1.5:LRA=11','-ar','48000','-c:a','aac','-b:a','256k',B+'assets/facecam.mp4'],check=True)
print('ok')
