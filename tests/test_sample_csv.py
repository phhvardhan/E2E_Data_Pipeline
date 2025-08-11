import pandas as pd, pathlib as p
def test_sample_csv_columns():
    f=p.Path('data/sample/sales_2025-01-31.csv'); assert f.exists()
    df=pd.read_csv(f); exp={'order_id','customer_id','product_id','order_ts','quantity','unit_price','shipping_cost','currency','country','loyalty_tier'}
    assert exp.issubset(df.columns)