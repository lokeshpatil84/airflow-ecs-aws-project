resource "aws_db_instance" "airflow_db" {
  engine               = "postgres"
  instance_class       = "db.t3.micro"
  allocated_storage    = 20
  username             = "airflow"
  password             = "airflow123"
  skip_final_snapshot  = true
}
