# rush -> raw/words.json [[début, fin, mot], ...] (whisper medium, mots horodatés)
import json, wave, numpy as np
from faster_whisper import WhisperModel
B='/home/user/Vid-o/top10-biceps-2/'
w=wave.open(B+'raw/b16.wav'); a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
m=WhisperModel('medium',compute_type='int8',cpu_threads=4)
r,_=m.transcribe(a,language='fr',word_timestamps=True,vad_filter=True,initial_prompt="Classement exercices biceps : curl inversé, drag curl, spider curl, curl concentration, curl 21, tractions supination, curl marteau, brachial, pupitre.")
out=[[round(x.start,2),round(x.end,2),x.word.strip()] for g in r for x in g.words]
json.dump(out,open(B+'raw/words.json','w'),ensure_ascii=False); print('mots',len(out))
