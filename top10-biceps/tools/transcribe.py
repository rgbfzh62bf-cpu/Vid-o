import sys,json
from faster_whisper import WhisperModel
m=WhisperModel("medium",compute_type="int8")
import numpy as np,subprocess; a=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",sys.argv[1],"-f","f32le","-ac","1","-ar","16000","-"],capture_output=True).stdout,np.float32); segs,_=m.transcribe(a,word_timestamps=True,language="fr")
out=[]
for s in segs:
    print(f"{s.start:6.2f}-{s.end:6.2f} {s.text}")
    out+= [dict(w=w.word,s=w.start,e=w.end) for w in s.words]
json.dump(out,open(sys.argv[2],"w"))
