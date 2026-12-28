# Retranscrit chaque plan monté séparément : python3 tools/check_takes.py [fichier]. Repérer tout début de phrase doublé.
import sys,json,subprocess as sp,numpy as np
from concurrent.futures import ProcessPoolExecutor as P
def go(k):
    from faster_whisper import WhisperModel
    m=WhisperModel('medium',device='cpu',compute_type='int8',cpu_threads=2)
    a=np.frombuffer(sp.run(['ffmpeg','-v','error','-i',sys.argv[1],'-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout,np.int16).astype(np.float32)/32768
    pl=json.load(open('plan.json'));o=[]
    for p in pl[k::2]:
        x=np.concatenate([np.zeros(4800,np.float32),a[int(p['start']*16000):int(p['end']*16000)],np.zeros(4800,np.float32)])
        s,_=m.transcribe(x,language='fr',beam_size=5,condition_on_previous_text=False,word_timestamps=True)
        o.append((p['start'],p['id'],p['src_in'],' '.join(f"{w.word.strip()}@{w.start-.3:.2f}" for q in s for w in q.words)))
    return o
if __name__=='__main__':
    with P(2) as e:
        for r in sorted(sum(e.map(go,[0,1]),[])): print(*r)
