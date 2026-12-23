# python sam.py modele debut fin sortie threads : suivi SAM2 sur les images de sortie, invite = masque de la 1re
import sys,cv2,numpy as np,torch,time
from transformers import Sam2VideoModel,Sam2VideoProcessor
D='/tmp/claude-0/s/299421924040/scratchpad/rush/'
size,a,b,out,th=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4],int(sys.argv[5]);torch.set_num_threads(th);cv2.setNumThreads(1)
n='facebook/sam2.1-hiera-'+size
M=Sam2VideoModel.from_pretrained(n,dtype=torch.float32,local_files_only=True).eval();P=Sam2VideoProcessor.from_pretrained(n,local_files_only=True)
st=1 if b>=a else -1;ids=list(range(a,b,st))
V=[(255*(cv2.imread(D+f'mt/f{k:03d}.png')/255.)**.5).astype(np.uint8)[...,::-1] for k in ids]
s=P.init_video_session(video=[v.copy() for v in V],inference_device='cpu',dtype=torch.float32)
P.add_inputs_to_inference_session(s,frame_idx=0,obj_ids=1,input_masks=np.load(D+'pre.npz')['c'][a]>127)
R=[];t=time.time()
with torch.inference_mode():
    for o in M.propagate_in_video_iterator(s,start_frame_idx=0):
        l=torch.nn.functional.interpolate(o.pred_masks.float(),size=V[0].shape[:2],mode='bicubic',align_corners=False)[0,0].numpy();R.append(l.clip(-16,16).astype(np.float16));np.save(D+out,np.array(R))
        print(len(R),round((time.time()-t)/len(R),2),flush=True)
