from pyspark.sql import SparkSession
from pyspark.sql.functions import col, to_timestamp, to_date

spark = SparkSession.builder.appName("silver_crimes").getOrCreate()

df_raw = spark.read.parquet("bronze/bronze_chicago_crimes")

# Rename columns
df_renamed = df_raw.select(
    col("ID").alias("crime_id"),
    col("Case Number").alias("case_number"),
    to_timestamp(col("Date"), "MM/dd/yyyy hh:mm:ss a").alias("crime_datetime"),
    col("Block").alias("block"),
    col("IUCR").alias("iucr_code"),
    col("Primary Type").alias("primary_type"),
    col("Description").alias("description"),
    col("Location Description").alias("location_description"),
    col("Arrest").cast("boolean").alias("is_arrest"),
    col("Domestic").cast("boolean").alias("is_domestic"),
    col("Beat").cast("int").alias("beat_id"),
    col("District").cast("int").alias("district_id"),
    col("Ward").cast("int").alias("ward_id"),
    col("Community Area").cast("int").alias("community_area_id"),
    col("FBI Code").alias("fbi_code"),
    col("X Coordinate").cast("double").alias("x_coordinate"),
    col("Y Coordinate").cast("double").alias("y_coordinate"),
    col("Latitude").cast("double").alias("latitude"),
    col("Longitude").cast("double").alias("longitude"),
    col("Location").alias("location_geo_point")
)

# Extract crime date from crime datetime
df_full = df_renamed.withColumn("crime_date", to_date(col("crime_datetime")))

# Work with NULL
df_wo_null = df_full.fillna({"location_description": "Unknown", "iucr_code": "INVALID", "primary_type": "INVALID"})
df_valid = df_wo_null.dropna(subset=["latitude", "longitude"]).dropDuplicates(["crime_id"])

# Remove rows with latitude/longitude outside Chicago range
df_filtered = df_valid.filter(
    (col("latitude").between(41.6, 42.1)) &
    (col("longitude").between(-87.95, -87.5))
)

# List of columns without crime_id и crime_datetime
dedup_cols = [c for c in df_filtered.columns if c not in ("crime_id", "crime_datetime")]

# Drop duplicates by selected columns
df = df_filtered.dropDuplicates(dedup_cols)

# Write in PostgreSQL
df.write \
  .format("jdbc") \
  .option("url", "jdbc:postgresql://postgres_db_host:5432/crimes") \
  .option("dbtable", "silver_crimes") \
  .option("user", "user") \
  .option("password", "12345") \
  .option("driver", "org.postgresql.Driver") \
  .mode("overwrite") \
  .save()

spark.stop()