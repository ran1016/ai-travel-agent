import requests
from config import AMAP_KEY


# =============================
# 地址解析（地址 → 经纬度）
# =============================
def geocode(address, city=None):

    url = "https://restapi.amap.com/v3/geocode/geo"

    params = {
        "key": AMAP_KEY,
        "address": address
    }

    if city:
        params["city"] = city

    try:
        res = requests.get(url, params=params, timeout=10)
        data = res.json()

        if data["status"] != "1":
            raise Exception(data)

        if not data["geocodes"]:
            raise Exception(f"无法解析地址 {address}")

        location = data["geocodes"][0]["location"]

        return location

    except Exception as e:
        raise Exception(f"地址解析失败: {str(e)}")


# =============================
# 解析路线步骤
# =============================
def parse_steps(steps):

    step_text = ""

    for i, step in enumerate(steps):

        instruction = step["instruction"]

        step_text += f"{i+1}. {instruction}\n"

    return step_text


# =============================
# 步行路线
# =============================
def walking_route(origin, destination):

    url = "https://restapi.amap.com/v3/direction/walking"

    params = {
        "key": AMAP_KEY,
        "origin": origin,
        "destination": destination
    }

    res = requests.get(url, params=params, timeout=10)
    data = res.json()

    if data["status"] != "1":
        raise Exception(f"高德API错误: {data}")

    if not data["route"]["paths"]:
        raise Exception("没有找到路线")

    path = data["route"]["paths"][0]

    distance = int(path["distance"]) / 1000
    duration = int(path["duration"]) / 60

    steps = parse_steps(path["steps"])

    return {
        "mode": "walking",
        "distance": distance,
        "duration": duration
    }


# =============================
# 驾车路线
# =============================
def driving_route(origin, destination):

    url = "https://restapi.amap.com/v3/direction/driving"

    params = {
        "key": AMAP_KEY,
        "origin": origin,
        "destination": destination
    }

    res = requests.get(url, params=params, timeout=10)
    data = res.json()

    if data["status"] != "1":
        raise Exception(data)

    path = data["route"]["paths"][0]

    distance = int(path["distance"]) / 1000
    duration = int(path["duration"]) / 60

    steps = parse_steps(path["steps"])

    return {
        "mode": "driving",
        "distance": distance,
        "duration": duration
    }


# =============================
# 公交路线
# =============================
def transit_route(origin, destination, city):

    url = "https://restapi.amap.com/v3/direction/transit/integrated"

    params = {
        "key": AMAP_KEY,
        "origin": origin,
        "destination": destination,
        "city": city
    }

    res = requests.get(url, params=params, timeout=10)
    data = res.json()

    if data["status"] != "1":
        raise Exception("公交路线规划失败")

    route = data["route"]["transits"][0]

    distance = int(route["distance"]) / 1000
    duration = int(route["duration"]) / 60

    step_text = ""

    for segment in route["segments"]:

        if segment["walking"]:
            for step in segment["walking"]["steps"]:
                step_text += f"🚶 {step['instruction']}\n"

        if segment["bus"]["buslines"]:
            bus = segment["bus"]["buslines"][0]

            step_text += f"🚌 乘坐 {bus['name']} {bus['departure_stop']['name']} → {bus['arrival_stop']['name']}\n"

    return {
        "mode": "transit",
        "distance": distance,
        "duration": duration
    }


# =============================
# 主路线规划函数
# =============================
def get_route(start, end, city, mode="auto"):

    origin = geocode(start, city)
    destination = geocode(end, city)

    if mode == "walking":
        return walking_route(origin, destination)

    elif mode == "driving":
        return driving_route(origin, destination)

    elif mode == "transit":
        return transit_route(origin, destination, city)

    elif mode == "auto":
        try:
            return walking_route(origin, destination)
        except:
            return driving_route(origin, destination)

# =============================
# Agent Tool接口
# =============================
def map_tool(start, end, city, mode="walking"):


    return get_route(start, end, city, mode)


# =============================
# 测试代码
# =============================
# if __name__ == "__main__":
#
#     result = get_route(
#         "重庆北站",
#         "洪崖洞",
#         "重庆市",
#         "transit"
#     )
#
#     print(result)