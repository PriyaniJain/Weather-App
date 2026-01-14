import requests

def get_coordinates(city_name):
    """Get latitude and longitude of a city using Nominatim (OpenStreetMap)"""
    url = f"https://nominatim.openstreetmap.org/search?city={city_name}&format=json"
    response = requests.get(url, headers={"User-Agent": "weather-app"})
    data = response.json()
    if data:
        lat = data[0]['lat']
        lon = data[0]['lon']
        return lat, lon
    else:
        return None, None

def get_weather(lat, lon):
    """Get current weather from Open-Meteo"""
    url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        return data.get("current_weather", None)
    else:
        return None

def main():
    city = input("Enter city name: ").strip()
    lat, lon = get_coordinates(city)

    if not lat or not lon:
        print("City not found. Please check the spelling.")
        return

    weather = get_weather(lat, lon)
    if weather:
        print(f"\nCurrent weather in {city.title()}:")
        print(f"Temperature: {weather['temperature']}°C")
        print(f"Windspeed: {weather['windspeed']} km/h")
        print(f"Wind direction: {weather['winddirection']}°")
    else:
        print("Weather data not available.")

if __name__ == "__main__":
    main()


