import sys,json,librosa,torch,numpy as np
from transformers import Wav2Vec2ForCTC,Wav2Vec2CTCTokenizer,Wav2Vec2FeatureExtractor
m='w2v';tok=Wav2Vec2CTCTokenizer.from_pretrained(m);fe=Wav2Vec2FeatureExtractor.from_pretrained(m);mod=Wav2Vec2ForCTC.from_pretrained(m).eval()
def ph(a):
    with torch.no_grad(): return tok.decode(mod(fe(a,sampling_rate=16000,return_tensors='pt').input_values).logits[0].argmax(-1))
if __name__=='__main__':
    for f in sys.argv[1:]:
        a,_=librosa.load(f,sr=16000);print(f,'|',ph(a))
