# NB : vidéo et son de chaque plan = exactement N/30 s (sinon dérive A/V au concat)
# plan.json -> assets/facecam.mp4 (1080x1920 30fps, recadrage visage par plan, -14 LUFS)
import json, subprocess, os
B='/home/user/Vid-o/top10-epaules/'; R=B+'raw/'; os.makedirs(B+'assets',exist_ok=True); os.makedirs(R+'seg',exist_ok=True)
P=json.load(open(B+'plan.json')); L=[]
for s in P:
    d=round((s['src_out']-s['src_in'])*30)/30; o=R+f"seg/{s['id']}_{s['src_in']}.mp4"; cw,ch,cx,cy=s['crop']
    L.append(f"file '{o}'")
    if os.path.exists(o): continue
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(s['src_in']),'-t',f'{d:.3f}','-i',R+'IMG_1612.MOV',
      '-filter_complex',f"[0:v]crop={cw}:{ch}:{cx}:{cy},scale=1080:1920:flags=lanczos,unsharp=5:5:0.4:5:5:0,fps=30,format=yuv420p[v];[0:a]aresample=48000,apad,atrim=0:{d:.3f}[au]",
      '-map','[v]','-map','[au]','-frames:v',str(round(d*30)),'-c:v','libx264','-crf','14','-preset','fast','-c:a','pcm_s16le',o],check=True)
open(R+'seg/list.txt','w').write('\n'.join(L))
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',R+'seg/list.txt','-c:v','libx264','-crf','14','-preset','medium','-pix_fmt','yuv420p',
  '-af','loudnorm=I=-14:TP=-1.5:LRA=11','-ar','48000','-c:a','aac','-b:a','256k',B+'assets/facecam.mp4'],check=True)
print('ok')
