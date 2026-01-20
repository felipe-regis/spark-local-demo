from pyspark.sql import SparkSession, functions as F


def main():
    spark = (
        SparkSession.builder
        .appName("hello-spark-screening")
        .master("local[*]")
        .getOrCreate()
    )

    # Reduce log noise for local runs
    spark.sparkContext.setLogLevel("ERROR")

    # Sample dataset
    data = [
        (1, "alpha"),
        (2, "beta"),
        (3, "gamma"),
    ]

    df = spark.createDataFrame(data, ["id", "name"])

    # Simple transformation (interview-friendly)
    df_transformed = (
        df
        .withColumn("name_upper", F.upper("name"))
        .withColumn("id_squared", F.col("id") * F.col("id"))
    )

    print("\n=== Original Data ===")
    df.show()

    print("\n=== Transformed Data ===")
    df_transformed.show()

    spark.stop()


if __name__ == "__main__":
    main()
# hello_spark.py