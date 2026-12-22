# Îlots de voix du rush (énergie) + mots whisper dedans
import json,wave,numpy as np
w=wave.open('raw/a16.wav');a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
hop=160;e=np.sqrt(np.convolve(a**2,np.ones(hop)/hop,'same')[::hop]);db=20*np.log10(e+1e-9);th=np.percentile(db,10)+14
W=json.load(open('raw/words_full.json'));v=db>=th;I=[]
for i in np.where(v)[0]:
    if I and i-I[-1][1]<25:I[-1][1]=i
    else:I.append([i,i])
print('seuil',round(float(th),1))
for p,q in I:
    if q-p<8:continue
    s,t=p/100,q/100;print(f"{s:7.2f}-{t:7.2f}",' '.join(x['w'] for x in W if s-.15<=(x['s']+x['e'])/2<=t+.15))
