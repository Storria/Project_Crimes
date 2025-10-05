from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("test").getOrCreate()
df = spark.range(5)
df.show()

input("Press Enter to exit...")  # чтобы окно не закрывалось сразу