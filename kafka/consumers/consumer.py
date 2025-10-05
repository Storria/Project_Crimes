from pyspark.sql import SparkSession
from pyspark.sql.functions import (
    from_json, col, current_timestamp, to_timestamp, when
)
from pyspark.sql.types import (
    StructType, StructField, StringType, BooleanType, DoubleType, IntegerType
)

# Create SparkSession
spark = (
    SparkSession.builder
    .appName("KafkaToPostgresStreaming")
    .config("spark.jars.packages", "org.apache.spark:spark-sql-kafka-0-10_2.12:3.3.2,org.postgresql:postgresql:42.6.0")
    .getOrCreate()
)

kafka_bootstrap = "kafka:9092"  
topic = "crimes_topic"

postgres_url = "jdbc:postgresql://dbpsql:5432/crimes"
postgres_user = "user"
postgres_password = 12345
postgres_table = "realtime_crimes"

# Kafka schema
schema = StructType([
    StructField("crime_id", StringType()),
    StructField("case_number", StringType()),
    StructField("crime_datetime", StringType()), 
    StructField("block", StringType()),
    StructField("iucr_code", StringType()),
    StructField("primary_type", StringType()),
    StructField("description", StringType()),
    StructField("is_arrest", StringType()),
    StructField("is_domestic", StringType()),
    StructField("location_description", StringType()),
    StructField("beat_id", StringType()),
    StructField("district_id", StringType()),
    StructField("ward_id", StringType()),
    StructField("community_area_id", StringType()),
    StructField("x_coordinate", StringType()),
    StructField("y_coordinate", StringType()),
    StructField("latitude", StringType()),
    StructField("longitude", StringType()),
    StructField("fbi_code", StringType())
])

# Read stream from Kafka
df_raw = (
    spark.readStream
    .format("kafka")
    .option("kafka.bootstrap.servers", kafka_bootstrap)
    .option("subscribe", topic)
    .option("startingOffsets", "earliest") # "latest"
    .load()
)

# Parsing JSON from Kafka
df_parsed = (
    df_raw.selectExpr("CAST(value AS STRING) as json_str")
    .select(from_json(col("json_str"), schema).alias("data"))
    .select("data.*")
)

# Transformations
df_transformed = (
    df_parsed
    .withColumn("crime_datetime", to_timestamp(col("crime_datetime"), "MM/dd/yyyy hh:mm:ss a"))
    .withColumn("is_arrest", when(col("is_arrest") == "true", True).otherwise(False))
    .withColumn("is_domestic", when(col("is_domestic") == "true", True).otherwise(False))
    .withColumn("beat_id", col("beat_id").cast("int"))
    .withColumn("district_id", col("district_id").cast("int"))
    .withColumn("ward_id", col("ward_id").cast("int"))
    .withColumn("community_area_id", col("community_area_id").cast("int"))
    .withColumn("x_coordinate", col("x_coordinate").cast("double"))
    .withColumn("y_coordinate", col("y_coordinate").cast("double"))
    .withColumn("latitude", col("latitude").cast("double"))
    .withColumn("longitude", col("longitude").cast("double"))
    .withColumn("processing_time", current_timestamp())
)

# Write batch in PostgreSQL DB
def write_to_postgres(batch_df, batch_id):
    (
        batch_df.write
        .format("jdbc")
        .option("url", postgres_url)
        .option("dbtable", postgres_table)
        .option("user", postgres_user)
        .option("password", postgres_password)
        .option("driver", "org.postgresql.Driver")
        .mode("append")
        .save()
    )

print("Starting streaming query...")
# Start stream
query = (
    df_transformed.writeStream
    .foreachBatch(write_to_postgres)
    .outputMode("append")
    .start()
)
print("Query started, awaiting termination...")
# --- Await termination
spark.streams.awaitAnyTermination()