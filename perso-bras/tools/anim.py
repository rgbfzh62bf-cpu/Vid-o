# clips d'animation (vidéos RunComfy) recalés sur la voix : hf/assets/pull_anim.mp4, hf/assets/push_anim.mp4 + ana/anim.json (débuts/durées)
import json,bisect,subprocess,os
PW=json.load(open('ana/warp.json')); RX=[a for a,b in PW]; MX=[b for a,b in PW]
def T(t):
    i=bisect.bisect_right(RX,t)-1
    if i>=len(RX)-1: return MX[-1]+(t-RX[-1])
    a0,a1,b0,b1=RX[i],RX[i+1],MX[i],MX[i+1]; return b0+(t-a0)*(b1-b0)/max(a1-a0,1e-3)
TMP='/tmp/claude-0/s/602360946911/scratchpad/anim'; os.makedirs(TMP,exist_ok=True)
LUT='clip(if(lt(val,{k}),val,{k}+(val-{k})*{r}/{w}),0,255)'
def seg(src,a,b,dur,rev,lev,out):
    wp=round(255*lev); k=min(204,wp-16); lut=LUT.format(k=k,r=255-k,w=max(1,wp-k))
    f=f"trim={a}:{b},setpts=PTS-STARTPTS"+(",reverse" if rev else "")+f",setpts=PTS*{dur/(b-a):.5f},fps=30,tpad=stop_mode=clone:stop_duration=1,trim=end_frame={round(dur*30)},scale=1080:1920,format=rgb24,lutrgb=r='{lut}':g='{lut}':b='{lut}',format=yuv420p"
    subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-vf',f,'-an','-c:v','libx264','-crf','16','-preset','fast',out],check=True)
def cat(parts,out):
    open(TMP+'/l.txt','w').write(''.join(f"file '{p}'\n" for p in parts))
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',TMP+'/l.txt','-c','copy',out],check=True)
R={}
def hold(src,t,dur,lev,out):
    wp=round(255*lev); k=min(204,wp-16); lut=LUT.format(k=k,r=255-k,w=max(1,wp-k))
    f=f"trim=start={t}:duration=0.05,setpts=PTS-STARTPTS,fps=30,tpad=stop_mode=clone:stop_duration={dur+0.1},trim=end_frame={round(dur*30)},scale=1080:1920,format=rgb24,lutrgb=r='{lut}':g='{lut}':b='{lut}',format=yuv420p"
    subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-vf',f,'-an','-c:v','libx264','-crf','16','-preset','fast',out],check=True)
def dur(f): return round(float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)-1/30,3)
def build(src,lev,plan,out):
    parts=[]; c=0.0; plan=[list(x) for x in plan]
    for st in plan:
        d=st[-1]; n=round((c+d)*30)-round(c*30); c+=d; st[-1]=n/30
    for k,st in enumerate(plan):
        o=f'{TMP}/{os.path.basename(out)}_{k}.mp4'
        if st[0]=='h': hold(src,st[1],st[2],lev,o)
        else: seg(src,st[1],st[2],st[3],st[0]=='r',lev,o)
        parts.append(o)
    cat(parts,out)
# tractions (calé sur la réf) : monte sur « tirez », tient en haut, redescend sur « contrôlez », pend, 2 répétitions sur « si vous le faites correctement »
P='vid/pull_up_white.mp4'; L=0.79; TOP=3.5; END=3.9
a0,a1=T(24.0),T(24.2); a2=a1+0.9; a3=T(26.85); a4=a3+0.9; a5=T(28.5); a6=T(29.8); q=(a6-a5)/4
build(P,L,[('h',0,a1-a0),('f',0,TOP,a2-a1),('f',TOP,END,a3-a2),('r',0,END,a4-a3),('h',0,a5-a4),('f',0,TOP,q),('r',0,TOP,q),('f',0,TOP,q),('r',0,TOP,q),('h',0,0.3)],'hf/assets/pull_anim.mp4')
R['pull']=[round(a0,3),round(a6-a0,3)]
# pompes DIAMANT (mains en triangle tout le mouvement) : descend sur « descendez », tient en bas, remonte sur « remontez »
P='vid/push_d_down.mp4'; L=0.83; D=3.95
b0,b1=T(38.45),T(38.55); b2=b1+0.8; b3=T(41.3); b4=b3+0.6; b5=T(42.0)
build(P,L,[('h',0,b1-b0),('f',0,D,b2-b1),('h',D,b3-b2),('r',0,D,b4-b3),('h',0,b5-b4+0.3)],'hf/assets/push_anim.mp4')
R['push']=[round(b0,3),round(b5-b0,3)]
v0,v1=T(42.0),T(45.65); c=0.85
build(P,L,[('f',0,D,c),('r',0,D,c),('f',0,D,c),('r',0,D,c),('h',0,max(0.1,v1-v0-4*c)+0.3)],'hf/assets/push_loop.mp4'); R['loop']=[round(v0,3),round(v1-v0,3)]
json.dump(R,open('ana/anim.json','w')); print(R)
