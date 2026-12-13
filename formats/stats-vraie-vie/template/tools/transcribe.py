import sys,json,soundfile as sf
from faster_whisper import WhisperModel
m=WhisperModel("medium",compute_type="int8")
a,_=sf.read(sys.argv[1],dtype="float32")
segs,_=m.transcribe(a,language="fr",word_timestamps=True,vad_filter=False,condition_on_previous_text=False)
W=[]
for s in segs:
    print(f"[{s.start:.2f}-{s.end:.2f}] {s.text}",flush=True)
    W+= [dict(w=w.word.strip(),s=round(w.start,2),e=round(w.end,2),p=round(w.probability,2)) for w in s.words]
json.dump(W,open(sys.argv[2],"w"),ensure_ascii=False)
