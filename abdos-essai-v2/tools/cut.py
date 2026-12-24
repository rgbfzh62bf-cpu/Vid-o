# Remonte la voix du réel d'origine : garde les segments KEEP, recale les mots. usage (dans abdos-essai-v2) : python3 tools/cut.py
import json,wave,subprocess,numpy as np
SRC='../obliques-bonhomme/'; TEMPO=1.05; GAP=0.05
KEEP=[(5.30,9.26),(9.33,15.80),(15.80,19.07),(19.72,21.08),(22.08,24.55),(27.29,27.87),(28.77,34.56),(34.58,37.80),(40.03,41.72),(41.73,44.85),(44.87,52.35),(56.74,62.68),(62.70,64.44),(70.05,70.62),(73.52,76.60)]
w=wave.open(SRC+'hf/assets/voix.wav'); SR=w.getframerate(); a=np.frombuffer(w.readframes(10**9),np.int16).astype(np.float32)/32768
W=json.load(open(SRC+'ana/words.json')); XF=int(.012*SR); out=[];words=[];t=0
for s,e in KEEP:
    g=a[int(s*SR):int(e*SR)].copy(); f=np.linspace(0,1,XF); g[:XF]*=f; g[-XF:]*=f[::-1]
    for x in W:
        m=(x['s']+x['e'])/2
        if s<=m<e: words.append({'line':x['line'],'w':x['w'],'s':round((t+max(x['s'],s)-s)/TEMPO,3),'e':round((t+min(x['e'],e)-s)/TEMPO,3)})
    out.append(g); t+=len(g)/SR
y=np.concatenate(out)
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',f'atempo={TEMPO}','-ar','48000','hf/assets/voix.wav'],input=y.tobytes(),check=True)
json.dump(words,open('ana/words.json','w'),ensure_ascii=False,indent=0); print('durée',round(t/TEMPO,2))
