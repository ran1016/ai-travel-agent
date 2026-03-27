## 🎬 项目演示

👉 视频演示地址：
https://t.bilibili.com/1184372631044882436?share_source=pc_native

# 🌍 AI Travel Agent

一个基于大模型的智能旅行规划助手，支持多轮对话、实时数据查询、行程生成，并可一键导出 PDF 和发送到邮箱。

---

## 🚀 项目简介

本项目实现了一个 **AI 驱动的旅行规划 Agent**，能够根据用户需求自动生成完整旅行方案，并结合外部 API 提供真实数据支持。

相比传统推荐系统，本项目通过：

* Prompt Engineering（提示工程）
* Tool Calling（工具调用）
* RAG（检索增强生成）

实现了更加智能、可解释、个性化的旅行规划体验。

---

## ✨ 核心功能

### 🧠 智能行程生成

根据用户输入（城市 / 天数 / 预算 / 偏好）
自动生成完整旅行计划（每日安排）

### 🌐 实时数据接入（工具调用）

* ✈️ 航班 API（如 SerpAPI）
* 🏨 酒店推荐（高德地图 API）
* 🌤️ 天气查询
* 🗺️ 路线规划（地图 API）

### 📚 RAG（检索增强）

引入旅行知识库
提升推荐的真实性与丰富度

### 📄 PDF 导出

一键生成旅行计划 PDF

### 📧 邮件发送

将方案发送到指定邮箱

---

## 🏗️ 技术架构
```bash

用户输入
↓
Prompt Engineering
↓
大模型（LLM）
↓
Tool Calling（调用外部 API）
↓
RAG（知识增强）
↓
结果整合
↓
输出（文本 / PDF / 邮件）

```
---

## 🧰 技术栈

* **语言**：Python 3.6+
* **前端**：Streamlit
* **大模型**：OpenAI API / 其他 LLM
* **工具调用**：

  * 高德地图 API（酒店、地点）
  * 航班 API（如 SerpAPI）
* **数据处理**：Pandas
* **文档生成**：ReportLab / FPDF
* **邮件发送**：SMTP

---

## 📂 项目结构

```bash
ai-travel-agent/
├── app.py                     # 主入口（Streamlit）

├── agent/
│   └── travel_agent.py        # 核心 Agent 逻辑

├── tools/
│   ├── flights.py             # 航班查询
│   ├── hotels.py              # 酒店查询
│   ├── weather_tool.py        # 天气查询
│   └── map_tool.py            # 路线规划

├── utils/
│   ├── pdf_generator.py       # PDF 生成
│   └── email_sender.py        # 邮件发送

├── config.py                  # API Key 配置
└── README.md
```

---

## ⚙️ 安装与运行

### 1️⃣ 克隆项目

```bash
git clone https://github.com/your-username/ai-travel-agent.git
cd ai-travel-agent
```

---

### 2️⃣ 安装依赖

```bash
pip install -r requirements.txt
```

---

### 3️⃣ 配置 API Key

在 `config.py` 中填写：

```python
OPENAI_API_KEY = "你的key"
AMAP_KEY = "高德地图key"
SERPAPI_API_KEY = "航班key"
EMAIL_USER = "你的邮箱"
EMAIL_PASS = "邮箱授权码"
```

---

### 4️⃣ 启动项目

```bash
streamlit run app.py
```

---

## 📸 使用示例

用户输入：

```
我想去上海玩3天，预算3000，喜欢美食和风景
```

系统输出：

* 每日详细行程安排
* 酒店推荐
* 天气情况
* 路线规划
* 支持 PDF 导出 + 邮件发送

---

## 💡 项目亮点

* ✅ 基于 Agent 架构的系统设计
* ✅ 实现 Tool Calling（工具自动调用）
* ✅ 引入 RAG 提升生成质量
* ✅ 模块化设计（Agent / Tools / UI 解耦）
* ✅ 接入真实世界 API 数据
* ✅ 完整产品闭环（生成 → 导出 → 发送）

---

## ⚠️ 当前不足

* API 依赖较强（需联网）
* RAG 数据规模较小
* 多轮对话上下文优化空间较大

---

## 🔧 后续优化方向

* 引入向量数据库（FAISS / Milvus）
* 构建用户画像（长期记忆）
* 优化推荐算法（个性化排序）
* 接入更多 API（景点门票 / 美食评分）

---

## 🤝 贡献

欢迎提交 Issue 或 PR，一起完善项目！

---

## 📜 License

MIT License

---

## ⭐ 一句话总结

一个基于大模型 + RAG + Tool Calling 的智能旅行规划 Agent，支持实时数据查询、PDF导出与邮件发送。
