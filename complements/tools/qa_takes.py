import json,wave,sys,numpy as np
from concurrent.futures import ProcessPoolExecutor as X
R='/home/user/Vid-o/complements/'
def go(ks):
    from faster_whisper import WhisperModel
    m=WhisperModel('medium',device='cpu',compute_type='int8',cpu_threads=2)
    w=wave.open(R+'raw/rush16.wav');a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
    P=json.load(open(R+'plan.json'));O=[]
    for k in ks:
        x=np.concatenate([a[int(p['src_in']*16000):int(p['src_out']*16000)] for p in P if p['base']==k])
        S,_=m.transcribe(x,language='fr',beam_size=5,condition_on_previous_text=False);O.append((k,round(len(x)/16000,2),' '.join(s.text.strip() for s in S)))
    return O
if __name__=='__main__':
    K=list(dict.fromkeys(p['base'] for p in json.load(open(R+'plan.json'))))
    if len(sys.argv)>1:K=sys.argv[1:]
    with X(2) as e: r={o[0]:o for L in e.map(go,[K[::2],K[1::2]]) for o in L}
    for k in K:print(*r[k])
