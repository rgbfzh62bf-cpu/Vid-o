# chaque phrase montée (plans concaténés depuis le rush, avant vitesse) transcrite seule (0,5 s de silence autour) vs texte dit
import json,re,wave,numpy as np,unicodedata,difflib
from faster_whisper import WhisperModel
B='/home/user/Vid-o/top10-gras/'
P=json.load(open(B+'plan.json')); S=json.load(open(B+'raw/said.json'))
w=wave.open(B+'raw/a.wav'); A=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
m=WhisperModel('medium',device='cpu',compute_type='int8',cpu_threads=3)
nz=lambda t:''.join(c for c in unicodedata.normalize('NFD',t.lower()) if c.isalnum())
G={}
for p in P: G.setdefault(re.match(r'p\d+[a-z]?',p['id']).group(0),[]).append(p)
z=np.zeros(8000,np.float32)
for g,ps in G.items():
    x=np.concatenate([z]+[A[int(p['src_in']*16000):int(p['src_out']*16000)] for p in ps]+[z])
    seg,_=m.transcribe(x,language='fr',beam_size=5,condition_on_previous_text=False)
    t=' '.join(s.text.strip() for s in seg)
    r=difflib.SequenceMatcher(None,[nz(u) for u in t.split()],[nz(u) for u in S[g].split()]).ratio()
    print(g,round(r,2),'|',t,'|',S[g] if r<0.97 else '',flush=True)
