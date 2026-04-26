import requests
from langchain.tools import tool

@tool
def get_weather(city: str) -> str:
    """
    Fetches current weather for a city using Open-Meteo API.
    Returns temperature, condition, humidity, wind speed.
    Input should be the name of a city.
    """
    try:
        geocode_url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1&language=en&format=json"
        geo_response = requests.get(geocode_url)
        geo_data = geo_response.json()
        
        if "results" not in geo_data or len(geo_data["results"]) == 0:
            return f"Error: City '{city}' not found."
            
        lat = geo_data["results"][0]["latitude"]
        lon = geo_data["results"][0]["longitude"]
        city_name = geo_data["results"][0]["name"]
        
        weather_url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current=temperature_2m,relative_humidity_2m,wind_speed_10m,weather_code"
        weather_response = requests.get(weather_url)
        weather_data = weather_response.json()
        
        current = weather_data["current"]
        temp = current["temperature_2m"]
        humidity = current["relative_humidity_2m"]
        wind_speed = current["wind_speed_10m"]
        weather_code = current["weather_code"]
        
        condition = "Clear" if weather_code <= 1 else "Cloudy" if weather_code <= 3 else "Rain/Showers" if weather_code <= 67 else "Snow/Other"
        
        return f"Weather in {city_name}:\nTemperature: {temp}°C\nCondition: {condition}\nHumidity: {humidity}%\nWind Speed: {wind_speed} km/h"
    except Exception as e:
        return f"Error fetching weather: {str(e)}"
