import sys,os,cv2,numpy as np,torch,json
torch.set_num_threads(2); D=os.path.dirname(os.path.abspath(__file__))
def ler(i):
    for p in (f'{D}/img/{i}.jpg',f'{D}/sr/{i}.png',f'{D}/wit/{i}.png'):
        if os.path.exists(p): return cv2.cvtColor(cv2.imread(p),cv2.COLOR_BGR2RGB)
def depth(L):
    from transformers import AutoModelForDepthEstimation
    m=AutoModelForDepthEstimation.from_pretrained(f'{D}/mod/da').eval()
    for i in L:
        o=f'{D}/depth/{i}.png'
        if os.path.exists(o): continue
        im=ler(i); h,w=im.shape[:2]; s=518/min(h,w); H,W=[max(14,int(round(v*s/14)*14)) for v in(h,w)]
        if max(H,W)>924: f=924/max(H,W); H,W=[int(v*f//14*14) for v in(H,W)]
        x=cv2.resize(im,(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)/255; x=(x-[.485,.456,.406])/[.229,.224,.225]
        with torch.inference_mode(): d=m(torch.tensor(x.transpose(2,0,1)[None],dtype=torch.float32)).predicted_depth[0].numpy()
        a,b=np.percentile(d,[1,99]); d=np.clip((d-a)/(b-a+1e-6),0,1); d=cv2.dilate(d,np.ones((5,5),np.uint8)); cv2.imwrite(o,(d*255).astype(np.uint8)); print('depth',i,flush=True)
def cut(L):
    import onnxruntime as ort
    so=ort.SessionOptions(); so.intra_op_num_threads=2; so.enable_cpu_mem_arena=False; so.enable_mem_pattern=False; s=ort.InferenceSession(f'{D}/mod/u2net_human.onnx',so,providers=['CPUExecutionProvider']); n=s.get_inputs()[0].name
    for i in L:
        o=f'{D}/cut/{i}.png'
        if os.path.exists(o): continue
        im=ler(i); x=(cv2.resize(im,(1024,1024),interpolation=cv2.INTER_AREA).astype(np.float32)/255-.5).transpose(2,0,1)[None]
        y=s.run(None,{n:x})[0].squeeze(); y=(y-y.min())/(y.max()-y.min()); y=np.clip((y-.12)/.76,0,1); cv2.imwrite(o,cv2.resize((y*255).astype(np.uint8),(im.shape[1],im.shape[0]),interpolation=cv2.INTER_CUBIC)); print('cut',i,flush=True)
def sr(L):
    import torch.nn as nn,torch.nn.functional as F
    class RDB(nn.Module):
        def __init__(s):
            super().__init__(); s.conv1=nn.Conv2d(64,32,3,1,1);s.conv2=nn.Conv2d(96,32,3,1,1);s.conv3=nn.Conv2d(128,32,3,1,1);s.conv4=nn.Conv2d(160,32,3,1,1);s.conv5=nn.Conv2d(192,64,3,1,1)
        def forward(s,x):
            l=lambda v:F.leaky_relu(v,.2); a=l(s.conv1(x));b=l(s.conv2(torch.cat((x,a),1)));c=l(s.conv3(torch.cat((x,a,b),1)));d=l(s.conv4(torch.cat((x,a,b,c),1))); return s.conv5(torch.cat((x,a,b,c,d),1))*.2+x
    class RR(nn.Module):
        def __init__(s): super().__init__(); s.rdb1=RDB();s.rdb2=RDB();s.rdb3=RDB()
        def forward(s,x): return s.rdb3(s.rdb2(s.rdb1(x)))*.2+x
    class Net(nn.Module):
        def __init__(s):
            super().__init__(); s.conv_first=nn.Conv2d(3,64,3,1,1); s.body=nn.Sequential(*[RR() for _ in range(23)]); s.conv_body=nn.Conv2d(64,64,3,1,1); s.conv_up1=nn.Conv2d(64,64,3,1,1);s.conv_up2=nn.Conv2d(64,64,3,1,1);s.conv_hr=nn.Conv2d(64,64,3,1,1);s.conv_last=nn.Conv2d(64,3,3,1,1)
        def forward(s,x):
            l=lambda v:F.leaky_relu(v,.2); f=s.conv_first(x); f=f+s.conv_body(s.body(f)); f=l(s.conv_up1(F.interpolate(f,scale_factor=2))); f=l(s.conv_up2(F.interpolate(f,scale_factor=2))); return s.conv_last(l(s.conv_hr(f)))
    sd=torch.load(f'{D}/mod/esr.pth',weights_only=True); sd=sd.get('params_ema',sd.get('params',sd)); m=Net(); m.load_state_dict(sd); m.eval()
    for i in L:
        if os.path.exists(f'{D}/sr/{i}.png'): continue
        im=ler(i); x=torch.tensor(im.transpose(2,0,1)[None]/255.,dtype=torch.float32)
        with torch.inference_mode(): y=m(x)[0].clamp(0,1).numpy().transpose(1,2,0)
        b=cv2.resize(im,(y.shape[1],y.shape[0]),interpolation=cv2.INTER_CUBIC)/255.; y=.8*y+.2*b; cv2.imwrite(f'{D}/sr/{i}.png',cv2.cvtColor((y*255).astype(np.uint8),cv2.COLOR_RGB2BGR)); print('sr',i,flush=True)
{'depth':depth,'cut':cut,'sr':sr}[sys.argv[1]](sys.argv[2:])
