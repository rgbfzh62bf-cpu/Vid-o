# plan.json -> assets/facecam.mp4 (1080x1920 30 i/s, recadrage visage par prise, punch-in alterné, -14 LUFS)
import json, subprocess, os
B='/home/user/Vid-o/top10-biceps/'; R=B+'raw/'; os.makedirs(B+'assets',exist_ok=True); os.makedirs(R+'seg',exist_ok=True)
P=json.load(open(B+'plan.json')); W,H=2160,3840; FY=0.33
HALF=290   # demi-largeur visage (source, px)
LEFT=0.49  # bord gauche du visage en sortie (colonne des cases finit à 0,451)
FL=json.load(open(B+'face_left_pass1.json')) if os.path.exists(B+'face_left_pass1.json') else {}
REF_LEFT=0.42  # bord gauche visage (haar) comme la réf
import statistics; MED=statistics.median(FL.values()) if FL else TARGET
L=[]
for s in P:
    # bord gauche visage en px source, mesuré en passe 1 (zoom 1,45/1,6, x0 = fx*W-290-0,49*cw)
    Z1=1.45 if s['zoom']==1.3 else 1.6; cw1=W/Z1; x01=s['fx']*W-HALF-LEFT*cw1
    Ls=x01+FL.get(s['take'],MED)*cw1
    Z=1.65 if s['zoom']==1.3 else 1.8   # taille visage ~ réf (largeur ~0,47)
    cw,ch=W/Z,H/Z
    x0=min(max(Ls-REF_LEFT*cw,0),W-cw); y0=min(max(s['fy']*H-FY*ch,0),H-ch)   # pas de miroir : x0 >= 0
    cw,ch,x0,y0=[int(round(v/2)*2) for v in (cw,ch,x0,y0)]
    geo=f"crop={cw}:{ch}:{x0}:{y0}"
    n=max(1,round((s['src_out']-s['src_in'])*30)); d=n/30; o=R+f"seg/{s['id']}.mov"
    subprocess.run(['ffmpeg','-v','error','-y','-ss',f"{s['src_in']:.3f}",'-i',R+'IMG_1621.MOV','-t',f'{d+0.5:.3f}',
      '-filter_complex',f"[0:v]{geo},scale=1080:1920:flags=lanczos,fps=30,trim=end_frame={n},setpts=PTS-STARTPTS,format=yuv420p[v];[0:a]aresample=48000,apad,atrim=end_sample={round(d*48000)},asetpts=PTS-STARTPTS[au]",
      '-map','[v]','-map','[au]','-c:v','libx264','-crf','12','-preset','fast','-c:a','pcm_s16le',o],check=True)
    L.append(f"file '{o}'")
T=0;C=[]
for s in P:
    d=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',R+f"seg/{s['id']}.mov"],capture_output=True,text=True).stdout)
    C.append({'id':s['id'],'take':s['take'],'start':round(T,3)}); T+=d
json.dump(C,open(B+'cuts.json','w'),indent=0)
open(R+'seg/list.txt','w').write('\n'.join(L))
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',R+'seg/list.txt','-c:v','libx264','-crf','14','-preset','medium','-pix_fmt','yuv420p',
  '-af','loudnorm=I=-14:TP=-1.5:LRA=11','-ar','48000','-c:a','aac','-b:a','256k',B+'assets/facecam.mp4'],check=True)
print('ok')
