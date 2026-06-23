# Gold Layer - Aggregated business data
from pyspark.sql import SparkSession
from pyspark.sql.functions import sum

spark = SparkSession.builder.getOrCreate()

df = spark.table("demo.silver_sales")

gold_df = (
    df.groupBy("customer")
      .agg(sum("amount").alias("total_sales"))
)

gold_df.write.mode("overwrite").format("delta").saveAsTable(
    "demo.gold_sales"
)