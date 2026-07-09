from pyspark.sql import SparkSession
from src.transformations import test_transformation

def main():
    # Create Spark session
    spark = (
        SparkSession.builder
        .appName("SparkEnvironmentTest")
        .getOrCreate()
    )

    test_transformation(spark=spark)

if __name__ == "__main__":
    main()
