from pyspark.sql import SparkSession
import os

spark = SparkSession.builder.getOrCreate()

repo_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
local_fs_path = os.path.join(repo_root, "data", "sales.csv")
paths_to_try = [
    "dbfs:/Workspace/data/sales.csv",
    "/Workspace/data/sales.csv",
    "dbfs:/FileStore/sales.csv",
    f"file://{local_fs_path}",
    local_fs_path,
]

last_err = None
for p in paths_to_try:
    try:
        df = spark.read.csv(p, header=True, inferSchema=True)
        print(f"Loaded sales.csv from: {p}")
        break
    except Exception as e:
        last_err = e
else:
    tried = "\n".join(paths_to_try)
    raise RuntimeError(
        "Could not find sales.csv at any of the expected locations:\n" + tried
        + "\n\nOn Databricks upload your file to DBFS (for example to dbfs:/FileStore/sales.csv)"
    ) from last_err

df.write.mode("overwrite").format("delta").saveAsTable("demo.bronze_sales")