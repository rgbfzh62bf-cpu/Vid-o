# planche comparatif original | moi, par scène. usage: compare.py mine.mp4 out.jpg
import json,subprocess,sys,os
mine,out=sys.argv[1],sys.argv[2]
REF={'l1':2.0,'vs':1.4,'abs':2.6,'zoom':3.7,'trash':5.2,'potato':9.2,'front':11.6,'side':15.6,'zones':18.6,'hand':21.2,'t1':23.9,'plank':25.6,'regret':36.0,'t2':39.6,'scap':41.2,'push':45.6,'disco':53.0,'t3':56.8,'hang':60.5,'best':68.4,'bonus':72.6,'seance':75.2,'yt':77.3,'abo':77.3}
S=json.load(open('ana/scenes.json'))
if 'regret' not in S: S['regret']=[S['plank'][0]+ (S['plank'][1]-S['plank'][0])*0.8]*2
tmp='/tmp/claude-0/s/669917312024/scratchpad/cmp'; os.makedirs(tmp,exist_ok=True); fs=[]
for k,rt in REF.items():
    a,b=S[k]; mt=a+min(0.9,(b-a)*0.7)
    f=f'{tmp}/{k}.jpg'
    subprocess.run(f'ffmpeg -v error -ss {rt} -i raw/ref30.mp4 -ss {mt} -i {mine} -filter_complex "[0:v]crop=444:820:0:50,scale=150:266,setsar=1[a];[1:v]scale=150:266,setsar=1[b];[a][b]hstack,drawtext=text={k}:x=4:y=4:fontsize=14:fontcolor=red" -frames:v 1 -y {f}',shell=True); fs.append(f)
n=len(fs); cols=8
subprocess.run(['ffmpeg','-v','error']+sum([['-i',f] for f in fs],[])+['-filter_complex',f'xstack=inputs={n}:layout='+'|'.join(f'{(i%cols)*300}_{(i//cols)*266}' for i in range(n))+':fill=white','-y',out])
