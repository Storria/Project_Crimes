from pyspark.sql import SparkSession
from pyspark.sql.functions import current_timestamp
import os

spark = SparkSession.builder.appName("bronze_ucr").getOrCreate()

data_path = os.path.join("data", "IUCR_Codes.csv")
df = spark.read.csv(data_path, header=True, inferSchema=True)

df = df.withColumn("load_timestamp", current_timestamp())

df.write.mode("overwrite").parquet("bronze/bronze_chicago_ucr")
spark.stop()