import duckdb
c=duckdb.connect('foto.db',config={'memory_limit':'3GB','threads':2,'temp_directory':'tmpd','preserve_insertion_order':'false'})
c.execute("create or replace table cap as select cast(split_part(asset_instance_id,':',2) as bigint) pid,image_shard sh,cast(split_part(image_member,':',2) as int) r,caption_text c from 'cap/*.parquet'")
c.execute("""create or replace table yf as select photoid pid,title_clean t,description_clean d,usertags g,pageurl u,unickname n,datetaken dt,licenseurl l from read_json('yf/*.jsonl.gz',format='newline_delimited',columns={photoid:'BIGINT',title_clean:'VARCHAR',description_clean:'VARCHAR',usertags:'VARCHAR',pageurl:'VARCHAR',unickname:'VARCHAR',datetaken:'VARCHAR',licenseurl:'VARCHAR'},ignore_errors=true) where licenseurl like '%/by/%'""")
print(c.execute('select (select count(*) from cap),(select count(*) from yf)').fetchall())
