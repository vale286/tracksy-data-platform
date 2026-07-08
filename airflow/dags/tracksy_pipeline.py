from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.empty import EmptyOperator # type: ignore
from airflow.providers.postgres.operators.postgres import PostgresOperator # type: ignore # type: ignore

default_args = {
    'owner': 'Vallen',
    'start_date': datetime(2026, 7, 1),
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}

# 1. Transform
sql_transform_clean = """
CREATE TABLE IF NOT EXISTS fact_shipments AS SELECT * FROM staging_shipments LIMIT 0;

INSERT INTO fact_shipments
SELECT * FROM staging_shipments
WHERE status != 'string' 
  AND destination_city != 'string'
  AND timestamp::date = current_date;
"""

# 2. Load
sql_load_aggregate = """
CREATE TABLE IF NOT EXISTS daily_shipment_summary (
    summary_date DATE,
    destination_city VARCHAR(100),
    status VARCHAR(50),
    total_shipments INT
);

INSERT INTO daily_shipment_summary
SELECT 
    timestamp::date AS summary_date,
    destination_city,
    status,
    COUNT(shipment_id) AS total_shipments
FROM staging_shipments
WHERE status != 'string' AND destination_city != 'string'
  AND timestamp::date = current_date
GROUP BY 1, 2, 3;
"""

with DAG(
    'tracksy_etl_orchestration',
    default_args=default_args,
    description='ELT Pipeline: Membersihkan data staging dan membuat agregasi harian',
    schedule_interval='@daily',
    catchup=False,
) as dag:

    start_pipeline = EmptyOperator(task_id='start_pipeline')

    # Cleaning Data
    transform_clean_data = PostgresOperator(
        task_id='transform_clean_data',
        postgres_conn_id='tracksy_pg_conn', 
        sql=sql_transform_clean
    )

    # Execution
    load_to_data_warehouse = PostgresOperator(
        task_id='load_to_data_warehouse',
        postgres_conn_id='tracksy_pg_conn',
        sql=sql_load_aggregate
    )

    end_pipeline = EmptyOperator(task_id='end_pipeline')

    # Flow Pipeline
    start_pipeline >> transform_clean_data >> load_to_data_warehouse >> end_pipeline