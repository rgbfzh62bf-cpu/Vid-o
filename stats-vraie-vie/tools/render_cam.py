# plan.json [[bloc,in,out],...] -> assets/facecam.mp4 (1080x1920 30fps) + assets/inset.mp4 (face cam incrustée accroche, bloc 0)
import json,subprocess,os
B='/home/user/Vid-o/stats-vraie-vie/'; S=B+'work/seg/'; os.makedirs(S,exist_ok=True); os.makedirs(B+'assets',exist_ok=True)
SRC=B+'raw/IMG_1698.MOV'
MAIN="crop=1596:2838:327:815"      # visage échelle réf, yeux ~39 %
ZOOM="crop=992:1764:540:892"     # punch-in « abonne-toi surtout »
P=json.load(open(B+'plan.json')); L=[]
def seg(i,a,b,crop,w,h,o):
    n=round((b-a)*30); d=n/30
    subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{a:.3f}','-t',f'{d:.3f}','-i',SRC,'-filter_complex',
      f"[0:v]{crop},scale={w}:{h}:flags=lanczos,unsharp=5:5:0.4:5:5:0,fps=30,format=yuv420p[v];[0:a]aresample=48000,apad,atrim=0:{d:.3f},afade=t=in:d=0.008,afade=t=out:st={d-0.012:.3f}:d=0.012[au]",
      '-map','[v]','-map','[au]','-frames:v',str(n),'-c:v','libx264','-crf','12','-preset','medium','-c:a','pcm_s16le',o],check=True)
for i,(blk,a,b) in enumerate(P):
    o=S+f'{i:02d}.mov'; seg(i,a,b,ZOOM if blk==11 else MAIN,1080,1920,o); L.append(f"file '{o}'")
open(S+'list.txt','w').write('\n'.join(L))
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',S+'list.txt','-vf','tpad=stop_mode=clone:stop_duration=0.3',
  '-af','apad=pad_dur=0.3,loudnorm=I=-14:TP=-1.5:LRA=11','-ar','48000','-c:v','libx264','-crf','14','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','256k',B+'assets/facecam.mp4'],check=True)
b0=[p for p in P if p[0]==0][0]
seg(0,b0[1],b0[2],"crop=1330:1950:319:1221",682,1000,S+'inset.mov')
subprocess.run(['ffmpeg','-v','error','-y','-i',S+'inset.mov','-an','-c:v','libx264','-crf','14','-pix_fmt','yuv420p',B+'assets/inset.mp4'],check=True)
print('ok')
