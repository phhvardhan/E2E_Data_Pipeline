CREATE EXTERNAL TABLE IF NOT EXISTS analytics.fact_sales (
  order_id string, customer_id string, product_id string, order_ts timestamp,
  quantity int, unit_price double, shipping_cost double, line_total double
) PARTITIONED BY (ingest_dt string) STORED AS PARQUET
LOCATION 's3://YOUR_BUCKET/curated/fact_sales/'
TBLPROPERTIES ('projection.enabled'='true','projection.ingest_dt.type'='date','projection.ingest_dt.format'='yyyy-MM-dd','projection.ingest_dt.range'='2025-01-01,NOW','storage.location.template'='s3://YOUR_BUCKET/curated/fact_sales/ingest_dt=${ingest_dt}/');