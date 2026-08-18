import os
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, avg, when, current_timestamp

def create_spark_session():
    return SparkSession.builder \
        .appName("DaxwellOperationalAnalytics") \
        .master("local[*]") \
        .getOrCreate()

def process_operational_data(spark, sample_data):
    columns = ["order_id", "product_id", "supplier_id", "quantity_ordered", "unit_price", "shipping_delay_days"]
    df = spark.createDataFrame(sample_data, schema=columns)
    
    transformed_df = df.withColumn(
        "is_delayed", when(col("shipping_delay_days") > 3, 1).otherwise(0)
    ).withColumn(
        "total_cost", col("quantity_ordered") * col("unit_price")
    ).withColumn(
        "processed_timestamp", current_timestamp()
    )
    
    summary_df = transformed_df.groupBy("supplier_id").agg(
        avg("shipping_delay_days").alias("avg_shipping_delay"),
        avg("unit_price").alias("avg_price")
    )
    
    return transformed_df, summary_df

if __name__ == "__main__":
    spark = create_spark_session()
    raw_data = [
        ("ORD-101", "PROD-A", "SUPP-X", 150, 25.50, 1),
        ("ORD-102", "PROD-B", "SUPP-Y", 80, 110.00, 6),
        ("ORD-103", "PROD-A", "SUPP-X", 200, 32.00, 0)
    ]
    df, summary = process_operational_data(spark, raw_data)
    print("=== Transformed Operational Data ===")
    df.show()
    print("=== Supplier Metric Summary ===")
    summary.show()
