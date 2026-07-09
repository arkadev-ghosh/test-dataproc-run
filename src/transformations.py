from pyspark.sql import SparkSession

def test_transformation(spark: SparkSession):
    # Sample data
    data = [
        (1, "Alice", 25),
        (2, "Bob", 30),
        (3, "Charlie", 35),
        (4, "David", 40)
    ]

    # Create DataFrame
    df = spark.createDataFrame(data, ["id", "name", "age"])
    df.show()