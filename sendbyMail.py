import smtplib
import time
import socket
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
import os

# 从环境变量中获取敏感信息
username = os.getenv('QQ_EMAIL_USERNAME', '253514942@qq.com')
password = os.getenv('QQ_EMAIL_PASSWORD', 'tpfzerwwjizcbgdf')

# 发送地址和接收地址
send_mail = '253514942@qq.com'
receive_mail = 'lihan3@qq.com'

# 等待时间（分钟）
wait = 0

# 获取主机名和IP地址
hostname = socket.gethostname()
ip = socket.gethostbyname(hostname)
nt = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())
nt = str(nt)

# 等待时间设置
time.sleep(wait * 60)

def send_email(send_mail, receive_mail, subject, body):
    # 创建邮件对象
    msg = MIMEMultipart()
    msg['From'] = send_mail
    msg['To'] = receive_mail
    msg['Subject'] = subject

    # 添加邮件正文
    msg.attach(MIMEText(body, 'plain', 'utf-8'))

    # 发送邮件
    try:
        server = smtplib.SMTP('smtp.qq.com', 587)
        server.set_debuglevel(1)
        server.ehlo()
        server.starttls()
        server.login(username, password)
        server.sendmail(send_mail, receive_mail, msg.as_string())
        print("邮件发送成功")
    except smtplib.SMTPException as e:
        print(f"邮件发送失败: {e}")
    finally:
        server.quit()

# 邮件内容
subject = ip
body = f"{nt} 这是电脑连上的IP: {ip}"

# 发送邮件
send_email(send_mail, receive_mail, subject, body)