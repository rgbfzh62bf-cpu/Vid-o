# plan.json -> assets/facecam.mp4 (1080x1920 30fps, haut étiré pour place du titre, netteté, son padé, -14 LUFS)
import os as _o; B=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)))+'/'
import json as _j; CFG=_j.load(open(B+'project.json'))
import json, subprocess, os
R=B+'raw/'; os.makedirs(B+'assets',exist_ok=True); os.makedirs(R+'seg',exist_ok=True)
P=json.load(open(B+'plan.json'))
geo=("scale=1080:1920:flags=lanczos,split[a][b];"
     "[a]crop=1080:288:0:0,scale=1080:360:flags=lanczos[t];"
     "[b]crop=1080:1560:0:288[m];[t][m]vstack,unsharp=5:5:0.6:5:5:0,fps=30,format=yuv420p[v]")
L=[]
for s in P:
    d=s['src_out']-s['src_in']; o=R+f"seg/{s['id']}.mp4"
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(s['src_in']),'-t',f'{d:.3f}','-i',R+s.get('src',CFG['src']),
      '-filter_complex',f"[0:v]{geo};[0:a]aresample=48000,apad,atrim=0:{d:.3f}[au]",'-map','[v]','-map','[au]',
      '-c:v','libx264','-crf','14','-preset','fast','-c:a','pcm_s16le',o],check=True)
    L.append(f"file '{o}'")
open(R+'seg/list.txt','w').write('\n'.join(L))
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',R+'seg/list.txt','-c:v','libx264','-crf','12','-preset','medium','-pix_fmt','yuv420p',
  '-af','loudnorm=I=-14:TP=-1.5:LRA=11','-ar','48000','-c:a','aac','-b:a','256k',B+'assets/facecam.mp4'],check=True)
print('ok')
