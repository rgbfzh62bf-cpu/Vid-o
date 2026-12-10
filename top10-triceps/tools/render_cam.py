# plan.json -> assets/facecam.mp4 (1080x1920 30fps, zoom 1.42x user à droite, netteté, -14 LUFS, +1.5 s tenu fin)
import json, subprocess, os
from concurrent.futures import ThreadPoolExecutor
B='/home/user/Vid-o/top10-triceps/'; R=B+'raw/'; os.makedirs(R+'seg',exist_ok=True)
P=json.load(open(B+'plan.json'))
geo="crop=1558:2770:58:127,scale=1080:1920:flags=lanczos,unsharp=5:5:0.5:5:5:0,fps=30,format=yuv420p"
def one(s):
    n=s['frames']; d=n/30; o=R+f"seg/{s['id']}.mp4"
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(s['src_in']),'-t',f'{d+0.5:.3f}','-i',R+s['src'],'-frames:v',str(n),
      '-filter_complex',f"[0:v]{geo}[v];[0:a]aresample=48000,apad,atrim=end_sample={round(d*48000)}[au]",'-map','[v]','-map','[au]',
      '-c:v','libx264','-crf','14','-preset','fast','-c:a','pcm_s16le',o],check=True)
    return f"file '{o}'"
with ThreadPoolExecutor(2) as ex: L=list(ex.map(one,P))
open(R+'seg/list.txt','w').write('\n'.join(L))
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',R+'seg/list.txt','-vf','tpad=stop_mode=clone:stop_duration=1.5','-c:v','libx264','-crf','14','-preset','medium','-pix_fmt','yuv420p',
  '-af','loudnorm=I=-14:TP=-1.5:LRA=11,apad=pad_dur=1.5','-ar','48000','-c:a','aac','-b:a','256k',B+'assets/facecam.mp4'],check=True)
print('ok')
