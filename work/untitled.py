from pyspark.sql import SparkSession

spark_test = (
    SparkSession.builder
    .appName("FastFood-Test")
    .master("spark://spark-master:7077")
    .config("spark.driver.host", "jupyter")
    .config("spark.driver.bindAddress", "0.0.0.0")
    .config("spark.driver.port", "7001")
    .config("spark.blockManager.port", "7002")
    .config("spark.cores.max", "2")
    .getOrCreate()
)

print("Spark version :", spark_test.version)
print("Master :", spark_test.sparkContext.master)
print("Test :", spark_test.range(5).count())