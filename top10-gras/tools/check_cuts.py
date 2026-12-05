# par groupe : transcription version montée (a_all) vs brute (rush) -> mots abîmés ; mots horodatés précis -> raw/gw.json
import json,re,wave,numpy as np,difflib,unicodedata,sys
from faster_whisper import WhisperModel
B='/home/user/Vid-o/top10-gras/'; R=B+'raw/'
def rd(p):
    w=wave.open(p); sr=w.getframerate(); x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
    if w.getnchannels()>1: x=x.reshape(-1,w.getnchannels()).mean(1)
    return x,sr
A,sa=rd(R+'a_all16.wav'); RU,sr=rd(R+'a.wav')
P=json.load(open(B+'plan.json')); SAID=json.load(open(R+'said.json'))
S={l.split("'")[1]:(float(l.split(',')[1]),float(l.split(',')[2].rstrip(')'))) for l in re.findall(r"\('p\w+',[\d.]+,[\d.]+\)",open(B+'tools/cut.py').read())}
G={}
for p in P:
    g=re.match(r'p\d+[a-z]?',p['id']).group(0); s,e=G.get(g,(1e9,0)); G[g]=(min(s,p['start']),max(e,p['end']))
m=WhisperModel('medium',device='cpu',compute_type='int8',cpu_threads=4)
nz=lambda t:''.join(c for c in unicodedata.normalize('NFD',t.lower()) if c.isalnum())
def tr(x,prompt=None):
    seg,_=m.transcribe(x,language='fr',word_timestamps=True,vad_filter=False,beam_size=5,condition_on_previous_text=False,initial_prompt=prompt)
    return [(w.start,w.end,w.word.strip(),w.probability) for s in seg for w in s.words if w.word.strip()]
out={}
only=sys.argv[1:] 
for g,(gs,ge) in G.items():
    if only and g not in only: continue
    cut=tr(A[int(gs*sa):int(ge*sa)])
    s0,s1=S[g]; raw=tr(RU[int((s0-0.3)*sr):int((s1+0.5)*sr)])
    out[g]={'cut':cut,'raw':raw}
    a=[nz(w[2]) for w in cut]; b=[nz(w[2]) for w in raw]
    flag='' if a==b else '  <<<'
    print(g,'|',' '.join(w[2] for w in cut),'|',' '.join(w[2] for w in raw) if flag else '',flag,flush=True)
json.dump(out,open(R+'gw.json','w'))
