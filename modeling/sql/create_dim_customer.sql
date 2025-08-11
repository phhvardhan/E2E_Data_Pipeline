CREATE EXTERNAL TABLE IF NOT EXISTS analytics.dim_customer (
  customer_id string, country string, loyalty_tier string
) PARTITIONED BY (ingest_dt string) STORED AS PARQUET
LOCATION 's3://YOUR_BUCKET/curated/dim_customer/'
TBLPROPERTIES ('projection.enabled'='true','projection.ingest_dt.type'='date','projection.ingest_dt.format'='yyyy-MM-dd','projection.ingest_dt.range'='2025-01-01,NOW','storage.location.template'='s3://YOUR_BUCKET/curated/dim_customer/ingest_dt=${ingest_dt}/');