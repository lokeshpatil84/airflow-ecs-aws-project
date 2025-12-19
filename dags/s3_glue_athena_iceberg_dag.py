from airflow import DAG
from airflow.providers.amazon.aws.operators.s3 import S3CreateObjectOperator
from airflow.providers.amazon.aws.operators.glue import GlueJobOperator
from airflow.providers.amazon.aws.operators.athena import AthenaOperator
from datetime import datetime

with DAG(
    dag_id="s3_glue_athena_iceberg_pipeline",
    start_date=datetime(2025, 1, 1),
    schedule_interval="@daily",
    catchup=False
) as dag:

    upload_to_s3 = S3CreateObjectOperator(
        task_id="upload_raw_data",
        s3_bucket="airflow-raw-data-bucket",
        s3_key="raw/data.csv",
        data="id,name,amount\n1,A,100\n2,B,200",
        replace=True
    )

    run_glue = GlueJobOperator(
        task_id="run_glue_iceberg_job",
        job_name="airflow-iceberg-glue-job"
    )

    run_athena = AthenaOperator(
        task_id="query_iceberg_table",
        query="SELECT * FROM demo_db.sales_iceberg;",
        database="demo_db",
        output_location="s3://airflow-raw-data-bucket/athena/"
    )

    upload_to_s3 >> run_glue >> run_athena
