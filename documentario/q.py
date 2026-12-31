import duckdb,sys,urllib.parse as u
c=duckdb.connect('foto.db',read_only=True,config={'memory_limit':'1.5GB','threads':2})
def show(rows):
    for r in rows: print(r[0],'|',r[1],'|',(r[2] or '')[:int(sys.argv[2]) if len(sys.argv)>2 else 230].replace('\n',' '))
for q in sys.argv[1].split(';;'):
    lim=40
    w=q
    rows=c.execute(f"select pid, regexp_extract(sh,'range=([^/]+)',1), c from cap where {w} limit {lim}").fetchall(); print('###',q,len(rows)); show(rows)
