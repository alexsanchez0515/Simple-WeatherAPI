import requests


class WeatherAPI():
    def __init__(self, API_KEY):
        self.API_KEY = API_KEY
        self.BASE_URL = "https://api.openweathermap.org/data/2.5/weather?"
        self.GEO_URL = "http://api.openweathermap.org/geo/1.0/direct?"
        self.units = "imperial"

    def get_city(self):
        while True:
            city = input("Enter desired city name: ").lower().title().strip()
            if city.isalpha():
                return city
            else:
                print("City must be letters only and cannot be empty.")
                continue

    def get_geo_data(self, city):
        geo_url = self.GEO_URL + \
            f"q={city}&units=imperial&limit=1&appid={self.API_KEY}"
        geo_data = requests.get(geo_url).json()
        lat = geo_data[0]["lat"]
        lon = geo_data[0]["lon"]
        return lat, lon

    def get_city_weather(self, lat, lon):
        weather_url = self.BASE_URL + \
            f"lat={lat}&lon={lon}&appid={self.API_KEY}&units={self.units}"
        weather_data = requests.get(weather_url).json()
        return weather_data


if __name__ == "__main__":
    app = WeatherAPI(API_KEY="08dd3745996764c1d7878dc5861bbab4")
    city = app.get_city()
    (geo_lat, geo_lon) = app.get_geo_data(city=city)
    weather = app.get_city_weather(lat=geo_lat, lon=geo_lon)

    print(weather)
