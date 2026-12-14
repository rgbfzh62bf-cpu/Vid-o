# assets/facecam_fast.mp4 -> cutcheck/words.json (mots horodatés du montage accéléré, pour make_captions.py)
import os, subprocess, glob, json
B=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'; D=B+'cutcheck/'; os.makedirs(D,exist_ok=True)
subprocess.run(['ffmpeg','-v','error','-y','-i',B+'assets/facecam_fast.mp4','-vn','-ac','1','-ar','16000',D+'fast.wav'],check=True)
subprocess.run(['node',B+'../.claude/skills/hyperframes/scripts/plugin-cli.mjs','transcribe','fast.wav','--model','small','--language','fr','--json'],cwd=D,capture_output=True)
W=json.load(open(sorted(glob.glob(D+'**/transcript.json',recursive=True),key=os.path.getmtime)[-1])); W=W if isinstance(W,list) else W['words']
json.dump(W,open(D+'words.json','w'),ensure_ascii=False); print(len(W),'mots, fin',W[-1]['end'])
