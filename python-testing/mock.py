import requests
#front end code relies on backend dependencies, so here to check it we get some
#fake data to check these dependencies! so we can check the front end!
def get_weather(city):
    response = requests.get(f"http://api.weather.com/v1/{city}")
    if response.status_code == 200:
        return response.json()
    else:
        raise ValueError("Could not fetch weather data")
