resource "aws_s3_bucket" "raw_bucket" {
  bucket = "airflow-raw-data-bucket"
}

resource "aws_s3_bucket" "iceberg_bucket" {
  bucket = "airflow-iceberg-warehouse"
}
