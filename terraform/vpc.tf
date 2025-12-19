resource "aws_vpc" "airflow_vpc" {
  cidr_block = "10.0.0.0/16"
}
