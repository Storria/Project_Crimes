from pyspark.sql import SparkSession
from pyspark.sql.functions import col, when, lpad, lower, trim, lit

spark = SparkSession.builder.appName("silver_ucr").getOrCreate()

ucr_raw = spark.read.parquet("bronze/bronze_chicago_ucr")

ucr_clean = ucr_raw.filter(col("ACTIVE") == True).select(
    lpad(col("IUCR"), 4, "0").alias("iucr_code"),
    col("PRIMARY DESCRIPTION").alias("primary_description"),
    col("SECONDARY DESCRIPTION").alias("secondary_description"),
    col("INDEX CODE").alias("index_code")
)

crimes_df = spark.read \
    .format("jdbc") \
    .option("url", "jdbc:postgresql://postgres_db_host:5432/crimes") \
    .option("dbtable", "silver_crimes") \
    .option("user", "user") \
    .option("password", "12345") \
    .option("driver", "org.postgresql.Driver") \
    .load()

crimes_codes = (
    crimes_df
    .select(
        col("iucr_code").alias("iucr_code"),
        col("primary_type").alias("primary_description"),
        col("description").alias("secondary_description")
    )
    .withColumn("index_code", lit("Unclassified"))
    .dropna(subset=["iucr_code"])
    .dropDuplicates(["iucr_code"])
)

missing_codes = crimes_codes.join(ucr_clean, on="iucr_code", how="left_anti")
ucr_full = ucr_clean.unionByName(missing_codes)

df = ucr_full.fillna({"primary_description": "Unknown", "secondary_description": "Unknown", "index_code": "Unclassified"}).dropDuplicates(["iucr_code"])

df.write \
  .format("jdbc") \
  .option("url", "jdbc:postgresql://postgres_db_host:5432/crimes") \
  .option("dbtable", "silver_ucr_codes") \
  .option("user", "user") \
  .option("password", "12345") \
  .option("driver", "org.postgresql.Driver") \
  .mode("overwrite") \
  .save()

spark.stop()