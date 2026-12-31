import json,time,urllib.parse as u,requests,io,pyarrow.parquet as pq
S=requests.Session(); B="https://huggingface.co/datasets/common-canvas/%s/resolve/main/"
class R(io.RawIOBase):
    n=0;b=0
    def __init__(s,url,size):
        s.url=url;s.size=size;s.p=0
        r=S.get(url,headers={'Range':'bytes=0-0'},allow_redirects=False,timeout=30); s.loc=r.headers.get('Location',url)
        if s.loc.startswith('/'): 
            r=S.get('https://huggingface.co'+s.loc,headers={'Range':'bytes=0-0'},allow_redirects=False); s.loc=r.headers.get('Location',s.loc)
    def seekable(s):return True
    def readable(s):return True
    def tell(s):return s.p
    def seek(s,o,w=0): s.p=o if w==0 else s.p+o if w==1 else s.size+o; return s.p
    def read(s,n=-1):
        if n<0:n=s.size-s.p
        if n==0:return b''
        r=S.get(s.loc,headers={'Range':f'bytes={s.p}-{s.p+n-1}'},timeout=60); r.raise_for_status(); s.p+=len(r.content); R.n+=1;R.b+=len(r.content); return r.content
if __name__=='__main__':
    f=json.load(open('commoncatalog-cc-by.json'))
    for i in (100,2700,4000):
        n,sz=f[i]; t=time.time(); R.n=R.b=0
        x=R(B%'commoncatalog-cc-by'+u.quote(n),sz); p=pq.ParquetFile(x); m=p.metadata
        print(n[:60],sz//1e6,'rows',m.num_rows,'rg',m.num_row_groups,time.time()-t,R.n,R.b)
        if i==100:
            for c in range(m.num_columns):
                q=m.row_group(0).column(c); print(q.path_in_schema,q.total_compressed_size,end='; ')
        cols=['photoid','title','usertags','pageurl','licenseurl','unickname','width','height']
        cols=[c for c in cols if c in p.schema.names]
        t2=p.read(columns=cols); print(t2.num_rows,time.time()-t,R.n,R.b); print(t2.slice(0,2).to_pylist())
