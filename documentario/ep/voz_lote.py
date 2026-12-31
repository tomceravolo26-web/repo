import os,sys,time,glob,gc,ctypes,numpy as np,soundfile as sf,torch
D=os.path.dirname(os.path.abspath(__file__)); R=os.path.dirname(os.path.dirname(D))
from qwen_tts import Qwen3TTSModel
torch.set_num_threads(2)
J=[]
for k in sys.argv[3:]:
    os.makedirs(f'{D}/{k}/bruto_blocos',exist_ok=True)
    P=[" ".join(p.split()) for p in open(f'{D}/{k}/voz.txt').read().split("\n\n") if p.strip()]; B=[]
    for p in P:
        if B and len(B[-1])+len(p)<340: B[-1]+=" "+p
        else: B.append(p)
    for i,t in enumerate(B):
        a=f'{D}/{k}/bruto_blocos/{i:02d}'
        if not(os.path.exists(a+'.wav') and os.path.exists(a+'.txt') and open(a+'.txt').read()==t): J.append((len(t),a,t))
J.sort(); print(len(J),'blocos',[j[0] for j in J],flush=True)
BS=int(sys.argv[1]); seed=int(sys.argv[2])
if not J: raise SystemExit
m=Qwen3TTSModel.from_pretrained(R+'/assets/qwen3-tts-1.7b',device_map='cpu',dtype=torch.bfloat16)
pr=m.create_voice_clone_prompt(ref_audio=R+'/assets/voz_tom/referencia_tom.wav',x_vector_only_mode=True)
g=J[-BS:]; torch.manual_seed(seed); t=time.time()
w,sr=m.generate_voice_clone(text=[x[2] for x in g],language=['Portuguese']*len(g),voice_clone_prompt=pr*len(g) if isinstance(pr,list) else pr,max_new_tokens=int(max(x[0] for x in g)*1.1)+30)
for x,a in zip(g,w): sf.write(x[1]+'.wav',np.asarray(a,np.float32),sr); open(x[1]+'.txt','w').write(x[2]); print(x[1][-24:],round(len(a)/sr,1),'s',x[0],flush=True)
print('lote',round(time.time()-t),'s',flush=True)
