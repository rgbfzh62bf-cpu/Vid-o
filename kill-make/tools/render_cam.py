# plan.json -> assets/facecam.mp4 (1080x1920 30 i/s) : zoom x1.254 + recadrage (rush IMG_1813) = yeux à la même place que la réf, étalonnage anti-magenta, -14 LUFS
import json, subprocess, os
B='/home/user/Vid-o/kill-make/'; R=B+'raw/'; os.makedirs(R+'seg',exist_ok=True)
P=json.load(open(B+'plan.json'))
geo=("scale=1354:2408:flags=lanczos,crop=1080:1920:170:233,"
     "colorbalance=rs=-0.03:gs=0.03:bs=-0.01:rm=-0.07:gm=0.04:bm=-0.04:rh=-0.03:gh=0.02:bh=-0.02,"
     "eq=brightness=0.03:contrast=1.05:saturation=1.0:gamma=1.08,unsharp=5:5:0.4:5:5:0,fps=30,format=yuv420p")
L=[]
for s in P:
    N=round((s['src_out']-s['src_in'])*30); d=N/30; o=R+f"seg/{s['id']}.mp4"
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(s['src_in']),'-t',f'{d+0.3:.3f}','-i',R+s['src'],
      '-filter_complex',f"[0:v]{geo},trim=end_frame={N},setpts=PTS-STARTPTS[v];[0:a:0]aresample=48000,apad,atrim=0:{d:.3f}[au]",'-map','[v]','-map','[au]',
      '-c:v','libx264','-crf','14','-preset','medium','-c:a','pcm_s16le',o],check=True)
    L.append(f"file '{o}'")
open(R+'seg/list.txt','w').write('\n'.join(L))
# piste son : chaque plan, avec J-cut (a_lead) qui raccourcit le son du plan précédent
A=[]
for k,s in enumerate(P):
    N=round((s['src_out']-s['src_in'])*30); d=N/30
    lead=s.get('a_lead',0); nxt=P[k+1].get('a_lead',0) if k+1<len(P) else 0
    a0=s['src_in']-lead; ad=d+lead-nxt; o=R+f"seg/{s['id']}.wav"
    subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{a0:.3f}','-i',R+s['src'],'-map','0:a:0','-af',f'aresample=48000,apad,atrim=0:{ad:.4f}','-ac','1','-c:a','pcm_s16le',o],check=True)
    A.append(f"file '{o}'")
open(R+'seg/alist.txt','w').write('\n'.join(A))
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',R+'seg/list.txt','-f','concat','-safe','0','-i',R+'seg/alist.txt',
  '-map','0:v','-map','1:a','-c:v','libx264','-crf','14','-preset','medium','-pix_fmt','yuv420p',
  '-af','highpass=f=70,loudnorm=I=-14:TP=-1.5:LRA=11','-ar','48000','-c:a','aac','-b:a','256k',B+'assets/facecam.mp4'],check=True)
print('ok')
