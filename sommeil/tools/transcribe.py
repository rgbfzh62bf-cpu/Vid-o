import json,sys
from faster_whisper import WhisperModel
m=WhisperModel('medium',device='cpu',compute_type='int8',cpu_threads=4)
import wave,numpy as np;w=wave.open(sys.argv[1]);A=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
seg,_=m.transcribe(A,language='fr',word_timestamps=True,vad_filter=False,beam_size=5)
W=[];L=[]
for s in seg:
    L.append(f"{s.start:7.2f}-{s.end:7.2f} {s.text.strip()}");print(L[-1],flush=True)
    W+=[{'w':w.word.strip(),'s':round(w.start,3),'e':round(w.end,3)} for w in s.words]
json.dump(W,open(sys.argv[2],'w'),ensure_ascii=False)
