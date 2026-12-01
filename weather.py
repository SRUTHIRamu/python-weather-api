import requests


def get_weather(latitude, longitude):

    url = "https://api.open-meteo.com/v1/forecast"

    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": "temperature_2m,wind_speed_10m",
        "temperature_unit": "fahrenheit"
    }

    try:
        response = requests.get(url, params=params, timeout=10)

        response.raise_for_status()

        data = response.json()

        current_weather = data["current"]

        temperature = current_weather["temperature_2m"]
        wind_speed = current_weather["wind_speed_10m"]

        print("\nCurrent Weather Information")
        print("---------------------------")
        print(f"Temperature: {temperature} °F")
        print(f"Wind Speed: {wind_speed} km/h")

    except requests.exceptions.RequestException as error:
        print(f"API request failed: {error}")

    except (KeyError, TypeError, ValueError) as error:
        print(f"Unable to process weather information: {error}")


# Dallas, Texas
get_weather(32.7767, -96.7970)