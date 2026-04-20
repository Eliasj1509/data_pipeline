import requests

def get_api_key():
    return "63dc4c4b9bebdf4537e9ea8b60c291d3"

def get_api_url():
    return f"https://api.weatherstack.com/current?access_key={get_api_key()}&query=New York"

def fetch_data():
    print("Intentando obtener datos del API")
    try:
        response = requests.get(get_api_url())
        response.raise_for_status()
        # .json se trae todo el contenido; response solo muestra el status de la respuesta (código 200 en este caso)
        print("Respuesta del API recibida")
        return response.json()
    except requests.exceptions.RequestException as e:
        print("Error: ", e)
        raise

def obtener_datos_cache():
    return {'request': {'type': 'City', 'query': 'New York, United States of America', 'language': 'en', 'unit': 'm'}, 'location': {'name': 'New York', 'country': 'United States of America', 'region': 'New York', 'lat': '40.714', 'lon': '-74.006', 'timezone_id': 'America/New_York', 'localtime': '2026-04-05 00:35', 'localtime_epoch': 1775349300, 'utc_offset': '-4.0'}, 'current': {'observation_time': '04:35 AM', 'temperature': 6, 'weather_code': 143, 'weather_icons': ['https://cdn.worldweatheronline.com/images/wsymbols01_png_64/wsymbol_0006_mist.png'], 'weather_descriptions': ['Mist'], 'astro': {'sunrise': '06:33 AM', 'sunset': '07:25 PM', 'moonrise': '11:32 PM', 'moonset': '07:53 AM', 'moon_phase': 'Waning Gibbous', 'moon_illumination': 92}, 'air_quality': {'co': '303.85', 'no2': '16.95', 'o3': '59', 'so2': '3.75', 'pm2_5': '12.45', 'pm10': '14.85', 'us-epa-index': '1', 'gb-defra-index': '1'}, 'wind_speed': 25, 'wind_degree': 92, 'wind_dir': 'E', 'pressure': 1023, 'precip': 0.3, 'humidity': 93, 'cloudcover': 100, 'feelslike': 2, 'uv_index': 0, 'visibility': 6, 'is_day': 'no'}}


#print(obtener_datos_cache())