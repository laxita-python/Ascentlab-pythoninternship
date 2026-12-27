import urllib.request
import urllib.parse
import json

WEATHER_CODES = {
    0: "Clear sky",
    1: "Mainly clear",
    2: "Partly cloudy",
    3: "Overcast",
    44: "Foggy sky",
    47: "Icy fog sky",
    50: "Light drizzle",
    54: "Moderate drizzle",
    55: "Heavy drizzle",
    58: "Light rainy day",
    60: "Moderate rainy day",
    63: "Heavy rainy day",
    65: "Light snow",
    68: "Moderate snow",
    75: "Heavy snow",
    80: "Rain showers",
    81: "Moderate rain showers",
    85: "Heavy rain showers",
    95: "Thunderstorm"
}


def get_weather(city_name):
    try:
        # Step 1: Find city coordinates
        city = urllib.parse.urlencode({
            "name": city_name,
            "count": 1
        })

        geo_url = (
            "https://geocoding-api.open-meteo.com/v1/search?"
            + city
        )

        with urllib.request.urlopen(geo_url, timeout=10) as response:
            geo_data = json.loads(response.read().decode())

        if not geo_data.get("results"):
            print("Sorry, city not found!")
            return

        place = geo_data["results"][0]

        lat = place["latitude"]
        lon = place["longitude"]
        name = place["name"]
        country = place.get("country", "")

        # Step 2: Get weather information
        params = urllib.parse.urlencode({
            "latitude": lat,
            "longitude": lon,
            "current": (
                "temperature_2m,apparent_temperature,"
                "relative_humidity_2m,weather_code,wind_speed_10m"
            )
        })

        weather_url = (
            "https://api.open-meteo.com/v1/forecast?"
            + params
        )

        with urllib.request.urlopen(weather_url, timeout=10) as response:
            weather_data = json.loads(response.read().decode())

        current = weather_data["current"]

        # Step 3: Display weather
        condition = WEATHER_CODES.get(
            current["weather_code"], "Unknown condition"
        )

        print("\n========== WEATHER REPORT ==========")
        print(f"City       : {name}, {country}")
        print(f"Condition  : {condition}")
        print(f"Temperature: {current['temperature_2m']}°C")
        print(f"Feels Like : {current['apparent_temperature']}°C")
        print(f"Humidity   : {current['relative_humidity_2m']}%")
        print(f"Wind Speed : {current['wind_speed_10m']} km/h")
        print("====================================")

    except Exception as error:
        print("Unable to get weather information.")
        print("Please check your internet connection.")
        print("Error:", error)


# Main program
print("Welcome to the Weather App!")

city = input("\nEnter your city name: ").strip()

if city:
    get_weather(city)
else:
    print("Please enter a valid city name.")
