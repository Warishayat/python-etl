import os
import requests


def extract_data_from_Api():
    url = "https://api.open-meteo.com/v1/forecast"

    params = {
    "latitude": 33.6844,
    "longitude": 73.0479,
    "hourly": (
        "temperature_2m,relative_humidity_2m,"
        "wind_speed_10m"
    ),
    "timezone": "auto",
    "forecast_days": 1
}

    try:
        response = requests.get(url=url,params=params)
        data = response.json()
        return data
    except Exception as e:
        return e


if __name__ == "__main__":
   res = extract_data_from_Api()
   print(res)