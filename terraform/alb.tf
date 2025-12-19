resource "aws_lb" "airflow_alb" {
  name               = "airflow-alb"
  internal           = false
  load_balancer_type = "application"
  subnets            = []
}
