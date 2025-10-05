from airflow import DAG
from airflow.utils.task_group import TaskGroup
from airflow.operators.bash import BashOperator
from datetime import datetime

with DAG("chicago_etl", start_date=datetime(2025, 1, 1), schedule_interval="@daily") as dag:

    with TaskGroup("bronze_layer") as bronze_group:
        bronze_crimes = BashOperator(task_id="bronze_crimes", bash_command="spark-submit /opt/airflow/spark_jobs/bronze_crimes.py")
        bronze_arrests = BashOperator(task_id="bronze_arrests", bash_command="spark-submit /opt/airflow/spark_jobs/bronze_arrests.py")
        bronze_ucr = BashOperator(task_id="bronze_ucr", bash_command="spark-submit /opt/airflow/spark_jobs/bronze_ucr.py")

    with TaskGroup("silver_layer") as silver_group:
        silver_crimes = BashOperator(task_id="silver_crimes", bash_command="spark-submit --jars /opt/jdbc/postgresql.jar /opt/airflow/spark_jobs/silver_crimes.py")
        silver_arrests = BashOperator(task_id="silver_arrests", bash_command="spark-submit --jars /opt/jdbc/postgresql.jar /opt/airflow/spark_jobs/silver_arrests.py")
        silver_ucr = BashOperator(task_id="silver_ucr", bash_command="spark-submit --jars /opt/jdbc/postgresql.jar /opt/airflow/spark_jobs/silver_ucr_codes.py")

    # --- DBT (stage + gold) ---
    with TaskGroup("dbt_layer") as dbt_group:
        dbt_run_all = BashOperator(
            task_id="dbt_run_all",
            bash_command=(
                "cd /opt/airflow/dbt_crimes && "
                "dbt run --select tag:gold+ --profiles-dir /opt/airflow/dbt_profiles && "
                "dbt test --select tag:gold+ --profiles-dir /opt/airflow/dbt_profiles"
            )
        )

    bronze_crimes >> silver_crimes >> silver_ucr
    bronze_arrests >> silver_arrests
    bronze_ucr >> silver_ucr

    [silver_crimes, silver_arrests, silver_ucr] >> dbt_run_all