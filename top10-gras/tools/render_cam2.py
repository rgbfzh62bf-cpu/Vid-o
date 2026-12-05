# plan.json (son, vitesse 'sp' par phrase) + vplan.json (image) -> assets/facecam.mp4 ; -14 LUFS
import json, subprocess, os, re
B='/home/user/Vid-o/top10-gras/'; R=B+'raw/'; os.makedirs(R+'vseg',exist_ok=True)
P=json.load(open(B+'plan.json')); V=json.load(open(B+'vplan.json'))
O=91.106667   # début du 2e fichier dans rush.MOV
def geo(z,t):
    FX,FY=(941,1260) if t<O else (1070,1300)   # yeux mesurés par fichier
    W=int(1500/z)//2*2; H=int(W*16/9)//2*2; x=max(0,int(FX-0.62*W)); y=max(0,int(FY-0.39*H))
    return f"crop={W}:{H}:{x}:{y},scale=1080:1920:flags=lanczos,unsharp=5:5:0.5:5:5:0,fps=30,format=yuv420p"
sent=[];VL=[];AL=[];NF=[];SPV=[];cumA=0.0;cumS=0.0
for p,v in zip(P,V):
    k=re.match(r'p\d+',p['id']).group(0)
    if k not in sent: sent.append(k)
    z=1.15 if sent.index(k)%2 else 1.0
    for a,b in ([tuple(v['pre'])] if 'pre' in v else [])+[(v['vin'],v['vout'])]+([tuple(v['extra'])] if 'extra' in v else []):
        f0=round(cumA*30); cumA+=(b-a)/p['sp']; n=round(cumA*30)-f0
        if n<=0: continue
        o=R+f"vseg/{a:.3f}_{b:.3f}_{z}.mp4"
        if not os.path.exists(o):
            subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{a:.3f}','-t',f'{b-a:.3f}','-i',R+'rush.MOV','-an','-vf',geo(z,a),'-c:v','libx264','-crf','14','-preset','fast',o],check=True)
        VL.append(o); NF.append(n); SPV.append(p['sp'])
    cS0=round(cumS*48000); cumS+=(p['src_out']-p['src_in'])/p['sp']; NS=round(cumS*48000)-cS0
    AL.append(f"[0:a:0]atrim={p['src_in']}:{p['src_out']},asetpts=PTS-STARTPTS,afade=t=in:d=0.006,afade=t=out:st={p['src_out']-p['src_in']-0.006:.3f}:d=0.006,atempo={p['sp']},asetpts=PTS-STARTPTS,apad,atrim=end_sample={NS}[a{len(AL)}]")   # durée exacte (atempo dérive)  # micro-fondus : pas de clic aux coupes
vf=''.join(f'[{i}:v]setpts=(PTS-STARTPTS)/{SPV[i]},fps=30,tpad=stop_mode=clone:stop=3,trim=end_frame={n},setpts=PTS-STARTPTS[v{i}];' for i,n in enumerate(NF))+''.join(f'[v{i}]' for i in range(len(NF)))+f'concat=n={len(NF)}:v=1:a=0[v]'
open(R+'vfc.txt','w').write(vf)
args=['ffmpeg','-v','error','-y']
for o in VL: args+=['-i',o]
subprocess.run(args+['-filter_complex_script',R+'vfc.txt','-map','[v]','-c:v','libx264','-crf','14','-preset','fast',R+'v_all.mp4'],check=True)
fc=';'.join(AL)+';'+''.join(f'[a{i}]' for i in range(len(AL)))+f'concat=n={len(AL)}:v=0:a=1[a]'
open(R+'afc.txt','w').write(fc)
subprocess.run(['ffmpeg','-v','error','-y','-i',R+'rush.MOV','-filter_complex_script',R+'afc.txt','-map','[a]','-ar','48000','-c:a','pcm_s16le',R+'a_all.wav'],check=True)
subprocess.run(['ffmpeg','-v','error','-y','-i',R+'v_all.mp4','-i',R+'a_all.wav','-filter_complex','[0:v]fps=30[v];[1:a]loudnorm=I=-14:TP=-1.5:LRA=11[a]',
  '-map','[v]','-map','[a]','-c:v','libx264','-crf','14','-preset','medium','-pix_fmt','yuv420p','-ar','48000','-c:a','aac','-b:a','256k','-shortest',B+'assets/facecam.mp4'],check=True)
print('ok')
