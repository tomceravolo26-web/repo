import sys,json,io,os,re
a=sys.argv[1:]; H=[json.loads(l) for l in open('wit_hits.jsonl')]
sel=[]
for pat in a:
    h=[x for x in H if re.search(pat,x[3],re.I)]; seen=set()
    for x in h:
        if x[3] not in seen: seen.add(x[3]); sel.append(x)
sys.argv=['x','commoncatalog-cc-by','/tmp','0','999999']; ns={}; exec(open('index.py').read().split("cols=['photoid'")[0],ns)
import pyarrow as pa,urllib.parse as u
from PIL import Image
sz=dict(json.load(open('wit_base.json'))); os.makedirs('wit',exist_ok=True); M=json.load(open('wit/meta.json')) if os.path.exists('wit/meta.json') else {}
for nm,g,k,url,w,h,t,cap in sel:
    n=re.sub(r'\W+','_',u.unquote(url.split('/')[-1]))[:60]
    if n in M: continue
    f=ns['R'](ns['resolve']("https://huggingface.co/datasets/wikimedia/wit_base/resolve/main/"+nm),sz[nm]); f.want=65536; p=ns['pq'].ParquetFile(f)
    # lê em fatias pra não estourar memória
    i=0
    for b in p.iter_batches(batch_size=512,row_groups=[g],columns=['image.bytes']):
        if k<i+b.num_rows: d=b.to_pylist()[k-i]['image']['bytes']; break
        i+=b.num_rows
    im=Image.open(io.BytesIO(d)).convert('RGB'); im.save(f'wit/{n}.png'); M[n]=dict(url=url,orig=[w,h],size=im.size,cap=cap); json.dump(M,open('wit/meta.json','w'),ensure_ascii=False,indent=0); print(n,im.size,(w,h),cap[:120].replace('\n',' '),flush=True)
