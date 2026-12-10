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
# phases mesurées sur la réf : monte 24.12-24.42, haut jusqu'à 26.88, descend ->27.12, pend, reps : haut 28.3-28.52..28.84, bas 29.02..29.28, haut 29.47..29.78, bas 29.95
t=[T(x) for x in (24.0,24.12,24.42,26.88,27.12,28.3,28.52,28.84,29.02,29.28,29.47,29.78,29.95)]; a0=t[0]; a6=t[-1]
d=[t[i+1]-t[i] for i in range(len(t)-1)]
build(P,L,[('h',0,d[0]),('f',0,TOP,d[1]),('f',TOP,END,d[2]),('r',0,END,d[3]),('h',0,d[4]),('f',0,TOP,d[5]),('h',TOP,d[6]),('r',0,TOP,d[7]),('h',0,d[8]),('f',0,TOP,d[9]),('h',TOP,d[10]),('r',0,TOP,d[11]),('h',0,0.3)],'hf/assets/pull_anim.mp4')
R['pull']=[round(a0,3),round(a6-a0,3)]
# pompes DIAMANT (mains en triangle tout le mouvement) : descend sur « descendez », tient en bas, remonte sur « remontez »
P='vid/push_d_down.mp4'; L=0.83; D=3.95
# réf : haut jusqu'à 38.68, en bas 38.7-41.47, remonte, sort 41.95 ; variante (glisse 42.3) : bascules 42.98 bas, 43.52 haut, 44.02 bas, 44.57 haut, 45.12 bas
t=[T(x) for x in (38.45,38.6,38.78,41.38,41.55,41.95)]; d=[t[i+1]-t[i] for i in range(5)]
build(P,L,[('h',0,d[0]),('f',0,D,d[1]),('h',D,d[2]),('r',0,D,d[3]),('h',0,d[4]+0.3)],'hf/assets/push_anim.mp4')
R['push']=[round(t[0],3),round(t[-1]-t[0],3)]
t=[T(x) for x in (42.0,42.35,42.5,42.88,43.08,43.42,43.62,43.92,44.12,44.47,44.67,45.02,45.22,45.65)]; d=[t[i+1]-t[i] for i in range(len(t)-1)]
build(P,L,[('h',D,d[0]),('r',0,D,d[1]),('h',0,d[2]),('f',0,D,d[3]),('h',D,d[4]),('r',0,D,d[5]),('h',0,d[6]),('f',0,D,d[7]),('h',D,d[8]),('r',0,D,d[9]),('h',0,d[10]),('f',0,D,d[11]),('h',D,d[12]+0.3)],'hf/assets/push_loop.mp4'); R['loop']=[round(t[0],3),round(t[-1]-t[0],3)]
# accroche : traction réelle (dead hang -> menton au-dessus) calée sur la réf (haut 4.87-5.3, bas 5.3-5.53, haut 5.53)
P='vid/dh_pull.mp4'; L=0.95; H,U=0.6,1.6
c0,c1,c2,c3,c4=T(4.47),T(4.86),T(4.9),T(5.26),T(5.3)
build(P,L,[('h',H,c1-c0),('f',H,U,c2-c1),('h',U,c3-c2),('r',H,U,c4-c3),('h',H,1.0)],'hf/assets/hook_pull.mp4')
R['hook']=[round(c0,3),round(c4-c0+1.0,3)]
json.dump(R,open('ana/anim.json','w')); print(R)
