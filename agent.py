import dashscope
from dashscope import Generation

from config import DASHSCOPE_API_KEY
from tools.map_tool import get_route
from tools.weather_tool import get_weather
from tools.attraction_tool import get_attractions
from tools.food_tool import get_food
from tools.hotels import search_hotels
from tools.flights import search_flights
from tools.flights import search_flights, airport_map


dashscope.api_key = DASHSCOPE_API_KEY

def travel_agent(city_now,city, days, date):
    weather = get_weather(city)
    hotels = search_hotels(city)
    attractions = get_attractions(city)
    foods = get_food(city)
    # flights = flights_finder(city_now, city, date)
    route = get_route(hotels,attractions,city)
    departure_airport = airport_map.get(city_now)
    arrival_airport = airport_map.get(city)

    if departure_airport and arrival_airport:
        flights = search_flights(
            departure_airport,
            arrival_airport,
            date
        )
    else:
        flights = "未找到该城市对应的机场"

    print(flights)
    prompt = f"""
你是一名专业AI旅行规划师。

出发城市：{city_now}
旅行城市: {city}
旅行天数: {days}
出发日期: {date}

请注意：
- 天气信息必须在每日行程标题处显示，例如：
  "Day 1 (2026-03-07) 天气：晴 12-22℃ 推荐穿着：长袖/薄外套"
  "Day 2 (2026-03-07) 天气：晴 12-22℃ 推荐穿着：长袖/薄外套"
  (旅行几天就整理几天)
- 根据每天的最高温和天气给出穿衣建议。
- 每日行程应精确到时间段（上午、下午、晚上），包含景点、美食安排。
- 规划好出行路线，例如。
  从A到B，是选择地铁、步行、打车，根据距离，性价比选择。
- 包含注意事项、酒店住宿建议和美食推荐。
- 内容详细、有趣，像真实旅行攻略。

天气：
{weather}
{date}天气情况：

酒店推荐：
{hotels}

景点推荐：
{attractions}

美食推荐：
{foods}

路线规划:
{route}

航班信息：
{flights}

请生成完整旅行计划：
- 每日行程(精确到每个时间段)
- 穿衣建议
- 注意事项
- 美食推荐
- 酒店住宿

要求内容详细、有趣，像真实旅行攻略。
"""
    response = Generation.call(model="qwen-turbo", prompt=prompt)
    return response.output.text

# if __name__ == "__main__":
#     route = get_route("重庆北站", "洪崖洞", "重庆市")
#     print(route)
#     flights = search_flights(
#         "PVG",
#         "HND",
#         "2026-03-16"
#     )
#     print(flights)