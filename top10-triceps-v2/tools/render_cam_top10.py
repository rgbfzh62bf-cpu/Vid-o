# plan.json -> assets/facecam.mp4 (1080x1920 30fps, netteté, -14 LUFS). Pas d'étirement : le rush a déjà de la place en haut.
import json, subprocess, os, numpy as np
B=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'; R=B+'raw/'; os.makedirs(R+'seg',exist_ok=True)
P=json.load(open(B+'plan.json')); L=[]
# Cadrage = réf épaules 16/12 (mesuré haar sur 186 images) : visage centre x690 y979, largeur 462 px, zoom alterné ±3 % par phrase (réf p10-p90 430-491).
# raw/faces.json = centre visage (x,y,largeur) par plan, échelle 1080x1920 (détection OpenCV)
# raw/track.json (tools/track_faces.py, YuNet) = visage toutes les 0,2 s par plan -> le cadrage SUIT la tête (jamais décentré en début de plan).
# YuNet -> haar : largeur x1.189, centre +8 px en y  => cibles YuNet : TY 987, REFW 389.
TR=json.load(open(R+"track.json")); TY=987; TX=690; REFW=462/1.189; ALT=[0.97,1.03]; PAD=0  # sans miroir
F={k:[float(np.median([p[i] for p in v])) for i in (1,2,3)] for k,v in TR.items()}
sent=[]; [sent.append(q['id'].rsplit('_',1)[0]) for q in P if q['id'].rsplit('_',1)[0] not in sent]
ZS={}
for i,sid in enumerate(sent):
    segs=[q for q in P if q['id'].rsplit('_',1)[0]==sid]
    ZS[sid]=REFW/(sum(F[q['id']][2] for q in segs)/len(segs))*ALT[i%2]
print({k:round(v,2) for k,v in ZS.items()})
FOLLOW=False   # True = le cadre suit la tête ; REFUSÉ par le user le 16/12 -> cadre fixe par plan
def lerp(pts):   # [(t,v)...] -> expression ffmpeg linéaire par morceaux en t
    e=f"{pts[-1][1]:.1f}"
    for (t0,v0),(t1,v1) in reversed(list(zip(pts,pts[1:]))):
        e=f"if(lt(n/30,{t1:.2f}),{v0:.1f}+({v1-v0:.1f})*(n/30-{t0:.2f})/{t1-t0:.2f},{e})"
    return f"if(lt(n/30,{pts[0][0]:.2f}),{pts[0][1]:.1f},{e})"
def geo(seg):
    z=ZS[seg.rsplit('_',1)[0]]; w,h=1080/z,1920/z
    xs=[(t,max(0,min(1080-w,fx-TX/z))) for t,fx,fy,fw in TR[seg]]
    ys=[(t,max(0,min(1920-h,fy-TY/z))) for t,fx,fy,fw in TR[seg]]
    if not FOLLOW:   # cadre FIXE par plan (user 16/12 : pas de suivi caméra) = position médiane du visage dans le plan
        xs=[(0,float(np.median([v for _,v in xs])))]; ys=[(0,float(np.median([v for _,v in ys])))]
    return (f"fps=30,scale=1080:1920:flags=lanczos,"
            f"crop=w={w:.1f}:h={h:.1f}:x='{lerp(xs)}':y='{lerp(ys)}',scale=1080:1920:flags=lanczos")
import sys
if "--dry" in sys.argv: sys.exit()
for s in P:
    import math; d=math.ceil((s['src_out']-s['src_in'])*30-1e-6)/30; o=R+f"seg/{s['id']}.mp4"
    L.append(f"file '{o}'")
    if "--reuse" in sys.argv and os.path.exists(o): continue   # --reuse : ne refait que les morceaux supprimés
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(s['src_in']),'-t',f'{d:.3f}','-i',R+s['src'],
      '-filter_complex',f"[0:v]{geo(s['id'])},unsharp=5:5:0.5:5:5:0,format=yuv420p[v];[0:a]aresample=48000,apad,atrim=0:{d:.3f}[au]",
      '-map','[v]','-map','[au]','-c:v','libx264','-crf','14','-preset','medium','-c:a','pcm_s16le','-t',f'{d:.4f}',o],check=True)
open(R+'seg/list.txt','w').write('\n'.join(L))
# SPEED : accélération uniforme (voix à hauteur normale) — débit naturel 2,9 mots/s -> ~3,35 (validé user 16/12 : « accélère un petit peu »)
SPEED=1.15
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',R+'seg/list.txt',
  '-filter_complex',f'[0:v]setpts=PTS/{SPEED},fps=30[v];[0:a]atempo={SPEED},loudnorm=I=-14:TP=-1.5:LRA=11[a]','-map','[v]','-map','[a]',
  '-c:v','libx264','-crf','14','-preset','medium','-pix_fmt','yuv420p','-ar','48000','-c:a','aac','-b:a','256k',B+'assets/facecam.mp4'],check=True)
print('ok')
