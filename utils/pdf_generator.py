from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import uuid
import textwrap
import os

# Windows 系统字体路径，可根据实际调整
font_path = r"Windows 系统字体路径"
if not os.path.exists(font_path):
    raise FileNotFoundError(f"字体文件不存在: {font_path}")
pdfmetrics.registerFont(TTFont('SimSun', font_path))

def create_pdf(content, filename=None):
    """
    content: str，旅行计划文本
    filename: str，可选，自定义文件名
    返回生成的 PDF 文件路径
    """
    if not filename:
        filename = f"travel_plan_{uuid.uuid4().hex}.pdf"

    c = canvas.Canvas(filename)
    c.setFont('SimSun', 12)

    # 初始y坐标
    y = 800
    left_margin = 50
    max_width = 500  # 单行最大宽度，文字超过自动换行
    line_height = 20

    # 将每一段落按行拆分
    paragraphs = content.split("\n")
    for para in paragraphs:
        if not para.strip():
            y -= line_height  # 空行多一点间距
            continue
        # 用 textwrap 自动换行
        wrapped = textwrap.wrap(para, width=60)  # 每行约60字符，可调
        for line in wrapped:
            if y < 50:  # 跳页
                c.showPage()
                c.setFont('SimSun', 12)
                y = 800
            c.drawString(left_margin, y, line)
            y -= line_height

    c.save()
    return filename