# Découpe + recadrage plan poitrine (crop 1440x2560 depuis 2160x3840) -> assets/facecam.mp4 + assets/voice.wav (-14 LUFS)
import json, subprocess, os
D='/home/user/Vid-o/repetitions/'; R=D+'raw/'; os.makedirs(R+'seg',exist_ok=True); os.makedirs(D+'assets',exist_ok=True)
CROP='crop=1440:2560:380:740,scale=1080:1920:flags=lanczos,unsharp=5:5:0.4,fps=30'
p=json.load(open(D+'plan.json')); L=[]
import wave, numpy as np
FPS=30; w=wave.open(R+'a48.wav'); A=np.frombuffer(w.readframes(w.getnframes()),np.int16); V=[]
for s in p:   # synchro : bornes calées sur la grille image, son coupé aux mêmes bornes exactes
    f0=round(s['src_in']*FPS); f1=max(f0+1,round(s['src_out']*FPS)); s['n']=f1-f0; s['src_in']=f0/FPS
    V.append(A[f0*1600:f1*1600])
for s in p:
    f=R+'seg/'+s['id']+'.mp4'; L.append("file '%s'"%f)
    subprocess.run(['ffmpeg','-v','error','-y','-ss',f"{s['src_in']:.5f}",'-i',R+s['src'],'-frames:v',str(s['n']),'-an','-vf',CROP,
      '-c:v','libx264','-crf','14','-preset','fast','-pix_fmt','yuv420p',f],check=True)
open(R+'seg/list.txt','w').write('\n'.join(L))
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',R+'seg/list.txt','-an','-c:v','libx264','-crf','14','-preset','medium','-pix_fmt','yuv420p','-movflags','+faststart',D+'assets/facecam.mp4'],check=True)
v=np.concatenate(V); ww=wave.open(R+'voice_raw.wav','wb'); ww.setnchannels(1); ww.setsampwidth(2); ww.setframerate(48000); ww.writeframes(v.tobytes()); ww.close()
subprocess.run(['ffmpeg','-v','error','-y','-i',R+'voice_raw.wav','-af','highpass=f=80,loudnorm=I=-14:TP=-1.5:LRA=11','-ar','48000',D+'assets/voice.wav'],check=True)
print('images',sum(s['n'] for s in p),'=',round(sum(s['n'] for s in p)/FPS,3),'s ; son',round(len(v)/48000,3),'s')
print('ok')
