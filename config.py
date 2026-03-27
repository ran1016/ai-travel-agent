import os
from dotenv import load_dotenv

load_dotenv()

DASHSCOPE_API_KEY = os.getenv("DASHSCOPE_API_KEY")

HEFENG_API_KEY = os.getenv("HEFENG_API_KEY")   #和风天气
HEFENG_API_HOST = os.getenv("HEFENG_API_HOST")

AMAP_KEY = "你的高德地图api_key"  #高德