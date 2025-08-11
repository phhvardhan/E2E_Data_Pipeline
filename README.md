# End-to-End AWS Data Pipeline with S3, Athena, Glue, and QuickSight (2025 Edition)
Production-style, serverless analytics pipeline: ingest -> validate/transform -> model -> visualize.
## Architecture
- Ingestion: Python uploader writes raw, partitioned data to S3 (`s3://<bucket>/raw/<table>/ingest_dt=YYYY-MM-DD/`).
- Transformation: Pandas/PySpark (Glue optional). Schema validation hooks.
- Modeling: Athena external tables (star schema).
- Visualization: QuickSight dashboards.
- Automation: GitHub Actions; optional EventBridge/Lambda scheduling.
## Setup
```bash
pip install -r requirements.txt
export AWS_REGION=us-east-1
export S3_BUCKET=my-analytics-bucket
export RAW_PREFIX=raw
export CURATED_PREFIX=curated
python ingestion/upload_to_s3.py --table sales --date 2025-01-31 --file data/sample/sales_2025-01-31.csv
python transformation/transform_sales_data.py --date 2025-01-31
```
Adjust S3 locations in `modeling/sql/*.sql` before running Athena DDL.
