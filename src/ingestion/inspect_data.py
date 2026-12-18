import pyarrow.parquet as pq
import pandas as pd

file_path = "/Volumes/KARUSAGU/development/transportation_pipeline/data/raw/yellow_taxi/yellow_tripdata_2025-01.parquet"

#read parquet metadata
parquet_file = pq.ParquetFile(file_path)

print("Number of rows:",parquet_file.metadata.num_rows)
print("Number of columns:",parquet_file.metadata.num_columns)

#display column names and data types
print("Schema:")
print(parquet_file.schema)

#read the first 10 records
df = pd.read_parquet(file_path, engine='pyarrow')
print("First 10 records:")
print(df.head(10))