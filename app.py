import streamlit as st
import pandas as pd
from agent import travel_agent
from utils.pdf_generator import create_pdf
from utils.email_sender import send_email
from tools.hotels import search_hotels
from tools.map_tool import get_route
from tools.weather_tool import get_weather
from tools.flights import search_flights, airport_map
import base64

# -----------------------------
# 页面配置（必须最先）
# -----------------------------
st.set_page_config(
    page_title="AI Travel Agent Pro",
    page_icon="🌏",
    layout="wide"
)

# -----------------------------
# 设置背景图
# -----------------------------
with open("E:/gh/a2.jpg", "rb") as img:
    b64_img = base64.b64encode(img.read()).decode()

st.markdown(
    f"""
    <style>

    .stApp {{
        background-image: linear-gradient(
            rgba(255,255,255,0.2),
            rgba(255,255,255,0.2)
        ),
        url("data:image/jpg;base64,{b64_img}");

        background-size: cover;
        background-position: center;
        background-attachment: fixed;
    }}

    .block-container {{
        background: rgba(255,255,255,0.80);
        padding: 2rem;
        border-radius: 18px;
    }}

    .title {{
        text-align:center;
        font-size:42px;
        font-weight:700;
        color:#1f4e79;
    }}

    .subtitle {{
        text-align:center;
        color:gray;
        margin-bottom:30px;
    }}

    .stButton>button {{
        background-color:#1f77b4;
        color:white;
        border-radius:10px;
        height:45px;
        width:100%;
        font-size:18px;
    }}

    </style>
    """,
    unsafe_allow_html=True
)

# -----------------------------
# 标题
# -----------------------------
st.markdown('<p class="title">🌏 AI Travel Agent Pro</p>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">AI智能旅行规划助手</p>', unsafe_allow_html=True)

# -----------------------------
# 用户输入
# -----------------------------
st.subheader("🧳 旅行信息")

col1, col2, col3 = st.columns(3)

with col1:
    origin = st.text_input("出发城市", "上海")

with col2:
    city = st.text_input("旅游城市", "重庆")

with col3:
    days = st.slider("旅行天数", 1, 10, 3)

col4, col5 = st.columns(2)

with col4:
    date = st.date_input("出发日期")

with col5:
    email = st.text_input("邮箱")

# -----------------------------
# 生成旅行计划
# -----------------------------
if st.button("🚀 生成AI旅行计划"):

    if origin and city:

        with st.spinner("AI正在规划你的旅行..."):

            plan = travel_agent(origin, city, days, date)
            st.session_state.plan = plan

        st.success("规划完成!")

        # -----------------------------
        # AI攻略
        # -----------------------------
        st.subheader("🗺 AI旅行攻略")
        st.markdown(plan)

        # -----------------------------
        # 航班 + 天气
        # -----------------------------
        col1, col2 = st.columns(2)

        with col1:

            st.subheader("✈ 推荐航班")

            dep = airport_map.get(origin)
            arr = airport_map.get(city)

            if dep and arr:

                flights = search_flights(dep, arr, str(date))

                st.text(flights)

            else:
                st.warning("未找到城市对应机场")

        with col2:

            st.subheader("🌤 当前天气")

            weather = get_weather(city)

            st.info(weather)

        # -----------------------------
        # 酒店 + 路线
        # -----------------------------
        col3, col4 = st.columns(2)

        with col3:

            st.subheader("🏨 推荐酒店")

            hotels = search_hotels(city)

            table_data = []

            for h in hotels:
                table_data.append({
                    "酒店名称": h["name"],
                    "地址": h["address"]
                })

            df = pd.DataFrame(table_data)

            st.dataframe(df, use_container_width=True)

        with col4:

            st.subheader("🚗 推荐路线")

            route = get_route(origin, city, city, "driving")

            st.metric("距离", f"{route['distance']:.1f} km")

            st.metric("时间", f"{int(route['duration'])} 分钟")

    else:

        st.warning("请输入城市信息")

# -----------------------------
# PDF发送
# -----------------------------
st.divider()

if st.button("📧 生成PDF并发送到邮箱"):

    if "plan" not in st.session_state:

        st.warning("请先生成旅行计划")

    else:

        pdf = create_pdf(st.session_state.plan)

        send_email(email, "AI旅行攻略", st.session_state.plan, pdf)

        st.success("旅行计划已发送到邮箱!")