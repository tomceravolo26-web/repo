"""Artes-base no traço HQ do canal: FLUX.2 klein 4B (Apache 2.0), int8, no CPU via OpenVINO. Local e grátis.
Uso: gerar_imagem.py lista.json pasta_saida [pasta_modelo]
lista.json: [{"id","prompt","estilo":"per|obj|fundo|nada","w","h","seed","ref":["id ou arquivo", ...]}]
`ref` = edição a partir de outra imagem: é o que mantém o MESMO rosto em todas as poses. Pula o que já existe.
Carrega um modelo por vez (texto, depois imagem) para caber em 8 GB de RAM."""
import sys,json,os,time,gc,subprocess,hashlib,numpy as np
AQ=os.path.dirname(os.path.abspath(__file__))
def emb(M,T,tmp):
    import openvino as ov
    from tokenizers import Tokenizer
    tk=Tokenizer.from_file(f'{M}/tokenizer/tokenizer.json');c=ov.Core();m=c.read_model(f'{M}/text_encoder/openvino_model.xml')
    o=[m.output(f'hidden_states.{k}') for k in(9,18,27)];m2=ov.Model(o,m.get_parameters(),'te');e=c.compile_model(m2,'CPU',{'INFERENCE_PRECISION_HINT':'bf16'})
    for t in T:
        f=f'{tmp}/{hashlib.md5(t.encode()).hexdigest()}.npy'
        if os.path.exists(f): continue
        s=f'<|im_start|>user\n{t}<|im_end|>\n<|im_start|>assistant\n<think>\n\n</think>\n\n';i=tk.encode(s,add_special_tokens=False).ids[:512];n=len(i)
        r=e({'input_ids':np.array([i+[151643]*(512-n)],np.int64),'attention_mask':np.array([[1]*n+[0]*(512-n)],np.int64)})
        np.save(f,np.concatenate([np.asarray(r[k],np.float32) for k in range(3)],-1))
def grade(t,h,w): return np.stack([np.full(h*w,t),np.repeat(np.arange(h),w),np.tile(np.arange(w),h),np.zeros(h*w)],1).astype(np.float32)
def sig(L,n):
    a1,b1,a2,b2=8.73809524e-05,1.89833333,0.00016927,0.45666666;m2=a2*L+b2
    mu=m2
    if L<=4300: m1=a1*L+b1;a=(m2-m1)/190;mu=a*n+m2-200*a
    s=np.linspace(1,1/n,n);return np.append(np.exp(mu)/(np.exp(mu)+1/s-1),0)
def main():
    L=json.load(open(sys.argv[1]));out=sys.argv[2];M=sys.argv[3] if len(sys.argv)>3 else os.environ.get('KLEIN','/home/claude/modelos/klein');os.makedirs(out,exist_ok=True)
    E=json.load(open(f'{AQ}/estilo.json'));tmp=f'{out}/.emb';os.makedirs(tmp,exist_ok=True)
    so=os.environ.get('SO','').split();L=[j for j in L if not so or j['id'] in so]
    J=[j for j in L if not os.path.exists(f"{out}/{j['id']}.png")]
    if not J: return
    for j in J: j['T']=(j['prompt']+' '+E.get(j.get('estilo','obj'),'')).strip()
    json.dump([M,[j['T'] for j in J],tmp],open(f'{tmp}/fila.json','w'));subprocess.run([sys.executable,__file__,'--emb',f'{tmp}/fila.json'],check=True)
    import openvino as ov
    from PIL import Image
    c=ov.Core();cf=json.load(open(f'{M}/vae_decoder/config.json'));mu=np.array(cf['bn_running_mean_data'],np.float32)[None,:,None,None];sd=np.sqrt(np.array(cf['bn_running_var_data'],np.float32)+cf['batch_norm_eps'])[None,:,None,None]
    tr=c.compile_model(f'{M}/transformer/openvino_model.xml','CPU',{'INFERENCE_PRECISION_HINT':'bf16','NUM_STREAMS':'1'});gc.collect()
    enc=None
    for j in J:
        t0=time.time()
        if os.path.exists(f"{tmp}/{j['id']}.lat.npy"): continue
        w,h=j.get('w',832)//16*16,j.get('h',1024)//16*16;H,W=h//16,w//16;n=j.get('passos',4)
        x=np.random.default_rng(j.get('seed',1)).standard_normal((1,H*W,128)).astype(np.float32);ids=grade(0,H,W);R=[]
        rf=j.get('ref') or [];rf=[rf] if isinstance(rf,str) else rf
        for k,r in enumerate(rf):
            enc=enc or c.compile_model(f'{M}/vae_encoder/openvino_model.xml','CPU',{'INFERENCE_PRECISION_HINT':'bf16'})
            im=Image.open(r if os.path.exists(r) else f'{out}/{r}.png').convert('RGB');s=min(1,(j.get('refpx',700000)/(im.width*im.height))**.5);rw,rh=int(im.width*s)//16*16,int(im.height*s)//16*16
            a=np.asarray(im.resize((rw,rh),3),np.float32).transpose(2,0,1)[None]/127.5-1;z=np.asarray(enc(a)[0])[:,:32]
            b,ch,p,q=z.shape;z=z.reshape(b,ch,p//2,2,q//2,2).transpose(0,1,3,5,2,4).reshape(b,128,p//2,q//2);z=(z-mu)/sd
            R.append(z.reshape(1,128,-1).transpose(0,2,1));ids=np.concatenate([ids,grade(10+10*k,p//2,q//2)])
        e=np.load(f"{tmp}/{hashlib.md5(j['T'].encode()).hexdigest()}.npy");ti=np.zeros((1,512,4),np.float32);ti[0,:,3]=np.arange(512);S=sig(H*W,n)
        for a,b in zip(S,S[1:]):
            v=np.asarray(tr({'hidden_states':np.concatenate([x]+R,1).astype(np.float32),'encoder_hidden_states':e,'timestep':np.array([a],np.float32),'img_ids':ids[None],'txt_ids':ti})[0])[:,:H*W]
            x=x+(b-a)*v
        z=x.transpose(0,2,1).reshape(1,128,H,W).astype(np.float32)*sd+mu;z=z.reshape(1,32,2,2,H,W).transpose(0,1,4,2,5,3).reshape(1,32,H*2,W*2)
        np.save(f"{tmp}/{j['id']}.lat.npy",z.astype(np.float32));print(j['id'],f'{w}x{h}',round(time.time()-t0),'s',flush=True)
    del tr,enc;gc.collect();subprocess.run([sys.executable,__file__,'--dec',M,out,tmp]+[j['id'] for j in J],check=True)   # o decodificador roda sozinho: não cabe junto
def decodifica(M,out,tmp,*ids):
    import openvino as ov
    from PIL import Image
    d=ov.Core().compile_model(f'{M}/vae_decoder/openvino_model.xml','CPU',{'INFERENCE_PRECISION_HINT':'bf16'})
    for i in ids:
        im=np.asarray(d(np.load(f'{tmp}/{i}.lat.npy'))[0])[0].transpose(1,2,0);Image.fromarray(((im/2+.5).clip(0,1)*255).round().astype(np.uint8)).save(f'{out}/{i}.png')
if sys.argv[1]=='--emb': emb(*json.load(open(sys.argv[2])))
elif sys.argv[1]=='--dec': decodifica(*sys.argv[2:])
else: main()
