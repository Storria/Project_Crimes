from pyspark.sql import SparkSession
from pyspark.sql.functions import current_timestamp, input_file_name
import os

spark = SparkSession.builder.appName("bronze_crimes").getOrCreate()

# Путь к папке с данными
data_dir = os.path.join("data", "crimes")  # все CSV в этой папке
csv_files_path = os.path.join(data_dir, "*.csv")  # все CSV файлы

# Чтение всех CSV файлов в папке
df = spark.read.csv(csv_files_path, header=True, inferSchema=True)

# Добавляем метаданные
df = df.withColumn("load_timestamp", current_timestamp()) \
       .withColumn("source_file", input_file_name())

# Запись в Parquet (Bronze Layer)
df.write.mode("overwrite").parquet("bronze/bronze_chicago_crimes")

spark.stop()