from pyspark.sql import SparkSession
from pyspark.sql.functions import current_timestamp, input_file_name
import os

spark = SparkSession.builder.appName("bronze_arrests").getOrCreate()

data_path = os.path.join("data", "Arrests.csv")
df = spark.read.csv(data_path, header=True, inferSchema=True)

df = df.withColumn("load_timestamp", current_timestamp()) \
       .withColumn("source_file", input_file_name())

df.write.mode("overwrite").parquet("bronze/bronze_chicago_arrests")
spark.stop()