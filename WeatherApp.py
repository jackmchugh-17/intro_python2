import requests

API_ROOT = "https://api.openweathermap.org/data/2.5/weather"
API_KEY = "47f8c30be87b0725136eb228041a84f5"


def temp_converter(kelvin):
    return kelvin - 273.15


def fetch_weather(city):
    url = f"{API_ROOT}?q={city.lower()}&appid={API_KEY}"
    response = requests.get(url)
    return response.json()


def weather_report():
    while True:
        try:
            city = ""
            while not city:
                city = input("Enter your city: \n")

            data = fetch_weather(city)

            if int(data.get("cod", 0)) != 200:
                raise ValueError(f"{city} not found.")

            temp_k = data["main"]["temp"]
            humidity = data["main"]["humidity"]
            temp_c = temp_converter(temp_k)

            print(
                f"The temperature in {city.title()} is {temp_c:.1f}°C"
                f" with a humidity of {humidity}%."
                )
        except requests.exceptions.ConnectionError:
            print("Couldn't connect to server! Check your connection.")

        except (KeyError, ValueError) as error:
            print(f"{error} Please try again. \n")


if __name__ == "__main__":
    while True:
        weather_report()
