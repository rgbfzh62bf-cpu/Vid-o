# Audit montage avant envoi : chaque plan transcrit seul (doublons entre plans voisins) + saut visuel à chaque raccord + plans trop courts
import json, wave, subprocess, numpy as np, re
from faster_whisper import WhisperModel
B='/home/user/Vid-o/top10-biceps-2/'
P=json.load(open(B+'plan.json'))
w=wave.open(B+'raw/b16.wav'); a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
m=WhisperModel('medium',compute_type='int8',cpu_threads=4)
def fr(t):
    r=subprocess.run(['ffmpeg','-v','error','-ss',f'{t:.3f}','-i',B+'raw/IMG_1896.MOV','-frames:v','1','-vf','scale=135:240,format=gray','-f','rawvideo','-'],capture_output=True).stdout
    return np.frombuffer(r,np.uint8).astype(np.float32)
T=[]
for p in P:
    seg=a[int(p['src_in']*16000):int(p['src_out']*16000)]
    r,_=m.transcribe(seg,language='fr',condition_on_previous_text=False,initial_prompt="Exercices biceps.")
    T.append(' '.join(x.text.strip() for x in r))
norm=lambda s: re.sub(r"[^a-zà-ÿ0-9 ]","",s.lower()).split()
for i,p in enumerate(P):
    flag=[]
    if p['frames']<12: flag.append('COURT')
    if i>0:
        x,y=norm(T[i-1]),norm(T[i])
        # doublon : fin du plan précédent == début du plan courant (1-4 mots)
        for k in range(4,0,-1):
            if len(x)>=k and len(y)>=k and x[-k:]==y[:k] and (k>1 or len(x[-1])>3): flag.append('DOUBLON:'+' '.join(y[:k])); break
    import difflib
    for j in range(max(0,i-3),i):  # phrase entière redite (prise ratée gardée) : comparaison aux 3 plans précédents
        x,y=norm(T[j]),norm(T[i])
        if len(x)>=2 and len(y)>=2:
            r=difflib.SequenceMatcher(None,x,y).ratio(); sm=difflib.SequenceMatcher(None,x,y).find_longest_match(0,len(x),0,len(y)).size
            if r>0.5 or sm>=3: flag.append(f'REDIT({P[j]["id"]} {r:.2f})')
    if i>0:
        d=np.abs(fr(P[i-1]['src_out']-1/30)-fr(p['src_in'])).mean()
        if d>9: flag.append(f'SAUT {d:.0f}')
    print(f"{p['id']:9s} {p['frames']:4d} {'/'.join(flag):22s} | {T[i]}")
