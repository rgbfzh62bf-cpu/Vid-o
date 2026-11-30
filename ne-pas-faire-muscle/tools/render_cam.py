# plan.json (+ vlead/vtail : images hors caméra en bord de plan remplacées par image figée regard caméra) -> assets/facecam.mp4 (1080x1920 30fps, haut étiré pour place du titre, netteté, son padé, -14 LUFS)
import json, subprocess, os
B='/home/user/Vid-o/ne-pas-faire-muscle/'; R=B+'raw/'; os.makedirs(B+'assets',exist_ok=True); os.makedirs(R+'seg',exist_ok=True)
P=json.load(open(B+'plan.json'))
geo=("scale=1080:1920:flags=lanczos,split[a][b];"
     "[a]crop=1080:288:0:0,scale=1080:440:flags=lanczos[t];"
     "[b]crop=1080:1480:0:288[m];[t][m]vstack,unsharp=5:5:0.6:5:5:0,fps=30,format=yuv420p[v]")
L=[]
for s in P:
    d=s['src_out']-s['src_in']; o=R+f"seg/{s['id']}.mp4"
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(s['src_in']),'-t',f'{d:.3f}','-i',R+s.get('src','IMG_1487.MOV'),
      '-filter_complex',f"[0:v]trim=start={min(s.get('vlead',0),0.27):.3f}:end={d-min(s.get('vtail',0),0.27):.3f},setpts=PTS-STARTPTS,tpad=start_mode=clone:start_duration={min(s.get('vlead',0),0.27):.3f}:stop_mode=clone:stop_duration={min(s.get('vtail',0),0.27):.3f},{geo};[0:a]aresample=48000,apad,atrim=0:{d:.3f}[au]",'-map','[v]','-map','[au]',
      '-c:v','libx264','-crf','12','-preset','medium','-c:a','pcm_s16le',o],check=True)
    L.append(f"file '{o}'")
open(R+'seg/list.txt','w').write('\n'.join(L))
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',R+'seg/list.txt','-vf','tpad=stop_mode=clone:stop_duration=2.0','-c:v','libx264','-crf','12','-preset','medium','-pix_fmt','yuv420p',
  '-af','loudnorm=I=-14:TP=-1.5:LRA=11,apad=pad_dur=2.0','-ar','48000','-c:a','aac','-b:a','256k',B+'assets/facecam.mp4'],check=True)
print('ok')
