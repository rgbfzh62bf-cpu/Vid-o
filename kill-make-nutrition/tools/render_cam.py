# plan.json -> assets/facecam.mp4 (1080x1920 30 i/s) : zoom x1.37 + recadrage (rush IMG_1911) = yeux à la même place que la réf, étalonnage anti-magenta, -14 LUFS
import json, subprocess, os
B='/home/user/Vid-o/kill-make-nutrition/'; R=B+'raw/'; os.makedirs(R+'seg',exist_ok=True)
VOIX=R+'dn/out/voix.wav'  # voix nettoyée (tools/denoise.sh), jamais le son brut du rush
P=json.load(open(B+'plan.json'))
geo=("scale=1480:2632:flags=lanczos,crop=1080:1920:56:221,"
     "colorbalance=rs=-0.01:bs=0.02:rm=-0.05:gm=0.01:bm=0.04:rh=-0.02:bh=0.02,"
     "eq=brightness=0.03:contrast=1.05:saturation=0.97:gamma=1.14,unsharp=5:5:0.4:5:5:0,fps=30,format=yuv420p")
def seg(s):
    key=f"{s['id']}_{s['src_in']}_{s['src_out']}_{geo}"; kf=R+f"seg/{s['id']}.key"
    if os.path.exists(kf) and open(kf).read()==key: return  # plan déjà rendu
    open(kf,'w').write('')
    N=round((s['src_out']-s['src_in'])*30); d=N/30; o=R+f"seg/{s['id']}.mp4"
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(s['src_in']),'-t',f'{d+0.3:.3f}','-i',R+s['src'],
      '-filter_complex',f"[0:v]{geo},trim=end_frame={N},setpts=PTS-STARTPTS[v];[0:a:0]aresample=48000,apad,atrim=0:{d:.3f}[au]",'-map','[v]','-map','[au]',
      '-c:v','libx264','-crf','14','-preset','medium','-c:a','pcm_s16le',o],check=True)
    open(kf,'w').write(key)
from concurrent.futures import ThreadPoolExecutor
with ThreadPoolExecutor(4) as x: list(x.map(seg,P))
L=[f"file '{R}seg/{s['id']}.mp4'" for s in P]
open(R+'seg/list.txt','w').write('\n'.join(L))
# piste son : chaque plan, avec J-cut (a_lead) qui raccourcit le son du plan précédent
A=[]
for k,s in enumerate(P):
    N=round((s['src_out']-s['src_in'])*30); d=N/30
    lead=s.get('a_lead',0); nxt=P[k+1].get('a_lead',0) if k+1<len(P) else 0
    a0=s['src_in']-lead; ad=d+lead-nxt; o=R+f"seg/{s['id']}.wav"
    subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{a0:.3f}','-i',VOIX,'-map','0:a:0','-af',f'aresample=48000,apad,atrim=0:{ad:.4f}','-ac','1','-c:a','pcm_s16le',o],check=True)
    A.append(f"file '{o}'")
open(R+'seg/alist.txt','w').write('\n'.join(A))
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',R+'seg/list.txt','-f','concat','-safe','0','-i',R+'seg/alist.txt',
  '-map','0:v','-map','1:a','-c:v','libx264','-crf','14','-preset','medium','-pix_fmt','yuv420p',
  '-af','highpass=f=70,acompressor=threshold=-22dB:ratio=3:attack=6:release=120,volume=17.4dB,alimiter=limit=0.84:level=false:attack=3:release=60','-ar','48000','-c:a','aac','-b:a','256k',B+'assets/facecam.mp4'],check=True)
print('ok')
