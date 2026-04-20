# from airflow import DAG
# from datetime import datetime, timedelta
# import sys
# from docker.types import Mount
# from airflow.providers.docker.operators.docker import DockerOperator


# def example_task():
#     print("Tarea de ejemplo")
#     return main()

# default_args = {
#     "description": "DAG orquestador para el clima (DBT)",
#     "start_date": datetime(2026, 4, 17),
#     # Llenar con ejecuciones previas
#     "catchup": False,
# }

# instancia_dag = DAG (
#     dag_id = "orquestador_api_clima_dbt",
#     default_args = default_args,
#     # Qué tan seguido se correrá
#     schedule=timedelta(minutes=5)
# )

# with instancia_dag:
#     # tarea1 = PythonOperator(
#     #     task_id = "ingestion_de_datos",
#     #     # Función a ejecutar
#     #     python_callable = example_task, 
#     # )

#     tarea2= DockerOperator(
#         task_id = "transformar_data",
#         image = "ghcr.io/dbt-labs/dbt-postgres:1.9.latest",
#         command = "run --project-dir dbt/mi_proyecto4",
#         working_dir = "/usr/app",
#         # Función a ejecutar
#         mounts = [
#             Mount(
#                 source ="/home/elias/Descargas/data_pipeline/api-request/dbt",
#                 target="/usr/app/",
#                 type="bind"
#             ),
#             Mount(
#                 source ="/home/elias/Descargas/data_pipeline/api-request/dbt",
#                 target="/usr/app/dbt",
#                 type="bind"
#             )
#         ],
#         network_mode = "api-request_mi-red",
#         docker_url = "unix://var/run/docker.sock",
#         auto_remove = "success"
#            )
