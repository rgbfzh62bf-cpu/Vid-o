# Musique de fond (FORMAT stats de la vraie vie, user 16/12) : bed chill très bas sous la voix.
# usage: music.py <track.wav> [out]  -> assets/bgm.wav (durée voix + 0.3 s, -30 LUFS ≈ 16 dB sous la voix, fondus 0.6/1.5 s)
# Musique entre PILE sur la coupe intro -> plein cadre (user 16/12) : silence pendant les 4 images, fondu 0.2 s.
# Morceau plus court que la vidéo : bouclé avec fondu enchaîné 1 s.
import sys, subprocess, wave, json
D='/home/user/Vid-o/avant-apres/'; v=wave.open(D+'assets/voice.wav'); dur=v.getnframes()/v.getframerate()+0.3
import re
START=float(re.search(r'id="intro_host"[^>]*data-duration="([0-9.]+)"',open(D+'index.html').read()).group(1))
src=sys.argv[1]; out=sys.argv[2] if len(sys.argv)>2 else D+'assets/bgm.wav'
L=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',src],capture_output=True,text=True).stdout)
n=1
while n*L-(n-1)*1.0<dur-START: n+=1
inp=sum([['-i',src] for _ in range(n)],[]); fc=''; last='[0:a]'
for i in range(1,n): fc+=f'{last}[{i}:a]acrossfade=d=1[x{i}];'; last=f'[x{i}]'
fc+=f'{last}atrim=0:{dur-START:.2f},loudnorm=I=-30:TP=-9:LRA=7,afade=t=in:d=0.2,afade=t=out:st={dur-START-1.5:.2f}:d=1.5[o]'
subprocess.run(['ffmpeg','-v','error','-y']+inp+['-filter_complex',fc,'-map','[o]','-ar','48000','-ac','2',out+'.tmp.wav'],check=True)
subprocess.run(['ffmpeg','-v','error','-y','-i',out+'.tmp.wav','-af',f'adelay={int(START*1000)}:all=1','-ar','48000',out],check=True)   # silence pendant l intro
import os; os.remove(out+'.tmp.wav')
print('ok',round(dur,2),'boucles',n,'début musique',START)
