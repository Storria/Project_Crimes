import json
import time
import random
from datetime import datetime, timedelta
from kafka import KafkaProducer
import psycopg2
import pandas as pd

# DB connection set up
POSTGRES_CONN = {
    "host": "dbpsql", 
    "port": "5432",
    "database": "crimes",
    "user": "user",
    "password": 12345
}

KAFKA_BROKER = "kafka:9092"
TOPIC = "crimes_topic"

conn = psycopg2.connect(**POSTGRES_CONN)

# Dowload dimensions
df_crime_types = pd.read_sql("SELECT iucr_code, primary_description, secondary_description FROM dim_crime_type", conn)
df_locations = pd.read_sql("""
    SELECT block, location_key, location_description, beat_id, district_id, ward_id, 
           community_area_id, x_coordinate, y_coordinate, latitude, longitude 
    FROM dim_location
""", conn)
df_fact_crimes = pd.read_sql("""
    SELECT MAX(crime_id) as max_id
    FROM fact_crimes
""", conn)

conn.close()

# --- Kafka producer ---
producer = KafkaProducer(
    bootstrap_servers=KAFKA_BROKER,
    value_serializer=lambda v: json.dumps(v).encode("utf-8")
)

# --- Event generator ---
def gen_event(i):
    # Select random value from dimensions
    crime = df_crime_types.sample(1).iloc[0]
    loc = df_locations.sample(1).iloc[0]

    # Random crime_datetime
    random_time = datetime(2024, 1, 1) + timedelta(
        hours=random.randint(0, 23),
        minutes=random.randint(0, 59),
        seconds=random.randint(0, 59)
    )

    # Event`s data
    event = {
        "crime_id": int(int(df_fact_crimes.iloc[0]["max_id"] or 0) + i),
        "case_number": f"CN{random.randint(100000, 999999)}",
        "crime_datetime": random_time.strftime("%m/%d/%Y %I:%M:%S %p"),
        "block": loc["block"],
        "iucr_code": crime["iucr_code"],
        "primary_type": crime["primary_description"],
        "description": crime["secondary_description"],
        "is_arrest": "false",
        "is_domestic": random.choice(["true", "false"]),
        "location_description": loc["location_description"],
        "beat_id": int(loc["beat_id"]) if pd.notnull(loc["beat_id"]) else None,
        "district_id": int(loc["district_id"]) if pd.notnull(loc["district_id"]) else None,
        "ward_id": int(loc["ward_id"]) if pd.notnull(loc["ward_id"]) else None,
        "community_area_id": int(loc["community_area_id"]) if pd.notnull(loc["community_area_id"]) else None,
        "x_coordinate": float(loc["x_coordinate"]) if pd.notnull(loc["x_coordinate"]) else None,
        "y_coordinate": float(loc["y_coordinate"]) if pd.notnull(loc["y_coordinate"]) else None,
        "latitude": float(loc["latitude"]) if pd.notnull(loc["latitude"]) else None,
        "longitude": float(loc["longitude"]) if pd.notnull(loc["longitude"]) else None,
        "fbi_code": f"{random.randint(0, 25):02d}"
    }
    return event

i = 0
for i in range(1000):
    ev = gen_event(i)
    producer.send(TOPIC, ev)
    print(f"✅ Sent event {i}: {ev['case_number']} | {ev['iucr_code']} | {ev['location_description']}")
    i += 1
    time.sleep(1)
