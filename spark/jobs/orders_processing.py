# spark/jobs/orders_processing.py

"""
الوظيفة:
- قراءة من Kafka في الوقت الفعلي
- حساب مقاييس كل 5 دقائق
- عرض النتائج
"""

from pyspark.sql import SparkSession
from pyspark.sql.functions import *

spark = SparkSession.builder \
    .appName("RealtimeOrders") \
    .getOrCreate()

# قراءة من Kafka
orders = spark.readStream \
    .format("kafka") \
    .option("kafka.bootstrap.servers", "kafka:29092") \
    .option("subscribe", "orders") \
    .load()

# تحويل من JSON
orders_df = orders.select(
    from_json(
        col("value").cast("string"),
        schema
    ).alias("data")
).select("data.*")

# حساب مقاييس كل 5 دقائق
metrics = orders_df \
    .withWatermark("timestamp", "10 minutes") \
    .groupBy(
        window(col("timestamp"), "5 minutes")
    ).agg(
        count("order_id").alias("order_count"),
        sum("amount").alias("total_revenue"),
        avg("amount").alias("avg_order")
    )

# عرض النتائج
query = metrics.writeStream \
    .outputMode("complete") \
    .format("console") \
    .start()

query.awaitTermination()