from pyspark.sql import SparkSession
from pyspark.sql.types import *

PACKAGES = ",".join([
    "org.apache.hadoop:hadoop-aws:3.3.4",
    "com.amazonaws:aws-java-sdk-bundle:1.12.262",
    "org.apache.spark:spark-sql-kafka-0-10_2.12:3.5.3",
    "io.delta:delta-spark_2.12:3.2.0",
    "graphframes:graphframes:0.8.3-spark3.5-s_2.12",
])

def get_spark(name):
    return (SparkSession.builder.appName(name)
        .master("spark://spark-master:7077")
        .config("spark.jars.packages", PACKAGES)
        .config("spark.jars.repositories", "https://repos.spark-packages.org")
        # réseau Docker : le driver est dans le conteneur "jupyter"
        .config("spark.driver.host", "jupyter")
        .config("spark.driver.bindAddress", "0.0.0.0")
        .config("spark.driver.port", "7001").config("spark.blockManager.port", "7002")
        # mémoire adaptée à 8 Go
        .config("spark.driver.memory", "1g").config("spark.executor.memory", "768m")
        .config("spark.cores.max", "2").config("spark.sql.shuffle.partitions", "4")
        # MinIO (S3A)
        .config("spark.hadoop.fs.s3a.endpoint", "http://minio:9000")
        .config("spark.hadoop.fs.s3a.access.key", "admin")
        .config("spark.hadoop.fs.s3a.secret.key", "miniowafae123")
        .config("spark.hadoop.fs.s3a.path.style.access", "true")
        .config("spark.hadoop.fs.s3a.impl", "org.apache.hadoop.fs.s3a.S3AFileSystem")
        .config("spark.hadoop.fs.s3a.connection.ssl.enabled", "false")
        # Delta Lake
        .config("spark.sql.extensions", "io.delta.sql.DeltaSparkSessionExtension")
        .config("spark.sql.catalog.spark_catalog", "org.apache.spark.sql.delta.catalog.DeltaCatalog")
        .getOrCreate())

order_schema = StructType([
    StructField("order_id", StringType()), StructField("restaurant_id", StringType()),
    StructField("customer_id", StringType()), StructField("city", StringType()),
    StructField("status", StringType()), StructField("amount_mad", DoubleType()),
    StructField("items_count", IntegerType()), StructField("distance_km", DoubleType()),
    StructField("courier_id", StringType()), StructField("event_time", TimestampType())])

rest_schema = StructType([
    StructField("restaurant_id", StringType()), StructField("name", StringType()),
    StructField("city", StringType()), StructField("category", StringType()),
    StructField("latitude", DoubleType()), StructField("longitude", DoubleType())])