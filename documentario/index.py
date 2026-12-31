import sys,json,os,time,threading,random,urllib.parse as u,requests,io,pyarrow.parquet as pq
from concurrent.futures import ThreadPoolExecutor
ds,out,k,n=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4])
B=f"https://huggingface.co/datasets/common-canvas/{ds}/resolve/main/"
tl=threading.local()
def S():
    if not hasattr(tl,'s'): tl.s=requests.Session()
    return tl.s
def get(url,h,**k):
    for a in range(7):
        try:
            r=S().get(url,headers=h,timeout=60,**k)
            if r.status_code==429: time.sleep(20+random.random()*20); continue
            if r.status_code<400: return r
        except Exception: pass
        time.sleep(1.5*(a+1))
    raise IOError(url)
def resolve(url):
    for _ in range(3):
        r=get(url,{'Range':'bytes=0-0'},allow_redirects=False); l=r.headers.get('Location')
        if not l: return url
        url='https://huggingface.co'+l if l[0]=='/' else l
        if 'huggingface.co/datasets' not in url and 'huggingface.co/api' not in url: return url
    return url
class R(io.RawIOBase):
    def __init__(s,loc,size): s.loc=loc;s.size=size;s.p=0;s.c=(0,b'')
    def seekable(s):return True
    def readable(s):return True
    def tell(s):return s.p
    def seek(s,o,w=0): s.p=o if w==0 else s.p+o if w==1 else s.size+o; return s.p
    def read(s,n=-1):
        if n<0:n=s.size-s.p
        a,b=s.c
        if not(a<=s.p and s.p+n<=a+len(b)):
            m=min(max(n,s.want),s.size-s.p) ; b=get(s.loc,{'Range':f'bytes={s.p}-{s.p+m-1}'}).content; a=s.p; s.c=(a,b)
        d=b[s.p-a:s.p-a+n]; s.p+=len(d); return d
    want=300000
cols=['photoid','unickname','title','usertags','pageurl','licenseurl','datetaken','width','height']
def do(i,nm,sz):
    o=f'{out}/{i:05d}.parquet'
    if os.path.exists(o): return
    r=R(resolve(B+u.quote(nm)),sz); p=pq.ParquetFile(r); r.want=max(20000,int(sum(p.metadata.row_group(0).column(c).total_compressed_size for c in range(p.metadata.num_columns) if p.metadata.row_group(0).column(c).path_in_schema in cols+['downloadurl'])*1.15))
    ts=[]
    import pyarrow as pa
    for g in range(p.metadata.num_row_groups):
        t=p.read_row_group(g,columns=cols); ts.append(t.append_column('rg',pa.array([g]*t.num_rows,pa.int32())).append_column('ri',pa.array(range(t.num_rows),pa.int32())))
    pq.write_table(pa.concat_tables(ts),o+'.t',compression='zstd'); os.rename(o+'.t',o)
f=json.load(open(ds+'.json')); L=[(i,a,b) for i,(a,b) in enumerate(f) if b>200000 and 'range=0-256' not in a and 'range=256-512' not in a]
random.Random(1).shuffle(L); L=L[k::n]
def safe(x):
    try: do(*x); return 1
    except Exception as e: print(x[0],repr(e)[:150],flush=True); return 0
t=time.time(); c=0
with ThreadPoolExecutor(24) as ex:
    for z in ex.map(safe,L):
        c+=1
        if c%50==0: print(c,len(L),round(time.time()-t),flush=True)
print('FIM',c,flush=True)
