# plan.json -> assets/facecam.mp4 (1080x1920 30fps, netteté, -14 LUFS). Pas d'étirement : le rush a déjà de la place en haut.
import json, subprocess, os
B='/home/user/Vid-o/top10-exos/'; R=B+'raw/'; os.makedirs(R+'seg',exist_ok=True)
P=json.load(open(B+'plan.json')); L=[]
for s in P:
    import math; d=math.ceil((s['src_out']-s['src_in'])*30-1e-6)/30; o=R+f"seg/{s['id']}.mp4"
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(s['src_in']),'-t',f'{d:.3f}','-i',R+s['src'],
      '-filter_complex',f"[0:v]scale=1080:1920:flags=lanczos,unsharp=5:5:0.5:5:5:0,fps=30,format=yuv420p[v];[0:a]aresample=48000,apad,atrim=0:{d:.3f}[au]",
      '-map','[v]','-map','[au]','-c:v','libx264','-crf','14','-preset','medium','-c:a','pcm_s16le','-t',f'{d:.4f}',o],check=True)
    L.append(f"file '{o}'")
open(R+'seg/list.txt','w').write('\n'.join(L))
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',R+'seg/list.txt','-c:v','libx264','-crf','14','-preset','medium','-pix_fmt','yuv420p',
  '-af','loudnorm=I=-14:TP=-1.5:LRA=11','-ar','48000','-c:a','aac','-b:a','256k',B+'assets/facecam.mp4'],check=True)
print('ok')
