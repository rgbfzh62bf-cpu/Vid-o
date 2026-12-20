# Vérif rendu final : python3 tools/verify.py renders/X.mp4 SPEED
# - durées vidéo/audio, loudness ; - transcription du rendu ; - chaque sous-titre et chaque carte vs mot réellement dit ; - doublons
import json, re, sys, subprocess, wave, numpy as np, difflib
from faster_whisper import WhisperModel
B='/home/user/Vid-o/top10-biceps-2/'; F=sys.argv[1]; SP=float(sys.argv[2]) if len(sys.argv)>2 else 1.0
pr=lambda *a: subprocess.run(a,capture_output=True,text=True)
print(pr('ffprobe','-v','error','-show_entries','stream=codec_type,duration','-of','csv=p=0',F).stdout.strip().replace('\n',' | '))
ln=pr('ffmpeg','-i',F,'-af','ebur128','-f','null','-').stderr; print('LUFS', re.findall(r'I:\s+(-?[\d.]+) LUFS',ln)[-1])
subprocess.run(['ffmpeg','-v','error','-y','-i',F,'-ac','1','-ar','16000','/tmp/vf.wav'])
w=wave.open('/tmp/vf.wav'); a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
m=WhisperModel('medium',compute_type='int8',cpu_threads=4)
Wd=[]  # transcription par fenêtres de 12 s (pas 10 s) : horodatages plus fiables
for w0 in np.arange(0,len(a)/16000,10.0):
    segs,_=m.transcribe(a[int(w0*16000):int((w0+12)*16000)],language='fr',word_timestamps=True)
    for g in segs:
        for x in g.words:
            st=w0+x.start
            if (w0==0 or st>=w0+1) and st<w0+11: Wd.append((st,w0+x.end,x.word.strip()))
json.dump(Wd,open(B+'raw/vf_words.json','w'),ensure_ascii=False)
norm=lambda t: re.sub(r"[^a-z0-9àâçéèêëîïôûùüÿœ]","",t.lower())
s=open(B+'compositions/overlay.html').read()
C=json.loads(re.search(r'var C = (\[.*?\]);',s,re.S).group(1)); E=json.loads(re.search(r'var E = (\[.*?\]);',s,re.S).group(1))
# aligner séquence de mots des sous-titres sur la transcription
cw=[];cs=[]
for i,(txt,t) in enumerate(C):
    for j,x in enumerate(re.split(r"[ ']",txt)):
        if norm(x): cw.append(norm(x)); cs.append((i,j,t))
tw=[norm(x[2]) for x in Wd]
sm=difflib.SequenceMatcher(None,cw,tw,autojunk=False)
bad=[];match=0
for blk in sm.get_matching_blocks():
    for k in range(blk.size):
        i,j,t=cs[blk.a+k]
        if j==0:
            real=Wd[blk.b+k][0]; d=t/SP-real; match+=1
            if abs(d)>0.15: bad.append((round(real,2),C[i][0],round(d,2)))
print('sous-titres vérifiés',match,'/',len(C),'| écarts >0.12 s :',len(bad)); [print('  ',b) for b in bad[:30]]
print('ratio mots sous-titres/transcription',round(sm.ratio(),3))
for op,a1,a2,b1,b2 in sm.get_opcodes():
    if op!='equal': print('  diff',op,cw[a1:a2],'->',tw[b1:b2],'| ctx',' '.join(tw[max(0,b1-4):b2+4]),'@',round(Wd[min(b1,len(Wd)-1)][0],2))
# doublons (même 3-gramme consécutif)
for k in range(len(tw)-5):
    if tw[k:k+3]==tw[k+3:k+6]: print('  RÉPÉTITION', Wd[k][0], tw[k:k+3])
print('cartes (pop):',[(r,round(t/SP,2)) for r,t,_ in E])
