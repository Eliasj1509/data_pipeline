from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta
import sys
from docker.types import Mount
from airflow.providers.docker.operators.docker import DockerOperator

# Se ocupa para que reconozca la función
sys.path.append("/opt/airflow/api-request") 
from insert_data import main

def example_task():
    print("Tarea de ejemplo")
    return main()

default_args = {
    "description": "DAG orquestador para el clima con DBT",
    "start_date": datetime(2026, 4, 17),
    # Llenar con ejecuciones previas
    "catchup": False,
}

instancia_dag = DAG (
    dag_id = "orquestador_api_clima",
    default_args = default_args,
    # Qué tan seguido se correrá
    schedule=timedelta(minutes=1)
)

with instancia_dag:
    tarea1 = PythonOperator(
        task_id = "ingestion_de_datos",
        # Función a ejecutar
        python_callable = main, 
    )

    tarea2= DockerOperator(
    task_id = "transformar_data",
    image = "ghcr.io/dbt-labs/dbt-postgres:1.9.latest",
    command = "run --project-dir dbt/mi_proyecto4",
    working_dir = "/usr/app",
    # Función a ejecutar
    mounts = [
        Mount(
            source ="/home/elias/Descargas/data_pipeline/data_pipeline/api-request/dbt",
            target="/usr/app/",
            type="bind"
        ),
        Mount(
            source ="/home/elias/Descargas/data_pipeline/data_pipeline/api-request/dbt",
            target="/usr/app/dbt",
            type="bind"
        )
    ],
    network_mode = "api-request_mi-red",
    docker_url = "unix://var/run/docker.sock",
    auto_remove = "success"
    )
    # Ejecutar primero tarea 1 y luego tarea 2
    tarea1 >> tarea2
