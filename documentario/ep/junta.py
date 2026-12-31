import glob,sys,numpy as np,soundfile as sf,librosa
for k in sys.argv[1:]:
    P=[]
    for b,a in enumerate(sorted(glob.glob(f'{k}/bruto_blocos/*.wav'))):
        w,sr=sf.read(a,dtype='float32'); w,_=librosa.effects.trim(w,top_db=38); P+=[w/np.sqrt((w**2).mean())*.08,np.zeros(int(sr*.42),np.float32)]
    w=np.concatenate(P); sf.write(f'{k}/bruto.wav',w,sr); print(k,round(len(w)/sr,1))
