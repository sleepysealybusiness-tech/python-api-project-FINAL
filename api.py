import requests

API_KEY = "b6c7db4141228c3e22a8cf60cc81c427"
CITY = "Bell,FL,US"

url = "https://api.openweathermap.org/data/2.5/weather"
params = {
    "q": CITY,
    "appid": API_KEY,
    "units": "metric"
}

try:
    response = requests.get(url,params=params, timeout=10)
    response.raise_for_status()
    data = response.json()
    
    city_name = data["name"]
    state = data["sys"].get("country", "US")
    temp = data["main"]["temp"]
    desc = data["weather"][0]["description"]

    print(f"Weather for {city_name}, Florida")
    print(f"Temperature: {temp}'C")
    print(f"Conditions: {desc}")

except requests.exceptions.HTTPError:
    print("Could not find Bell, Florida or the API Key is Invalid.")
except requests.exceptions.RequestException as e:
    print("Network Error.")
except (KeyError, IndexError):
    print("Unexpected Response.")