# Musique de fond (FORMAT stats de la vraie vie, user 16/12) : bed chill très bas sous la voix.
# usage: music.py <track.wav> [out]  -> assets/bgm.wav (durée voix + 0.3 s, -30 LUFS ≈ 16 dB sous la voix, fondus 0.6/1.5 s)
# Morceau plus court que la vidéo : bouclé avec fondu enchaîné 1 s.
import sys, subprocess, wave, json
D='/home/user/Vid-o/cardio/'; v=wave.open(D+'assets/voice.wav'); dur=v.getnframes()/v.getframerate()+0.3
src=sys.argv[1]; out=sys.argv[2] if len(sys.argv)>2 else D+'assets/bgm.wav'
L=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',src],capture_output=True,text=True).stdout)
n=1
while n*L-(n-1)*1.0<dur: n+=1
inp=sum([['-i',src] for _ in range(n)],[]); fc=''; last='[0:a]'
for i in range(1,n): fc+=f'{last}[{i}:a]acrossfade=d=1[x{i}];'; last=f'[x{i}]'
fc+=f'{last}atrim=0:{dur:.2f},loudnorm=I=-30:TP=-9:LRA=7,afade=t=in:d=0.6,afade=t=out:st={dur-1.5:.2f}:d=1.5[o]'
subprocess.run(['ffmpeg','-v','error','-y']+inp+['-filter_complex',fc,'-map','[o]','-ar','48000','-ac','2',out],check=True)
print('ok',round(dur,2),'boucles',n)
