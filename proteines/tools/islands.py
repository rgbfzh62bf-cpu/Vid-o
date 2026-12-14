# Rush -> îlots de parole (énergie) -> transcription whisper de chaque îlot -> raw/islands.json
import os as _o; B=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)))+'/'
import json as _j; CFG=_j.load(open(B+'project.json'))
import json, wave, numpy as np, subprocess, os, glob
R=B+'raw/'; D=R+'isl/'; os.makedirs(D,exist_ok=True)
if not os.path.exists(R+'a16.wav'): subprocess.run(['ffmpeg','-v','error','-y','-i',R+CFG['src'],'-vn','-ac','1','-ar','16000',R+'a16.wav'],check=True)
w=wave.open(R+'a16.wav'); a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
hop=160; e=np.sqrt(np.convolve(a**2,np.ones(hop)/hop,'same')[::hop]); db=20*np.log10(e+1e-9); th=np.percentile(db,10)+11
sp=db>=th; n=len(sp); isl=[]; k=0
while k<n:
    if sp[k]:
        m=k
        while m<n and sp[m]: m+=1
        if m-k>=8: isl.append([k/100,m/100])
        k=m
    else: k+=1
M=[isl[0]]
for p in isl[1:]:
    if p[0]-M[-1][1]<0.45: M[-1][1]=p[1]
    else: M.append(p)
out=[]
for i,(s,t) in enumerate(M):
    d=f'{D}{i:03d}/'; os.makedirs(d,exist_ok=True)
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(max(0,s-0.15)),'-to',str(t+0.2),'-i',R+'a16.wav',d+'a.wav'],check=True)
    subprocess.run(['node',B+'../.claude/skills/hyperframes/scripts/plugin-cli.mjs','transcribe','a.wav','--model','small','--language','fr','--json'],cwd=d,capture_output=True)
    p=glob.glob(d+'**/transcript.json',recursive=True)
    txt=''
    if p:
        W=json.load(open(p[0])); W=W if isinstance(W,list) else W['words']; txt=' '.join(x['text'] for x in W)
    out.append({'i':i,'s':round(s,2),'e':round(t,2),'txt':txt}); print(i,round(s,2),round(t,2),txt,flush=True)
json.dump(out,open(R+'islands.json','w'),ensure_ascii=False,indent=1)
