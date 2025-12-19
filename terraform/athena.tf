resource "aws_athena_database" "demo_db" {
  name   = "demo_db"
  bucket = aws_s3_bucket.raw_bucket.bucket
}
