# usage: tighten.py in.wav out.wav "cut_s:cut_e,..." [tempo]
# retire les reprises, resserre les silences (>0.25s) à ~0.16s, recolle avec fondus courts.
import sys,os,subprocess,re,numpy as np
inp,out=sys.argv[1],sys.argv[2]
cuts=[tuple(map(float,c.split(':'))) for c in sys.argv[3].split(',') if c]
tempo=float(sys.argv[4]) if len(sys.argv)>4 else 1.0
SR=48000
a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',inp,'-f','s16le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout,np.int16).astype(np.float32)/32768
log=subprocess.run(['ffmpeg','-i',inp,'-af','silencedetect=n=-38dB:d='+os.environ.get('SIL','0.25')+'','-f','null','-'],capture_output=True,text=True).stderr
st=[float(x) for x in re.findall(r'silence_start: ([\d.]+)',log)]; en=[float(x) for x in re.findall(r'silence_end: ([\d.]+)',log)]
sil=list(zip(st,en))+[(c0,c1) for c0,c1 in cuts]
sil.sort()
# speech = complement
dur=len(a)/SR; sp=[];t=0
for s,e in sil:
    if s>t: sp.append((t,s))
    t=max(t,e)
if t<dur: sp.append((t,dur))
PRE,POST,XF=float(os.environ.get('PRE','0.07')),float(os.environ.get('POST','0.09')),int(0.012*SR)
parts=[]
for s,e in sp:
    if e-s<0.05: continue
    seg=a[int(max(0,s-PRE)*SR):int(min(dur,e+POST)*SR)].copy()
    f=np.linspace(0,1,XF); seg[:XF]*=f; seg[-XF:]*=f[::-1]
    parts.append(seg)
y=np.concatenate(parts)
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',
  f'atempo={tempo},highpass=f=70,acompressor=threshold=-20dB:ratio=3:attack=5:release=80,loudnorm=I=-16:TP=-1.5:LRA=9','-ar','48000',out],input=y.tobytes(),check=True)
print('segments',len(parts),'durée',round(len(y)/SR/tempo,2))
