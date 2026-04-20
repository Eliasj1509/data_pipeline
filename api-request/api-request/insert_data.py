import psycopg2
from api_request import obtener_datos_cache

def connect_to_database():
    print("Conectando a base de datos")
    try:
        connection = psycopg2.connect(
            host="base_datos",
            # Datos del compose.yaml
            port=5432,
            dbname="base_datos",
            user="db_usuario",
            password="db_contrasena"
        )
        return connection
    except psycopg2.Error as e:
        print("Error conectando a base de datos")
        raise

def create_table(connection):
    print("Creando tabla -si no existe-")
    try:
        cursor = connection.cursor()
        # Schema: es como una carpeta donde se guardan las tablas
        # Sirve para agrupar tablas según necesidad
        cursor.execute("""
            CREATE SCHEMA IF NOT EXISTS dev;
            CREATE TABLE IF NOT EXISTS dev.raw_weather_data(
            id SERIAL PRIMARY KEY,
            city TEXT,
            temperature FLOAT,
            wheater_descritions TEXT,
            wind_speed FLOAT,
            time TIMESTAMP,
            inserted_at TIMESTAMP DEFAULT NOW(),
            utc_offset TEXT
            );
        """)
        connection.commit()
        print("Tabla creada")
    except psycopg2.Error as e:
        print("Error: ", e)
        raise


def insert_data(connection, data):
   print("Insertando datos")
   try:
    cursor = connection.cursor()
    cursor.execute("""
        INSERT INTO dev.raw_weather_data (
            city,
            temperature,
            wheater_descritions,
            wind_speed,
            time,
            inserted_at,
            utc_offset
        ) VALUES (%s, %s, %s, %s, %s, NOW(), %s)
    """, (
        data["location"]["name"],
        data["current"]["temperature"],
        data["current"]["weather_descriptions"][0],
        data["current"]["wind_speed"],
        data["location"]["localtime"],
        data["location"]["utc_offset"]
    ))
    connection.commit()
    print("Tabla creada")
   except psycopg2.Error as e:
     print("Error: ",e )
     raise

def main():
    try:
        connection = connect_to_database()
        data = obtener_datos_cache()
        create_table(connection)
        insert_data(connection, data)
    except Exception as e:
        print("Error: ", e)
    finally:
        # Locals: retorna un diccionario con las variables de la función actual
        if "connection" in locals():
            connection.close()
            print("Conexión a la bd cerrada")

main()