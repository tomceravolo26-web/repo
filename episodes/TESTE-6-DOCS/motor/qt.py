import duckdb,sys
c=duckdb.connect('foto.db',read_only=True,config={'memory_limit':'1.5GB','threads':2})
for q in sys.argv[1].split(';;'):
    rows=c.execute(f"select pid,n,dt[:10],t,g,d from yf where {q} limit 45").fetchall(); print('###',q,len(rows))
    for r in rows: print(r[0],r[1],r[2],'|',r[3],'|',(r[4] or '')[:90],'|',(r[5] or '')[:90].replace('\n',' '))
