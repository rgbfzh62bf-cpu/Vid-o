# Découpe + recadrage plan poitrine (crop 1440x2560 depuis 2160x3840) -> assets/facecam.mp4 + assets/voice.wav (-14 LUFS)
import json, subprocess, os
D='/home/user/Vid-o/proteines/'; R=D+'raw/'; os.makedirs(R+'seg',exist_ok=True); os.makedirs(D+'assets',exist_ok=True)
CROP='crop=1440:2560:122:909,scale=1080:1920:flags=lanczos,unsharp=5:5:0.4,fps=30'
p=json.load(open(D+'plan.json')); L=[]
for s in p:
    d=s['src_out']-s['src_in']; f=R+'seg/'+s['id']+'.mp4'; L.append("file '%s'"%f)
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(s['src_in']),'-t',f'{d:.3f}','-i',R+s['src'],'-vf',CROP,'-af','aresample=48000',
      '-c:v','libx264','-crf','14','-preset','fast','-pix_fmt','yuv420p','-c:a','pcm_s16le',f],check=True)
open(R+'seg/list.txt','w').write('\n'.join(L))
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',R+'seg/list.txt','-an','-c:v','libx264','-crf','14','-preset','medium','-pix_fmt','yuv420p','-movflags','+faststart',D+'assets/facecam.mp4'],check=True)
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',R+'seg/list.txt','-vn','-af','highpass=f=80,loudnorm=I=-14:TP=-1.5:LRA=11','-ar','48000',D+'assets/voice.wav'],check=True)
print('ok')
