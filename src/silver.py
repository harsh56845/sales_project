# Silver Layer - Data cleaning and transformation
from pyspark.sql import SparkSession

spark = SparkSession.builder.getOrCreate()

df = spark.table("demo.bronze_sales")

df = df.dropDuplicates()

df.write.mode("overwrite").format("delta").saveAsTable(
    "demo.silver_sales"
)