# raw/seg/*.mp4 (render_cam.py) -> assets/facecam_fast.mp4 : chaque plan coupé à une durée multiple d'une image
import os as _o; B=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)))+'/'
import json as _j; CFG=_j.load(open(B+'project.json'))
# (image et son identiques) puis concat filter -> aucune dérive voix/image. Usage : python3 tools/render_cam2.py [vitesse]
import json, subprocess, sys, math
S=float(sys.argv[1]) if len(sys.argv)>1 else CFG.get('speed',1.15)
P=json.load(open(B+'plan.json')); args=[]; f=[]; L=''
for k,s in enumerate(P):
    p=B+f"raw/seg/{s['id']}.mp4"; args+=['-i',p]
    d=[float(x) for x in subprocess.run(['ffprobe','-v','error','-show_entries','stream=duration','-of','csv=p=0',p],capture_output=True,text=True).stdout.split()]
    d=math.floor(min(d)*30)/30
    f.append(f"[{k}:v]trim=end={d:.4f},setpts=PTS-STARTPTS[v{k}];[{k}:a]atrim=end={d:.4f},asetpts=PTS-STARTPTS[a{k}]"); L+=f"[v{k}][a{k}]"
f.append(f"{L}concat=n={len(P)}:v=1:a=1[cv][ca];[cv]setpts=PTS/{S},fps=30,format=yuv420p[v];[ca]atempo={S},highpass=f=80,afftdn=nf=-28,equalizer=f=250:t=q:w=1.2:g=-2,equalizer=f=3200:t=q:w=1:g=2.5,acompressor=threshold=-22dB:ratio=3:attack=8:release=120:makeup=2,loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000[au]")
subprocess.run(['ffmpeg','-v','error','-y']+args+['-filter_complex',';'.join(f),'-map','[v]','-map','[au]',
  '-c:v','libx264','-crf','14','-preset','fast','-g','30','-c:a','aac','-b:a','256k',B+'assets/facecam_fast.mp4'],check=True)
print('ok')
