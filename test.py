import pandas as pd

df = pd.read_parquet("feature_store.parquet")

print(df.shape)
print(df.columns)
print(df.head())