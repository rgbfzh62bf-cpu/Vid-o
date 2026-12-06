# usage: python3 -I tools/align.py voix.wav ana/script.txt ana/words.json
import sys,json,re,subprocess,unicodedata,difflib,numpy as np
from faster_whisper import WhisperModel
wav,scr,out=sys.argv[1:4]
def norm(w):
    w=unicodedata.normalize('NFD',w.lower()); w=''.join(c for c in w if unicodedata.category(c)!='Mn')
    return re.sub(r'[^a-z0-9%]','',w)
lines=[l.strip() for l in open(scr,encoding='utf8') if l.strip()]
S=[(li,w) for li,l in enumerate(lines) for w in l.split()]
a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',wav,'-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout,np.int16).astype(np.float32)/32768
m=WhisperModel('small',compute_type='int8')
segs,_=m.transcribe(a,language='fr',word_timestamps=True)
W=[(w.word.strip(),w.start,w.end) for s in segs for w in s.words]
# alignement caractère par caractère (robuste aux mots coupés / mal transcrits)
ca,ia=[],[]
for k,(_,w) in enumerate(S):
    for c in norm(w): ca.append(c); ia.append(k)
cb,ib,fb=[],[],[]
for k,(w,_,_) in enumerate(W):
    n=norm(w)
    for j,c in enumerate(n): cb.append(c); ib.append(k); fb.append((j,len(n)))
def tt(bi,end=False):
    k=ib[bi]; j,n=fb[bi]; s,e=W[k][1],W[k][2]
    return s+(e-s)*((j+1 if end else j)/max(n,1))
first={};last={};cnt={}
for blk in difflib.SequenceMatcher(None,''.join(ca),''.join(cb),autojunk=False).get_matching_blocks():
    for q in range(blk.size):
        k=ia[blk.a+q]; first.setdefault(k,tt(blk.b+q)); last[k]=tt(blk.b+q,True); cnt[k]=cnt.get(k,0)+1
t=[None]*len(S)
for k in first:
    if cnt[k]>=max(1,len(norm(S[k][1]))//2): t[k]=(first[k],last[k])
# interpolate gaps
known=[i for i,x in enumerate(t) if x]
for i in range(len(t)):
    if t[i] is None:
        p=max([k for k in known if k<i],default=None); n=min([k for k in known if k>i],default=None)
        ps=t[p][1] if p is not None else 0; ns=t[n][0] if n is not None else ps+0.3
        tot=(n if n is not None else i+1)-(p if p is not None else -1)
        f=(i-(p if p is not None else -1))/tot; s=ps+(ns-ps)*f; t[i]=(s,s+0.2)
res=[{"i":i,"line":li+1,"w":w,"s":round(t[i][0],3),"e":round(t[i][1],3)} for i,(li,w) in enumerate(S)]
json.dump(res,open(out,'w'),ensure_ascii=False,indent=0)
print(len(res),"mots,",len(known),"alignés, fin",res[-1]['e'])
