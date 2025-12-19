resource "aws_glue_job" "iceberg_job" {
  name     = "airflow-iceberg-glue-job"
  role_arn = aws_iam_role.ecs_task_execution.arn

  command {
    script_location = "s3://airflow-raw-data-bucket/glue/glue_iceberg_etl.py"
    python_version  = "3"
  }

  glue_version = "4.0"

  default_arguments = {
    "--datalake-formats" = "iceberg"
  }
}
