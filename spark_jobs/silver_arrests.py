from pyspark.sql import SparkSession
from pyspark.sql.functions import col, to_date, when, to_timestamp

spark = SparkSession.builder.appName("silver_arrests").getOrCreate()

df = spark.read.parquet("bronze/bronze_chicago_arrests")

df = df.select(
    col("CB_NO").alias("arrest_id"),
    col("CASE NUMBER").alias("case_number"),
    to_timestamp(col("ARREST DATE"), "MM/dd/yyyy hh:mm:ss a").alias("arrest_date"),
    col("RACE").alias("arrestee_race"),
    col("CHARGE 1 STATUTE").alias("charge_one_statue"),
    col("CHARGE 1 DESCRIPTION").alias("charge_one_description"),
    when(col("CHARGE 1 TYPE") == "F", "felony")
    .when(col("CHARGE 1 TYPE") == "M", "misdemeanor")
    .otherwise("other").alias("charge_one_type")
)

df = df.dropna(subset=["case_number"]).dropDuplicates(["arrest_id"])

df.write \
  .format("jdbc") \
  .option("url", "jdbc:postgresql://postgres_db_host:5432/crimes") \
  .option("dbtable", "silver_arrests") \
  .option("user", "user") \
  .option("password", "12345") \
  .option("driver", "org.postgresql.Driver") \
  .mode("overwrite") \
  .save()

spark.stop()