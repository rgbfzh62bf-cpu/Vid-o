# Coupe tous les blancs restants : silences ≥ 0.12 s (−35 dB sur voice.wav) réduits à 0.05 s de chaque côté -> nouveau plan.json
import json, subprocess, re, shutil
D='/home/user/Vid-o/proteines/'; KEEP=0.05
p=json.load(open(D+'plan.json')); shutil.copy(D+'plan.json',D+'plan_v1.json')
o=subprocess.run(['ffmpeg','-v','info','-i',D+'assets/voice.wav','-af','silencedetect=n=-35dB:d=0.12','-f','null','-'],capture_output=True,text=True).stderr
S=[float(x) for x in re.findall(r'silence_start: ([0-9.]+)',o)]; E=[float(x) for x in re.findall(r'silence_end: ([0-9.]+)',o)]
total=p[-1]['end']; cut=[]
for s,e in zip(S,E):
    a=0 if s<0.01 else s+KEEP; b=total if e>=total-0.01 else e-KEEP
    if b-a>0.02: cut.append((a,b))
keep=[];t=0
for a,b in cut:
    if a>t: keep.append((t,a))
    t=b
if t<total: keep.append((t,total))
out=[];T=0
for a,b in keep:                      # projeter chaque intervalle gardé sur les segments source
    for s in p:
        x0,x1=max(a,s['start']),min(b,s['end'])
        if x1-x0>0.005:
            si=s['src_in']+(x0-s['start']); so=si+(x1-x0)
            out.append({'id':f"{s['id']}_{len(out)}",'src':s['src'],'src_in':round(si,3),'src_out':round(so,3),'start':round(T,3)}); T+=x1-x0; out[-1]['end']=round(T,3)
json.dump(out,open(D+'plan.json','w'),indent=1)
print('blancs coupés',len(cut),'plans',len(out),'avant',round(total,2),'après',round(T,2))
