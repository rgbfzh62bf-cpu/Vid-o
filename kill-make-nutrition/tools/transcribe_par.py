# Transcription rush en 2 moitiés parallèles (coupure au milieu du plus long silence central) -> words_full.json
import json,sys,wave,numpy as np
from concurrent.futures import ProcessPoolExecutor as P
def go(a):
    x,off=a
    from faster_whisper import WhisperModel
    m=WhisperModel('medium',device='cpu',compute_type='int8',cpu_threads=2)
    seg,_=m.transcribe(x,language='fr',word_timestamps=True,condition_on_previous_text=False,beam_size=5)
    return [(s.start+off,s.end+off,s.text.strip(),[{'w':w.word.strip(),'s':round(w.start+off,3),'e':round(w.end+off,3)} for w in s.words]) for s in seg]
if __name__=='__main__':
    w=wave.open(sys.argv[1]);A=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
    n=len(A);h=1600;e=np.array([np.abs(A[i:i+h]).mean() for i in range(0,n-h,h)])
    k=8;s=np.convolve(e,np.ones(k),'same');l,r=int(len(e)*.42),int(len(e)*.58);c=(l+int(s[l:r].argmin()))*h
    print('coupe',c/16000)
    with P(2) as ex: R=sum(ex.map(go,[(A[:c],0),(A[c:],c/16000)]),[])
    for a,b,t,_ in R: print(f'{a:7.2f}-{b:7.2f} {t}')
    json.dump([w for r in R for w in r[3]],open(sys.argv[2],'w'),ensure_ascii=False)
