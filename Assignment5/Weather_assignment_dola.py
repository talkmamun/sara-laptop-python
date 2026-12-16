import requests
import json

# Weather API URL for Dhaka. format=j1 asks wttr.in for JSON.
API_URL = "https://wttr.in/Dhaka?format=j1"


def get_weather():
    try:
        # Send GET request to the Weather API
        response = requests.get(API_URL, timeout=15)

        # Check whether request was successful
        response.raise_for_status()

        # Convert JSON data into Python dictionary
        weather_data = response.json()

        # wttr.in returns a nearby neighborhood name (for example Ahybnagar)
        # even when the query is Dhaka. The coordinates are inside Dhaka.
        area = weather_data["nearest_area"][0]
        nearest_area = area["areaName"][0]["value"]
        country = area["country"][0]["value"]
        latitude = area["latitude"]
        longitude = area["longitude"]

        # Get current weather information
        current_weather = weather_data["current_condition"][0]

        temperature = current_weather["temp_C"]
        feels_like = current_weather["FeelsLikeC"]
        weather_description = current_weather["weatherDesc"][0]["value"]
        humidity = current_weather["humidity"]
        wind_speed = current_weather["windspeedKmph"]
        wind_direction = current_weather["winddir16Point"]

        # Display weather information
        print("\nWeather Information")
        print("-------------------")
        print(f"City: Dhaka, {country}")
        print(f"Nearest area: {nearest_area} ({latitude}, {longitude})")
        print(f"Temperature: {temperature}°C")
        print(f"Feels Like: {feels_like}°C")
        print(f"Weather: {weather_description}")
        print(f"Humidity: {humidity}%")
        print(f"Wind Speed: {wind_speed} km/h ({wind_direction})")

    except (KeyError, IndexError, TypeError, json.JSONDecodeError) as error:
        print("Could not read the weather data.")
        print("Error:", error)

    except requests.exceptions.RequestException as error:
        print("Could not connect to the Weather API.")
        print("Error:", error)


if __name__ == "__main__":
    get_weather()





