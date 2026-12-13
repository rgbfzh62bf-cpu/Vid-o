import soundfile as sf,sys
from faster_whisper import WhisperModel
m=WhisperModel("medium",compute_type="int8")
a,sr=sf.read("a.wav",dtype="float32")
for arg in sys.argv[1:]:
    x,y=map(float,arg.split(":"))
    segs,_=m.transcribe(a[int(x*sr):int(y*sr)],language="fr",word_timestamps=True,vad_filter=False)
    print(arg,' '.join(f"{w.word.strip()}@{x+w.start:.2f}" for s in segs for w in s.words),flush=True)
