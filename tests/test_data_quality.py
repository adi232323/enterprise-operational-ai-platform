import pytest
from pyspark.sql import SparkSession

@pytest.fixture(scope="module")
def spark():
    return SparkSession.builder.appName("DataQualityTesting").master("local[*]").getOrCreate()

def test_data_quality_no_null_keys(spark):
    data = [("ORD-101", "P1", "S1", 10, 15.0, 0), ("ORD-102", "P2", "S2", 20, 25.0, 2)]
    cols = ["order_id", "product_id", "supplier_id", "quantity_ordered", "unit_price", "shipping_delay_days"]
    df = spark.createDataFrame(data, schema=cols)
    
    null_count = df.filter(df["order_id"].isNull()).count()
    assert null_count == 0, "Data Quality Assertion Failed: Null Primary Keys Found!"

def test_unit_price_positive_values(spark):
    data = [("ORD-101", 25.0), ("ORD-102", -5.0)]
    df = spark.createDataFrame(data, schema=["order_id", "unit_price"])
    
    invalid_prices = df.filter(df["unit_price"] <= 0).count()
    assert invalid_prices == 1, "Data Quality Assertion Failed: Invalid unit prices detected!"
