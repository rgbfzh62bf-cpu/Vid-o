# Coupe tous les blancs restants : silences ≥ 0.12 s (−45 dB : garde les fins de phrase douces, user 15/12 sur voice.wav) réduits à 0.05 s de chaque côté -> nouveau plan.json
import json, subprocess, re, shutil
D='/home/user/Vid-o/avant-apres/'; KEEP=0.05
p=json.load(open(D+'plan.json')); shutil.copy(D+'plan.json',D+'plan_v1.json')
import wave, numpy as np
w=wave.open(D+'raw/a48.wav'); A=np.frombuffer(w.readframes(w.getnframes()),np.int16)
v=np.concatenate([A[int(s['src_in']*48000):int(s['src_out']*48000)] for s in p])
ww=wave.open(D+'raw/plan_voice.wav','wb'); ww.setnchannels(1); ww.setsampwidth(2); ww.setframerate(48000); ww.writeframes(v.tobytes()); ww.close()
o=subprocess.run(['ffmpeg','-v','info','-i',D+'raw/plan_voice.wav','-af','silencedetect=n=-45dB:d=0.12','-f','null','-'],capture_output=True,text=True).stderr
S=[float(x) for x in re.findall(r'silence_start: ([0-9.]+)',o)]; E=[float(x) for x in re.findall(r'silence_end: ([0-9.]+)',o)]
total=p[-1]['end']; cut=[]
KS=0.12  # entre deux phrases : petit blanc ~0.25 s
BND=[x['start'] for i,x in enumerate(p) if i and x['id'].split('_')[0]!=p[i-1]['id'].split('_')[0]]
# À ADAPTER : prises AVANT lesquelles on laisse respirer la fin de phrase (pause plus longue, k en s de chaque côté), ex. après un chiffre clé
HOLD={'entraine':0.2,'shaker':0.2}
HB={x['start']:HOLD[x['id'].split('_')[0]] for x in p if x['id'].split('_')[0] in HOLD}
for s,e in zip(S,E):
    bnd=any(s-0.02<=t0<=e+0.02 for t0 in BND)
    if not bnd and s>=0.01 and e-s<0.6: continue   # FORMAT FIGÉ (user 15/12) : petit blanc DANS une phrase = gardé (l'accélération x1.08 le resserre)
    # long blanc dans une phrase -> ~0.3 s ; entre phrases -> ~0.25 s
    hk=[v for t0,v in HB.items() if s-0.02<=t0<=e+0.02]
    k=(hk[0] if hk else KS) if bnd else 0.15                          # long blanc dans une phrase -> ramené à ~0.3 s
    a=0 if s<0.01 else s+k
    if s<0.01: e=e+KEEP-0.02  # début : on attaque direct sur la voix
    b=total if e>=total-0.01 else e-k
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
MIN=0.2   # pas de micro-plans (flash / souffle) : on retire les segments < 0.2 s
o2=[];T=0
for x in out:
    d=x['src_out']-x['src_in']
    if d<MIN: continue
    x['start']=round(T,3); T+=d; x['end']=round(T,3); o2.append(x)
out=o2
json.dump(out,open(D+'plan.json','w'),indent=1)
print('blancs coupés',len(cut),'plans',len(out),'avant',round(total,2),'après',round(T,2))
