# Transcrit des zones élargies du rush + niveau par 0,1 s
import wave,sys,numpy as np
from faster_whisper import WhisperModel
w=wave.open('raw/a16.wav');a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
m=WhisperModel('medium',device='cpu',compute_type='int8',cpu_threads=4)
for z in sys.argv[1:]:
    s,t=map(float,z.split('-')); x=a[int(s*16000):int(t*16000)]
    g,_=m.transcribe(np.concatenate([np.zeros(4800,np.float32),x/max(abs(x).max(),1e-6)*.8,np.zeros(4800,np.float32)]),language='fr',beam_size=5,word_timestamps=True)
    print(z,[(q.word,round(q.start+s-.3,2),round(q.end+s-.3,2),round(q.probability,2)) for r in g for q in r.words])
    print('  dB',[round(20*np.log10(np.sqrt((x[i:i+1600]**2).mean())+1e-9)) for i in range(0,len(x)-1600,1600)])
