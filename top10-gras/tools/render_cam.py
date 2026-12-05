# plan.json -> assets/facecam.mp4 1080x1920 30fps ; visage décalé à droite (x~64%) ; punch-in 110% une phrase sur deux ; -14 LUFS
import json, subprocess, os, re
B='/home/user/Vid-o/top10-gras/'; R=B+'raw/'; os.makedirs(B+'assets',exist_ok=True); os.makedirs(R+'seg',exist_ok=True)
P=json.load(open(B+'plan.json'))
FX,FY=1040,1420
def geo(z):
    W=int(1500/z)//2*2; H=int(W*16/9)//2*2; x=int(FX-0.64*W); y=int(FY-0.37*H)
    return f"crop={W}:{H}:{x}:{y},scale=1080:1920:flags=lanczos,unsharp=5:5:0.5:5:5:0,fps=30,format=yuv420p"
sent=[];L=[]
for s in P:
    k=re.match(r'p\d+',s['id']).group(0)
    if k not in sent: sent.append(k)
    z=1.15 if sent.index(k)%2 else 1.0
    d=s['src_out']-s['src_in']; o=R+f"seg/{s['id']}_{s['src_in']}_{s['src_out']}_{z}.mp4"
    if not os.path.exists(o): subprocess.run(['ffmpeg','-v','error','-y','-ss',str(s['src_in']),'-t',f'{d:.3f}','-i',R+'rush.MOV',
      '-filter_complex',f"[0:v]{geo(z)}[v];[0:a:0]aresample=48000,apad,atrim=0:{d:.3f}[au]",'-map','[v]','-map','[au]',
      '-c:v','libx264','-crf','14','-preset','fast','-c:a','pcm_s16le',o],check=True)
    L.append(f"file '{o}'")
open(R+'seg/list.txt','w').write('\n'.join(L))
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',R+'seg/list.txt','-vf','setpts=PTS/1.15,fps=30','-c:v','libx264','-crf','14','-preset','medium','-pix_fmt','yuv420p',
  '-af','atempo=1.15,loudnorm=I=-14:TP=-1.5:LRA=11','-ar','48000','-c:a','aac','-b:a','256k',B+'assets/facecam.mp4'],check=True)
print('ok')
