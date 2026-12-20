# Monte l'audio du plan (rapide) et compare sa transcription aux mots attendus (prises, words.json) : mots perdus ?
import json, wave, numpy as np, re, difflib, sys
from faster_whisper import WhisperModel
B='/home/user/Vid-o/top10-triceps/'
P=json.load(open(B+(sys.argv[1] if len(sys.argv)>1 else 'plan.json'))); W=json.load(open(B+'raw/words.json')); TK=json.load(open(B+'takes.json'))
w=wave.open(B+'raw/b16.wav'); a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
m=WhisperModel('medium',compute_type='int8',cpu_threads=4)
n=lambda L:[t for x in L for t in re.sub(r"[^a-zàâçéèêëîïôûùüœ0-9 ]"," ",x.lower().replace("'"," ").replace("-"," ")).split()]
WE={round(s,2):e for s,e,_ in W}; bad=0
for k,ws,we in TK:
    segs=[p for p in P if p['take']==k]
    y=np.concatenate([a[int(p['src_in']*16000):int(p['src_in']*16000)+round(p['frames']/30*16000)] for p in segs])
    r,_=m.transcribe(y,language='fr',initial_prompt="Exercices triceps, haltère, poulie.")
    got=n([x.text for x in r]); exp=n([x for s0,e0,x in W if ws-0.05<=s0<=we+0.01])
    d=[(op,' '.join(exp[a1:a2]),' '.join(got[b1:b2])) for op,a1,a2,b1,b2 in difflib.SequenceMatcher(None,exp,got,autojunk=False).get_opcodes() if op!='equal']
    if d: bad+=1; print(k,len(segs),'plans |',d,'|',' '.join(got))
print('prises avec écarts',bad,'/',len(TK))
