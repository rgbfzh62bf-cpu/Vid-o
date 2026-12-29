# Doublons : whisper sur CHAQUE plan isolé (une phrase entière transcrite d'un coup masque les répétitions)
import json,wave,numpy as np
from concurrent.futures import ProcessPoolExecutor as X
R='/home/user/Vid-o/complements/'
def go(I):
    from faster_whisper import WhisperModel
    m=WhisperModel('medium',device='cpu',compute_type='int8',cpu_threads=2)
    w=wave.open(R+'raw/rush16.wav');a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
    P=json.load(open(R+'plan.json'));O=[]
    for i in I:
        p=P[i];z=np.zeros(4800,np.float32);x=np.concatenate([z,a[int(p['src_in']*16000):int(p['src_out']*16000)],z])
        S,_=m.transcribe(x,language='fr',beam_size=5,temperature=0,condition_on_previous_text=False);O.append((i,p['id'],p['src_in'],p['src_out'],' '.join(s.text.strip() for s in S)))
    return O
if __name__=='__main__':
    n=len(json.load(open(R+'plan.json')))
    with X(2) as e:
        for o in sorted(o for L in e.map(go,[range(0,n,2),range(1,n,2)]) for o in L):print(*o[1:])
