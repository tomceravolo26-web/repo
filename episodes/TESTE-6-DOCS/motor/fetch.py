import sys,json,os,io,threading
import duckdb
from concurrent.futures import ThreadPoolExecutor
def meta():
    return json.load(open('img/meta.json')) if os.path.exists('img/meta.json') else {}
def fetch(pids,th=1):
    M=meta(); pids=[int(p) for p in dict.fromkeys(pids) if not (os.path.exists(f'img/{p}.jpg') and str(p) in M)]
    if not pids: return
    a=sys.argv; sys.argv=['x','commoncatalog-cc-by','/tmp','0','999999']
    ns={}; exec(open('index.py').read().split("cols=['photoid'")[0],ns); sys.argv=a
    size=dict((x,y) for x,y in json.load(open('commoncatalog-cc-by.json')))
    c=duckdb.connect('foto.db',read_only=True,config={'memory_limit':'1500MB','threads':2})
    rows=c.execute(f"select pid,sh,r from cap where pid in ({','.join(map(str,pids))})").fetchall(); c.close()
    from PIL import Image; Image.MAX_IMAGE_PIXELS=None
    lk=threading.Lock()
    def one(x):
        pid,sh,r=x
        try:
            f=ns['R'](ns['resolve'](ns['B']+ns['u'].quote(sh)),size[sh]); f.want=300000; p=ns['pq'].ParquetFile(f); k=r
            for g in range(p.metadata.num_row_groups):
                n=p.metadata.row_group(g).num_rows
                if k<n: break
                k-=n
            f.want=20000
            m=p.read_row_group(g,columns=['photoid','title','description','usertags','unickname','pageurl','licenseurl','datetaken','latitude','longitude']).slice(k,1).to_pylist()[0]
            assert m['photoid']==pid,(m['photoid'],pid)
            # percorre só as páginas necessárias da coluna jpg
            col=[p.metadata.row_group(g).column(i) for i in range(p.metadata.num_columns) if p.metadata.row_group(g).column(i).path_in_schema=='jpg'][0]
            b=p.read_row_group(g,columns=['jpg'],use_threads=False)['jpg'][k]; b=b.as_py(); b=b['bytes'] if isinstance(b,dict) else b
            im=Image.open(io.BytesIO(b)); 
            from PIL import ImageOps
            im=ImageOps.exif_transpose(im).convert('RGB'); im.thumbnail((3200,3200),Image.LANCZOS); im.save(f'img/{pid}.jpg',quality=93)
            m['size']=im.size
            with lk: M[str(pid)]=m; json.dump(M,open('img/meta.json','w'),ensure_ascii=False,default=str)
        except Exception as e: print('erro',pid,repr(e)[:160],flush=True)
    with ThreadPoolExecutor(th) as ex: list(ex.map(one,rows))
def sheet(pids,out,cols=9,w=170,h=170):
    from PIL import Image,ImageDraw,ImageFont
    P=[p for p in pids if os.path.exists(f'img/{p}.jpg')]; R=-(-len(P)//cols); S=Image.new('RGB',(cols*w,R*(h+16)),'white'); d=ImageDraw.Draw(S)
    for i,p in enumerate(P):
        im=Image.open(f'img/{p}.jpg'); im.draft('RGB',(500,500)); im.thumbnail((w-4,h-4)); x,y=i%cols*w,i//cols*(h+16); S.paste(im,(x+2,y+16)); d.text((x+3,y+2),str(p),fill='black')
    S.save(out,quality=85)
if __name__=='__main__':
    # args: nome 'where1;;where2' lim [pids...]
    nm,qs,lim=sys.argv[1],sys.argv[2],int(sys.argv[3]); pids=[int(x) for x in sys.argv[4:]]
    if qs!='-':
        c=duckdb.connect('foto.db',read_only=True,config={'memory_limit':'1500MB','threads':2})
        parts=[q for q in qs.split(';;')]
        # uma única varredura
        sel=','.join(f"max(case when {q} then 1 else 0 end)" for q in parts)
        rows=c.execute(f"select pid,{','.join('('+q+')' for q in parts)} from cap where (sh like '%range=1024%' or sh like '%range=2048%' or sh like '%range=4096%') and ({' or '.join('('+q+')' for q in parts)})").fetchall(); c.close()
        import random; random.Random(7).shuffle(rows)
        for i,q in enumerate(parts):
            h=[x[0] for x in rows if x[i+1]]; print(len(h),q); pids+=h[:lim]
    pids=list(dict.fromkeys(pids)); fetch(pids); sheet(pids,f'sheets/{nm}.jpg')
    M=meta()
    for p in pids:
        m=M.get(str(p)); 
        if m: print(p,m['unickname'],(m['datetaken'] or '')[:10],'|',m['title'][:60],m['size'])
