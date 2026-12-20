# Faux départs cachés : îlots de voix (énergie) dans chaque plan sans début de mot whisper dedans -> à couper
import json, wave, numpy as np
from faster_whisper import WhisperModel
B='/home/user/Vid-o/top10-biceps-2/'
w=wave.open(B+'raw/b16.wav'); a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
e=np.sqrt(np.convolve(a**2,np.ones(160)/160,'same')[::160]); db=20*np.log10(e+1e-9); th=np.percentile(db,10)+14
m=WhisperModel('medium',compute_type='int8',cpu_threads=4)
for p in json.load(open(B+'plan.json')):
    s0,s1=p['src_in'],p['src_out']
    r,_=m.transcribe(a[int(s0*16000):int(s1*16000)],language='fr',word_timestamps=True)
    ws=[(s0+x.start,s0+x.end,x.word.strip()) for g in r for x in g.words]
    v=db[int(s0*100):int(s1*100)]>th; isl=[];j=0
    while j<len(v):
        if v[j]:
            k=j
            while k<len(v) and v[k]: k+=1
            isl.append((s0+j/100,s0+k/100)); j=k
        else: j+=1
    # fusion îlots séparés de < 0.1 s
    M=[]
    for x in isl:
        if M and x[0]-M[-1][1]<0.1: M[-1]=(M[-1][0],x[1])
        else: M.append(x)
    for (x,y) in M:
        inside=[w for w in ws if w[0]<y-0.03 and w[1]>x+0.03]
        if not inside and y-x>0.06: print(p['id'],f'{x:.2f}-{y:.2f}','îlot sans mot', '| plan:',' '.join(w[2] for w in ws))
