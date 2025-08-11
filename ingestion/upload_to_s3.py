import argparse, os, sys, boto3
p=argparse.ArgumentParser();p.add_argument('--table',required=True);p.add_argument('--date',required=True);p.add_argument('--file',required=True);a=p.parse_args()
b=os.environ.get('S3_BUCKET');pre=os.environ.get('RAW_PREFIX','raw');r=os.environ.get('AWS_REGION','us-east-1')
if not b: sys.exit('S3_BUCKET required'); import os
k=f"{pre}/{a.table}/ingest_dt={a.date}/"+os.path.basename(a.file); s3=boto3.client('s3',region_name=r); s3.upload_file(a.file,b,k); print('Uploaded',f's3://{b}/{k}')