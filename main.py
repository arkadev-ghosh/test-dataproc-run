from pyspark.sql import SparkSession


def main():
    # Create Spark session
    spark = (
        SparkSession.builder
        .appName("SparkEnvironmentTest")
        .getOrCreate()
    )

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


if __name__ == "__main__":
    main()
