from serpapi import GoogleSearch
import os

SERPAPI_KEY = os.getenv("SERPAPI_API_KEY")

airport_map = {
    "上海": "PVG",
    "北京": "PEK",
    "广州": "CAN",
    "深圳": "SZX",
    "杭州": "HGH",
    "重庆": "CKG",
    "成都": "CTU",
    "西安": "XIY",
    "东京": "HND",
    "大阪": "KIX",
    "首尔": "ICN",
    "新加坡": "SIN",
    "曼谷": "BKK"
}

def search_flights(departure, arrival, date):

    params = {
        "engine": "google_flights",
        "departure_id": departure,
        "arrival_id": arrival,
        "outbound_date": date,
        "type": 2,
        "api_key": SERPAPI_KEY
    }

    try:
        search = GoogleSearch(params)
        results = search.get_dict()

        flights = results.get("best_flights") or results.get("other_flights") or []

        if not flights:
            return "未找到航班"

        output = []

        for flight in flights[:5]:

            info = flight["flights"][0]

            airline = info["airline"]
            flight_number = info["flight_number"]
            dep_time = info["departure_airport"]["time"]
            arr_time = info["arrival_airport"]["time"]
            duration = info["duration"]
            price = flight.get("price", "未知")

            output.append(
                f"{airline} {flight_number} | {dep_time} → {arr_time} | {duration}分钟 | ${price}"
            )

        return "\n".join(output)

    except Exception as e:
        return f"航班查询失败: {str(e)}"


if __name__ == "__main__":

    result = search_flights(
        "PVG",
        "HND",
        "2026-03-10"
    )

