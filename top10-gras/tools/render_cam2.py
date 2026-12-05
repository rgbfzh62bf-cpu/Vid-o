# plan.json (son) + vplan.json (image sans regard ailleurs) -> assets/facecam.mp4 ; x1.15 ; -14 LUFS
import json, subprocess, os, re
B='/home/user/Vid-o/top10-gras/'; R=B+'raw/'; os.makedirs(R+'vseg',exist_ok=True)
P=json.load(open(B+'plan.json')); V=json.load(open(B+'vplan.json'))
FX,FY=1040,1420
def geo(z):
    W=int(1500/z)//2*2; H=int(W*16/9)//2*2; x=int(FX-0.64*W); y=int(FY-0.37*H)
    return f"crop={W}:{H}:{x}:{y},scale=1080:1920:flags=lanczos,unsharp=5:5:0.5:5:5:0,fps=30,format=yuv420p"
sent=[];VL=[];AL=[]
for p,v in zip(P,V):
    k=re.match(r'p\d+',p['id']).group(0)
    if k not in sent: sent.append(k)
    z=1.15 if sent.index(k)%2 else 1.0
    for a,b in [(v['vin'],v['vout'])]+([tuple(v['extra'])] if 'extra' in v else []):
        o=R+f"vseg/{a:.3f}_{b:.3f}_{z}.mp4"
        if not os.path.exists(o):
            subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{a:.3f}','-t',f'{b-a:.3f}','-i',R+'rush.MOV','-an','-vf',geo(z),'-c:v','libx264','-crf','14','-preset','fast',o],check=True)
        VL.append(f"file '{o}'")
    AL.append(f"[0:a:0]atrim={p['src_in']}:{p['src_out']},asetpts=PTS-STARTPTS[a{len(AL)}]")
open(R+'vseg/list.txt','w').write('\n'.join(VL))
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',R+'vseg/list.txt','-c','copy',R+'v_all.mp4'],check=True)
fc=';'.join(AL)+';'+''.join(f'[a{i}]' for i in range(len(AL)))+f'concat=n={len(AL)}:v=0:a=1[a]'
open(R+'afc.txt','w').write(fc)
subprocess.run(['ffmpeg','-v','error','-y','-i',R+'rush.MOV','-filter_complex_script',R+'afc.txt','-map','[a]','-ar','48000','-c:a','pcm_s16le',R+'a_all.wav'],check=True)
subprocess.run(['ffmpeg','-v','error','-y','-i',R+'v_all.mp4','-i',R+'a_all.wav','-filter_complex','[0:v]setpts=PTS/1.15,fps=30[v];[1:a]atempo=1.15,loudnorm=I=-14:TP=-1.5:LRA=11[a]',
  '-map','[v]','-map','[a]','-c:v','libx264','-crf','14','-preset','medium','-pix_fmt','yuv420p','-ar','48000','-c:a','aac','-b:a','256k','-shortest',B+'assets/facecam.mp4'],check=True)
print('ok')
