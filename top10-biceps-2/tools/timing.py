# plan.json + raw/fwords.json (mots horodatés sur facecam) -> E, C, Q, END dans overlay.html ; durée dans index.html
import json, re
B='/home/user/Vid-o/top10-triceps/'
P=json.load(open(B+'plan.json')); FW=json.load(open(B+'raw/fwords.json'))
def take_start(k): return min(p['start'] for p in P if p['take']==k)
def word_at(k,i): return [w for w in FW if w[3]==k][i][0]
NEXT={10:'n9',9:'n8',8:'tr1',7:'n6',6:'cta1',5:'n4',4:'top3',3:'n2',2:'n1a',1:'end1'}
E=[]
for r in range(10,0,-1):
    k=f'n{r}' if r!=1 else 'n1f'
    ws=[w for w in FW if w[3]==k]
    # pop = premier mot du nom de l'exo (après "Numéro X," / "c'est")
    i=next(j for j,w in enumerate(ws) if j>0 and re.sub(r'\W','',w[2].lower()) not in ('numéro','numero','c','est',"'est",'le') and not re.match(r'^\d',w[2]))
    E.append([r,round(ws[i][0]-0.05,2),round(take_start(NEXT[r])-0.35,2)])
FIX={"l'altère,":"l'haltère,","altère,":"haltère,","'altère,":"'haltère,","pris":"prise","serré,":"serrée,","serré.":"serrée.","diamants,":"diamant,","diamants.":"diamant.",
     "bancs,":"banc,","bancs.":"banc.","dépend":"dépanne","dépane":"dépanne","là.":"-la.","développer":"développé","kick":"kickback","back":"","Coach":"coach","dont":"donc","prix":"prise","étirements":"étirement","l'halter.":"l'haltère.","'halter.":"'haltère."}
TE={}
for p in P: TE.setdefault(p['take'],[p['start'],p['end']]); TE[p['take']][1]=p['end']
FW=[w for w in FW if w[0]<TE[w[3]][1]-0.04 and w[1]>TE[w[3]][0]+0.04]  # mots débordant sur la prise voisine
T=[]
for st,en,w,k in FW:
    w=FIX.get(w,w)
    if not w: continue
    if T and w[0] in "'-": T[-1][0]+=w
    else: T.append([w,st,k])
# corrections pour coller exactement à ce qui est dit (vérifié vs transcription complète)
L=lambda i: re.sub(r'\W','',T[i][0].lower()) if 0<=i<len(T) else ''
i=0
while i<len(T):
    if L(i)=='il' and L(i+1)=='y' and L(i+2)=='a': T[i:i+3]=[["y'a"+T[i+2][0][1:],T[i][1],T[i][2]]]
    elif L(i)=='ça' and L(i+1)=='ne' and L(i+2)=='va': T[i+1][0],T[i+2][0]='va','ne'
    elif i>0 and L(i)==L(i-1): del T[i]; continue
    elif L(i)=='ton' and L(i-1)=='seul': T[i-1][0]='seul,'; T[i][0]='donc ton'
    elif L(i)=='quand' and L(i-1)=='seul': T[i-1][0]='seul,'; T[i][0]='donc'
    elif i>0 and T[i-1][0][-1]==',' and T[i][0][:1].isupper() and L(i) not in ('je',): T[i][0]=T[i][0][0].lower()+T[i][0][1:]
    i+=1
C=[];g=[];gs=None
GK=[];GE=[]
for w,t,k in T:
    if g and (len(' '.join(g+[w]))>18 or k!=gk):  # 1 ligne comme la réf : max 18 caractères
        C.append([' '.join(g),gs]); GK.append(gk); GE.append(ge); g=[]
    if not g: gs=round(t-0.03,2); gk=k; ge=t+0.15
    g.append(w)
    if len(g)>=3 or w[-1] in ',.?!:':
        C.append([' '.join(g),gs]); GK.append(gk); GE.append(ge); g=[]
if g: C.append([' '.join(g),gs]); GK.append(gk); GE.append(ge)
# calage fin : début de chaque prise = attaque de la coupe ; autres groupes = attaque après micro-silence la plus proche (-0.25/+0.4 s)
import wave, numpy as np
w=wave.open(B+'raw/fc16.wav'); a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
e=np.sqrt(np.convolve(a**2,np.ones(160)/160,'same')[::160]); db=20*np.log10(e+1e-9); th=np.percentile(db,10)+14
TS=sorted({min(p['start'] for p in P if p['take']==k)+0.04 for k in TE})
for j,c in enumerate(C):
    t=c[1]
    if j==0 or GK[j]!=GK[j-1]:  # premier groupe de la prise
        c[1]=round(min(p['start'] for p in P if p['take']==GK[j])+0.04-0.03,2); continue
    i=int(t*100); on=[k/100 for k in range(i-25,i+40) if db[k]>=th and db[k-1]<th and db[k-8:k].max()<th and k/100<TE[GK[j]][1]-0.1 and k/100<=GE[j] and k/100>C[j-1][1]+0.2]
    if on: c[1]=round(min(on,key=lambda x:abs(x-t))-0.03,2)
j=0
while j<len(C)-1:  # groupe trop court (<0,25 s) -> fusion avec le suivant
    if C[j+1][1]-C[j][1]<0.3 and GK[j]==GK[j+1]: C[j][0]+=' '+C[j+1][0]; del C[j+1],GK[j+1],GE[j+1]
    else: j+=1
last=P[-1]['end']; END=round(last+0.05,2)
Q=[round(take_start('n1a'),2),round(take_start('n1f'),2)]
f=B+'compositions/overlay.html'; s=open(f).read()
s=re.sub(r'var E = \[.*?\];','var E = '+json.dumps(E)+';',s,flags=re.S)
s=re.sub(r'var C = \[.*?\];','var C = '+json.dumps(C,ensure_ascii=False)+';',s,flags=re.S)
s=re.sub(r'var CAP_END = [^,]+, Q = \[[^\]]*\], END = [^;]+;',f'var CAP_END = {END}, Q = {json.dumps(Q)}, END = {END};',s)
open(f,'w').write(s)
D=round(last+1.5,2); i=open(B+'index.html').read(); i=re.sub(r'data-duration="[\d.]+"',f'data-duration="{D}"',i); open(B+'index.html','w').write(i)
print('E',E); print('groupes',len(C),'END',END,'durée',D)
print(' | '.join(c[0] for c in C))
