import argparse, os, sys, pandas as pd, boto3, io
p=argparse.ArgumentParser();p.add_argument('--date',required=True);a=p.parse_args()
b=os.environ.get('S3_BUCKET');raw=os.environ.get('RAW_PREFIX','raw');cur=os.environ.get('CURATED_PREFIX','curated')
if not b: sys.exit('S3_BUCKET required')
s3=boto3.client('s3')
src=f"{raw}/sales/ingest_dt={a.date}/sales_{a.date}.csv"
buf=io.BytesIO(); s3.download_fileobj(b,src,buf); buf.seek(0); df=pd.read_csv(buf)
exp=['order_id','customer_id','product_id','order_ts','quantity','unit_price','shipping_cost','currency','country','loyalty_tier']
if not set(exp).issubset(df.columns): sys.exit('Missing required columns')
df['line_total']=pd.to_numeric(df['quantity'],errors='coerce').fillna(0)*pd.to_numeric(df['unit_price'],errors='coerce').fillna(0)+pd.to_numeric(df['shipping_cost'],errors='coerce').fillna(0)
fact=df[['order_id','customer_id','product_id','order_ts','quantity','unit_price','shipping_cost','line_total']]
import pyarrow as pa, pyarrow.parquet as pq
def w(df,key): 
    out=io.BytesIO(); pq.write_table(pa.Table.from_pandas(df), out); out.seek(0); s3.upload_fileobj(out,b,key)
w(fact,f"{cur}/fact_sales/ingest_dt={a.date}/part-0.parquet")
