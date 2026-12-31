import json,re,sys,numpy as np,librosa,torch,difflib
from transformers import Wav2Vec2ForCTC,Wav2Vec2CTCTokenizer,Wav2Vec2FeatureExtractor
import os; m=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../mod/w2v'); tok=Wav2Vec2CTCTokenizer.from_pretrained(m);fe=Wav2Vec2FeatureExtractor.from_pretrained(m);mod=Wav2Vec2ForCTC.from_pretrained(m).eval(); torch.set_num_threads(2)
vocab=tok.get_vocab();blank=tok.pad_token_id;sep=vocab.get('|')
G=[('dois mil e doze.','2012.'),('dois mil e quinze.','2015.'),('dois mil e vinte e seis,','2026,'),('noventa por cento.','90%.'),('mil novecentos e vinte e oito,','1928,'),('mil novecentos e trinta,','1930,'),('mil novecentos e quarenta e cinco,','1945,'),('vinte milhões de dólares,','US$ 20 milhões,'),('mil novecentos e vinte e nove,','1929,'),('setenta por cento','70%'),('mil novecentos e trinta e um,','1931,'),('seiscentas toneladas','600 toneladas'),('treze anos.','13 anos.'),('setenta e oito milhões','78 milhões'),('cinquenta xícaras','50 xícaras'),('mil novecentos e vinte e cinco.','1925.'),('vinte anos.','20 anos.'),('sete mil toneladas','7 mil toneladas'),('mil novecentos e noventa e dois.','1992.'),('vinte e nove mil','29 mil'),('três mil quilômetros','3 mil quilômetros'),('mil novecentos e noventa e seis,','1996,'),('doze mil metros','12 mil metros'),('mil novecentos e oitenta e três.','1983.'),('vinte e dois mil quilos.','22 mil quilos.'),('Sessenta e nove pessoas,','69 pessoas,'),('dezessete minutos','17 minutos'),('vinte e quatro anos.','24 anos.')]
def faz(ep):
    a,sr=librosa.load(f'{ep}/narr.wav',sr=16000); L=[]
    with torch.no_grad():
        # janelas de 20 s com 2 s de borda, pra caber na memória
        n=len(a); st=16000*20; bd=16000*2; i=0
        while i<n:
            x0=max(0,i-bd); x1=min(n,i+st+bd); lg=mod(fe(a[x0:x1],sampling_rate=16000,return_tensors='pt').input_values).logits[0]; r=lg.shape[0]/(x1-x0); L.append(lg[round((i-x0)*r):round((min(n,i+st)-x0)*r)]); i+=st
    lp=torch.log_softmax(torch.cat(L),-1).numpy()
    gr=lp.argmax(-1); s='';u=-1
    inv={v:k for k,v in vocab.items()}
    for g in gr:
        if g!=u and g!=blank: s+=' ' if g==sep else inv[g]
        u=g
    fal=[p.split() for p in open(f'{ep}/voz.txt').read().strip().split('\n\n')]; mos=[p.split() for p in open(f'{ep}/roteiro.txt').read().strip().split('\n\n')]
    words=[w for p in fal for w in p]; ver=[w for p in mos for w in p]; assert len(words)==len(ver)
    seq=[];own=[]
    for i,w in enumerate(words):
        if i: seq.append(sep);own.append(-1)
        for c in re.sub(r"[^\w-]",'',w.lower()):
            if c in vocab: seq.append(vocab[c]);own.append(i)
    ext=[blank]
    for x in seq: ext+=[x,blank]
    T,N=lp.shape[0],len(ext);D=np.full(N,-1e9);D[0]=lp[0,blank];D[1]=lp[0,ext[1]];B=np.zeros((T,N),np.int8);ea=np.array(ext)
    for t in range(1,T):
        c0=D;c1=np.r_[-1e9,D[:-1]];c2=np.r_[-1e9,-1e9,D[:-2]].copy(); ok=(ea!=blank)&(np.r_[-1,-1,ea[:-2]]!=ea);c2[~ok]=-1e9
        q=np.stack([c0,c1,c2]);k=q.argmax(0);D=q.max(0)+lp[t,ea];B[t]=k
    j=N-1 if D[N-1]>D[N-2] else N-2;path=[0]*T
    for t in range(T-1,-1,-1): path[t]=j;j-=int(B[t,j])
    f=len(a)/16000/T;S={};En={}
    for t,j in enumerate(path):
        if j%2==1:
            i=own[(j-1)//2]
            if i>=0: S.setdefault(i,t*f);En[i]=(t+1)*f
    W=[{'w':w,'s':round(S[i],3),'e':round(En[i],3)} for i,w in enumerate(ver)]; conf=float(np.mean([lp[t,ea[j]] for t,j in enumerate(path)]))
    off=0;P=[]
    for p in mos: P.append(W[off]['s']);off+=len(p)
    disp=[];i=0
    while i<len(W):
        for k,v in G:
            k=k.split()
            if [x['w'] for x in W[i:i+len(k)]]==k:
                vs=v.split(); s0,e0=W[i]['s'],W[i+len(k)-1]['e']
                for z,q in enumerate(vs): disp.append({'w':q,'s':round(s0+(e0-s0)*z/len(vs),3),'e':round(s0+(e0-s0)*(z+1)/len(vs),3)})
                i+=len(k);break
        else: disp.append(dict(W[i]));i+=1
    st_={round(p,3) for p in P};caps=[];cur=[]
    for q,d in enumerate(disp):
        Lc=sum(len(x['w'])+1 for x in cur)
        if cur and (d['s'] in st_ or Lc+len(d['w'])>21 or d['s']-cur[-1]['e']>.3 or (re.search(r'[.?:!,]$',cur[-1]['w']) and (len(cur)>1 or re.search(r'[.?!]$',cur[-1]['w'])))): caps.append(cur);cur=[]
        cur.append(d)
    caps.append(cur)
    # palavra curta solta no fim de bloco (artigo/preposição) desce pro próximo
    for c,nx in zip(caps,caps[1:]):
        if len(c)>2 and re.fullmatch(r'(o|a|os|as|e|de|da|do|em|na|no|que|um|uma|pra|pro|se|com|por|dos|das|nos|ele|só|foi|mais|nem|são|até|pelo)',c[-1]['w'].lower()) and sum(len(x['w'])+1 for x in nx)+len(c[-1]['w'])<=24 and nx[0]['s']-c[-1]['e']<.2: nx.insert(0,c.pop())
    du=len(a)/16000; C=[{'s':c[0]['s'],'e':c[-1]['e'],'w':c} for c in caps]
    for i,c in enumerate(C): c['e']=round(min(C[i+1]['s']-.04 if i+1<len(C) else du+.3,c['e']+.45),3)
    json.dump({'words':W,'paras':P,'caps':C,'dur':round(du+.7,2)},open(f'{ep}/words.json','w'),ensure_ascii=False)
    print('=====',ep,round(du,1),'conf',round(conf,3))
    nn=lambda t:re.sub(r"[^\w ]",'',t.lower().replace('-','')).split()
    A,Bz=nn(' '.join(words)),nn(s)
    for tg,i1,i2,j1,j2 in difflib.SequenceMatcher(None,A,Bz).get_opcodes():
        if tg!='equal': print('  ',' '.join(A[max(0,i1-1):i2+1]),'=>',' '.join(Bz[max(0,j1-1):j2+1]))
for e in sys.argv[1:]: faz(e)
