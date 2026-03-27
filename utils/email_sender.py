import smtplib
import os
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.application import MIMEApplication
from dotenv import load_dotenv

load_dotenv()

def send_email(receiver, subject, content, attachment_path=None):
    """
    receiver: 收件人邮箱
    subject: 邮件主题
    content: 邮件正文
    attachment_path: PDF或其他文件路径 (可选)
    """

    sender = os.getenv("EMAIL_ADDRESS")
    password = os.getenv("EMAIL_PASSWORD")

    # 创建多部分邮件对象
    msg = MIMEMultipart()
    msg["Subject"] = subject
    msg["From"] = sender
    msg["To"] = receiver

    # 添加正文
    msg.attach(MIMEText(content, "plain", "utf-8"))

    # 添加附件（如果有）
    if attachment_path:
        with open(attachment_path, "rb") as f:
            part = MIMEApplication(f.read())
            part.add_header("Content-Disposition", "attachment", filename=os.path.basename(attachment_path))
            msg.attach(part)

    # 发送邮件
    server = smtplib.SMTP_SSL("smtp.qq.com", 465)
    server.login(sender, password)
    server.sendmail(sender, receiver, msg.as_string())
    server.quit()
