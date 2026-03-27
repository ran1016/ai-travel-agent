import requests
from config import AMAP_KEY

def search_hotels(city):
    url = "高德地图的POI搜索API"
    params = {
        "key": AMAP_KEY,
        "keywords": "酒店",
        "city": city,
        "offset": 10}
    response = requests.get(url, params=params)
    data = response.json()

    hotels = []

    for place in data["pois"]:

        hotel = {
            "name": place["name"],
            "address": place["address"],
            "location": place["location"]
        }

        hotels.append(hotel)

    return hotels


if __name__ == "__main__":

    city = input("输入城市: ")

    hotels = search_hotels(city)

    for h in hotels:
        print(h)