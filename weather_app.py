
import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENWEATHER_API_KEY")
BASE_URL = "https://api.openweathermap.org/data/2.5"


def get_weather(city):
    url = f"{BASE_URL}/weather"

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(url, params=params, timeout=15)

        if response.status_code == 401:
            print("Error: API key is invalid or not activated.")
            return

        if response.status_code == 404:
            print("Error: City not found. Check the spelling.")
            return

        if response.status_code == 429:
            print("Error: API request limit reached.")
            return

        response.raise_for_status()
        data = response.json()

        print("\n----- WEATHER REPORT -----")
        print("City:", data["name"])
        print("Country:", data["sys"]["country"])
        print("Temperature:", data["main"]["temp"], "°C")
        print("Feels Like:", data["main"]["feels_like"], "°C")
        print("Humidity:", data["main"]["humidity"], "%")
        print("Weather:", data["weather"][0]["description"])
        print("Wind Speed:", data["wind"]["speed"], "m/s")

        print("\n----- 5 DAY FORECAST -----")

        forecast_url = f"{BASE_URL}/forecast"
        forecast_response = requests.get(
            forecast_url,
            params=params,
            timeout=15
        )

        forecast_response.raise_for_status()
        forecast_data = forecast_response.json()

        for item in forecast_data["list"][:5]:
            print(
                item["dt_txt"],
                "-",
                item["main"]["temp"],
                "°C",
                "-",
                item["weather"][0]["description"]
            )

        print("--------------------------")

    except requests.exceptions.HTTPError as error:
        print("API Error:", error)

    except requests.exceptions.RequestException as error:
        print("Connection Error:", error)

    except (KeyError, ValueError):
        print("Error: Unable to read weather data.")


def main():
    print("WELCOME TO WEATHER APP")

    if not API_KEY:
        print("API key missing! Check your .env file.")
        return

    while True:
        city = input("\nEnter city name (or type exit): ").strip()

        if city.lower() == "exit":
            print("Thank you for using Weather App!")
            break

        if city:
            get_weather(city)


if __name__ == "__main__":
    main()
