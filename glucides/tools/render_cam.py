# Découpe + recadrage plan poitrine (crop 1440x2560 depuis 2160x3840) -> assets/facecam.mp4 + assets/voice.wav (-14 LUFS)
import json, subprocess, os
D='/home/user/Vid-o/glucides/'; R=D+'raw/'; os.makedirs(R+'seg',exist_ok=True); os.makedirs(D+'assets',exist_ok=True)
CROP='crop=1404:2496:395:1131,scale=1296:2304:flags=lanczos,unsharp=5:5:0.4,fps=30'   # 1.2x : marge de netteté pour les micro-zooms
p=json.load(open(D+'plan.json')); L=[]
import wave, numpy as np
FPS=30; w=wave.open(R+'a48.wav'); A=np.frombuffer(w.readframes(w.getnframes()),np.int16); V=[]
for s in p:   # synchro : bornes calées sur la grille image, son coupé aux mêmes bornes exactes
    f0=round(s['src_in']*FPS); f1=max(f0+1,round(s['src_out']*FPS)); s['n']=f1-f0; s['src_in']=f0/FPS
    V.append(A[f0*1600:f1*1600])
MORPH=False   # RÈGLE (user 15/12, finale) : coupes BRUTES, pas de transition. Mettre True seulement si le user demande des morph cuts.
XF=4   # (option) jamais de saut aux coupes -> « morph cut » : XF images interpolées (flux optique minterpolate)
       # de la dernière image de la coupe précédente vers l'image XF de la nouvelle. Son intact, durée inchangée.
import tempfile, shutil
enc=['-c:v','libx264','-crf','14','-preset','fast','-pix_fmt','yuv420p']
prev=None
from concurrent.futures import ThreadPoolExecutor
def seg(s): subprocess.run(['ffmpeg','-v','error','-y','-threads','2','-ss',f"{s['src_in']:.5f}",'-i',R+s['src'],'-frames:v',str(s['n']),'-an','-vf',CROP]+enc+[R+'seg/'+s['id']+'.mp4'],check=True)
if not MORPH:
    with ThreadPoolExecutor(2) as ex: list(ex.map(seg,p))
for i,s in enumerate(p):
    f=R+'seg/'+s['id']+'.mp4'; L.append("file '%s'"%f)
    q=p[i-1] if i else None
    jump=MORPH and q is not None and abs(q['src_in']+q['n']/FPS-s['src_in'])>0.5/FPS and s['n']>=3
    xf=min(XF,s['n']-2)   # morceau court : fondu raccourci
    raw=f if not jump else f+'.raw.mp4'
    if not MORPH: continue   # déjà encodés en parallèle ci-dessus
    subprocess.run(['ffmpeg','-v','error','-y','-ss',f"{s['src_in']:.5f}",'-i',R+s['src'],'-frames:v',str(s['n']),'-an','-vf',CROP]+enc+[raw],check=True)
    if jump:
        t=tempfile.mkdtemp()
        subprocess.run(['ffmpeg','-v','error','-y','-sseof','-0.2','-i',prev,'-update','1','-frames:v','999',t+'/0.png'],check=True)   # dernière image affichée
        subprocess.run(['ffmpeg','-v','error','-y','-i',raw,'-vf',f'select=eq(n\\,{xf})','-frames:v','1',t+'/1.png'],check=True)
        shutil.copy(t+'/1.png',t+'/2.png'); shutil.copy(t+'/1.png',t+'/3.png')
        subprocess.run(['ffmpeg','-v','error','-y','-framerate','1','-start_number','0','-i',t+'/%d.png','-vf',f'minterpolate=fps={xf+1}:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1','-pix_fmt','rgb24',t+'/i_%02d.png'],check=True)
        fc=f"[0:v]trim=end_frame={xf},fps={FPS},format=yuv420p,setpts=N/{FPS}/TB[m];[1:v]trim=start_frame={xf},setpts=PTS-STARTPTS[b];[m][b]concat=n=2:v=1[x]"
        subprocess.run(['ffmpeg','-v','error','-y','-framerate',str(FPS),'-start_number','2','-i',t+'/i_%02d.png','-i',raw,'-filter_complex',fc,'-map','[x]','-frames:v',str(s['n'])]+enc+[f],check=True)
        shutil.rmtree(t); os.remove(raw)
    prev=f
open(R+'seg/list.txt','w').write('\n'.join(L))
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',R+'seg/list.txt','-an','-c:v','libx264','-crf','14','-preset','medium','-pix_fmt','yuv420p','-movflags','+faststart',D+'assets/facecam.mp4'],check=True)
v=np.concatenate(V); ww=wave.open(R+'voice_raw.wav','wb'); ww.setnchannels(1); ww.setsampwidth(2); ww.setframerate(48000); ww.writeframes(v.tobytes()); ww.close()
subprocess.run(['ffmpeg','-v','error','-y','-i',R+'voice_raw.wav','-af','highpass=f=80,loudnorm=I=-14:TP=-1.5:LRA=11','-ar','48000',D+'assets/voice.wav'],check=True)
# FORMAT FIGÉ (user 15/12) : légère accélération globale x1.08 (voix non déformée : atempo) pour un rythme fluide sans sur-couper
SPEED=1.12
os.replace(D+'assets/facecam.mp4',R+'facecam_1x.mp4'); os.replace(D+'assets/voice.wav',R+'voice_1x.wav')
subprocess.run(['ffmpeg','-v','error','-y','-i',R+'facecam_1x.mp4','-vf',f'setpts=PTS/{SPEED},fps={FPS}','-an','-c:v','libx264','-crf','14','-preset','medium','-pix_fmt','yuv420p','-movflags','+faststart',D+'assets/facecam.mp4'],check=True)
subprocess.run(['ffmpeg','-v','error','-y','-i',R+'voice_1x.wav','-af',f'atempo={SPEED}','-ar','48000',D+'assets/voice.wav'],check=True)
# Intro (petit encadré) : la réf. coureurs montre le buste plus large que le plein cadre -> source détourage = cadrage large HOOKCROP
HOOKCROP='pad=2160:4300:0:0,crop=1978:3516:171:647,scale=1080:1920:flags=lanczos,unsharp=5:5:0.4,fps=30'; HL=[]; acc=0
for s in p:
    if acc>6: break
    f=R+'seg/H_'+s['id']+'.mp4'; HL.append("file '%s'"%f); acc+=s['n']/FPS
    subprocess.run(['ffmpeg','-v','error','-y','-ss',f"{s['src_in']:.5f}",'-i',R+s['src'],'-frames:v',str(s['n']),'-an','-vf',HOOKCROP]+enc+[f],check=True)
open(R+'seg/hlist.txt','w').write('\n'.join(HL))
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',R+'seg/hlist.txt','-vf',f'setpts=PTS/{SPEED},fps={FPS}','-an']+enc+[R+'hook_wide.mp4'],check=True)
print('images',sum(s['n'] for s in p),'=',round(sum(s['n'] for s in p)/FPS,3),'s ; son',round(len(v)/48000,3),'s')
print('ok')
