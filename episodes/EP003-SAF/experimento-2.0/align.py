import json,re,sys,unicodedata,numpy as np,soundfile as sf,librosa,torch
from transformers import Wav2Vec2ForCTC,Wav2Vec2Processor
wav=sys.argv[1];txt=open('roteiro.txt').read().strip()
m='w2v';proc=Wav2Vec2Processor.from_pretrained(m) if False else None
from transformers import Wav2Vec2CTCTokenizer,Wav2Vec2FeatureExtractor
tok=Wav2Vec2CTCTokenizer.from_pretrained(m);fe=Wav2Vec2FeatureExtractor.from_pretrained(m);mod=Wav2Vec2ForCTC.from_pretrained(m).eval()
a,sr=librosa.load(wav,sr=16000);
with torch.no_grad(): lp=torch.log_softmax(mod(fe(a,sampling_rate=16000,return_tensors='pt').input_values).logits[0],-1).numpy()
vocab=tok.get_vocab();blank=tok.pad_token_id;sep=vocab.get('|')
paras=[p.split() for p in txt.split('\n\n')];words=[w for p in paras for w in p]
seq=[];own=[]
for i,w in enumerate(words):
    if i: seq.append(sep);own.append(-1)
    for c in re.sub(r'[^\w-]','',w.lower()):
        if c in vocab: seq.append(vocab[c]);own.append(i)
ext=[blank]
for s in seq: ext+= [s,blank]
T,N=lp.shape[0],len(ext);D=np.full(N,-1e9);D[0]=lp[0,blank];D[1]=lp[0,ext[1]];B=np.zeros((T,N),np.int8);ea=np.array(ext)
for t in range(1,T):
    c0=D;c1=np.r_[-1e9,D[:-1]];c2=np.r_[-1e9,-1e9,D[:-2]].copy()
    ok=(ea!=blank)&(np.r_[-1,-1,ea[:-2]]!=ea);c2[~ok]=-1e9
    st=np.stack([c0,c1,c2]);k=st.argmax(0);D=st.max(0)+lp[t,ea];B[t]=k
j=N-1 if D[N-1]>D[N-2] else N-2;path=[0]*T
for t in range(T-1,-1,-1): path[t]=j;j-=int(B[t,j])
f=len(a)/16000/T;S={};En={}
for t,j in enumerate(path):
    if j%2==1:
        i=own[(j-1)//2]
        if i>=0: S.setdefault(i,t*f);En[i]=(t+1)*f
W=[{'w':w,'s':round(S[i],3),'e':round(En[i],3)} for i,w in enumerate(words)]
conf=float(np.mean([lp[t,ea[j]] for t,j in enumerate(path)]))
off=0;P=[]
for p in paras: P.append(W[off]['s']);off+=len(p)
# legendas: blocos curtos, algarismos
G=[(['dois','mil','e','doze.'],'2012.'),(['noventa','por','cento.'],'90%.'),(['dois','anos','e','meio,'],'2 anos e meio,')]
disp=[];i=0
while i<len(W):
    for k,v in G:
        if [x['w'] for x in W[i:i+len(k)]]==k: disp.append({'w':v,'s':W[i]['s'],'e':W[i+len(k)-1]['e']});i+=len(k);break
    else: disp.append(dict(W[i]));i+=1
starts={round(p,3) for p in P};caps=[];cur=[]
def flush():
    global cur
    if cur: caps.append(cur);cur=[]
for q,d in enumerate(disp):
    L=sum(len(x['w'])+1 for x in cur)
    if cur and (round(d['s'],3) in starts or L+len(d['w'])>22 or d['s']-cur[-1]['e']>.3): flush()
    cur.append(d)
    if re.search(r'[.,?:!]$',d['w']) and len(cur)>1: flush()
flush()
# funde blocos de 1 palavra curta com o vizinho
dur=len(a)/16000
C=[{'s':c[0]['s'],'e':c[-1]['e'],'w':c} for c in caps]
for i,c in enumerate(C): c['e']=round(min(C[i+1]['s']-.04 if i+1<len(C) else dur,c['e']+.45),3)
json.dump({'words':W,'paras':P,'caps':C,'dur':round(dur+.55,2)},open('../web/words.json','w'),ensure_ascii=False)
print('dur',dur,'conf',conf);print(' | '.join(f"{w['w']} {w['s']:.2f}" for w in W));print('\n'.join(f"{c['s']:.2f}-{c['e']:.2f} "+' '.join(x['w'] for x in c['w']) for c in C))
