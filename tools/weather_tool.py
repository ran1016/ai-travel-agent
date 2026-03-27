import requests
from config import HEFENG_API_KEY


class QWeatherAgent:
    """
    和风天气 Agent
    支持免费 API Key 查询实时天气 + 穿衣建议
    """

    def __init__(self):
        self.weather_url = 'https://n93wt2ur3d.re.qweatherapi.com/v7/weather/now?location=101040100' #location=101040100需要自行改动
        self.api_key = HEFENG_API_KEY

    def get_weather(self, city_name: str) -> str:
        """
        查询城市实时天气
        :param city_name: 城市名称，例如 '重庆'
        :return: str 查询结果
        """
        params = {
            "location": city_name,
            "key": self.api_key,
            "lang": "zh"
        }
        try:
            response = requests.get(self.weather_url, params=params, timeout=10)
            res = response.json()
            # 检查返回
            if "code" not in res:
                return f" 天气查询失败，返回内容: {res}"

            # 查询成功
            if res.get("code") == "200" and "now" in res:
                now = res["now"]
                temp = int(now['temp'])

                # 穿衣建议
                if temp >= 25:
                    clothes = "短袖 / 轻薄衣物"
                elif temp >= 18:
                    clothes = "长袖 / 薄外套"
                else:
                    clothes = "厚外套 / 毛衣"
                return (
                    f" 城市：{city_name}\n"
                    f" 温度：{temp}°C\n"
                    f" 天气：{now['text']}\n"
                    f" 风力：{now['windDir']} {now['windScale']}级\n"
                    f" 穿衣建议：{clothes}"
                )
            else:
                return f" 天气查询失败，错误码：{res.get('code')}，信息: {res.get('msg')}"
        except Exception as e:
            return f" 请求天气时发生错误: {e}"


# CLI 测试
if __name__ == "__main__":

    agent = QWeatherAgent()

    city = input("请输入城市（例如：重庆、北京、上海）: ").strip()

    print("\n查询中...\n")

    result = agent.get_weather(city)

    print(result)

def get_weather(city_name):
    agent = QWeatherAgent()
    return agent.get_weather(city_name)