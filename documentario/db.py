import duckdb
c=duckdb.connect('foto.db',config={'memory_limit':'3GB','threads':2,'temp_directory':'tmpd','preserve_insertion_order':'false'})
c.execute("create or replace table cap as select cast(split_part(asset_instance_id,':',2) as bigint) pid,image_shard sh,cast(split_part(image_member,':',2) as int) r,caption_text c from 'cap/*.parquet'")

print(c.execute('select count(*) from cap').fetchall())
