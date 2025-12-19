from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .config("spark.sql.extensions",
            "org.apache.iceberg.spark.extensions.IcebergSparkSessionExtensions") \
    .config("spark.sql.catalog.glue_catalog",
            "org.apache.iceberg.spark.SparkCatalog") \
    .config("spark.sql.catalog.glue_catalog.catalog-impl",
            "org.apache.iceberg.aws.glue.GlueCatalog") \
    .config("spark.sql.catalog.glue_catalog.warehouse",
            "s3://airflow-iceberg-warehouse/") \
    .config("spark.sql.catalog.glue_catalog.io-impl",
            "org.apache.iceberg.aws.s3.S3FileIO") \
    .getOrCreate()

df = spark.read.option("header", "true") \
    .csv("s3://airflow-raw-data-bucket/raw/")

df.writeTo("glue_catalog.demo_db.sales_iceberg") \
  .using("iceberg") \
  .tableProperty("format-version", "2") \
  .createOrReplace()
