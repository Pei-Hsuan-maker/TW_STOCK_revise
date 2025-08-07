# -*- coding: utf-8 -*-
"""
Created on Thu Jul 31 10:52:58 2025

@author: peiwi
"""

import yfinance as yf
import matplotlib.pyplot as plt
import io
import base64
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.image import MIMEImage
from email.mime.text import MIMEText
from datetime import datetime

# 設定股票與 Email 資訊
ticker = "1519.TW"
recipient_email = "Peiwind238@gmail.com"
sender_email = "peiwind238@gmail.com"  # ⬅️ 這裡填你的 Gmail
app_password = "ignxjabrfctgxmvf"           # ⬅️ 這裡填你從 Google 拿到的 16 碼 App 密碼

# 取得股價資料
stock = yf.Ticker(ticker)
df = stock.history(period="7d")

if df.empty:
    print(f"{ticker} 無法取得資料")
    exit()

# 取得最新價格
last_price = df['Close'].iloc[-1]
date_str = datetime.now().strftime("%Y-%m-%d")

# 畫圖（折線圖）
plt.figure(figsize=(8, 4))
plt.plot(df.index, df["Close"], marker='o', linestyle='-')
plt.title(f"{ticker} 近 7 日股價（{date_str}）")
plt.xlabel("日期")
plt.ylabel("收盤價")
plt.grid(True)

# 圖片轉為 base64
img = io.BytesIO()
plt.tight_layout()
plt.savefig(img, format='png')
img.seek(0)
plt.close()

# 建立 Email
msg = MIMEMultipart()
msg["Subject"] = f"{ticker} 股價報告 - {date_str}"
msg["From"] = sender_email
msg["To"] = recipient_email

text = f"""您好，

您訂閱的股票【{ticker}】在 {date_str} 的最新收盤價為：{last_price:.2f} 元

附上近七日走勢圖如下。
"""
msg.attach(MIMEText(text, "plain"))

# 附加圖片
image = MIMEImage(img.read(), name=f"{ticker}_chart.png")
msg.attach(image)

# 寄出 Email
with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
    server.login(sender_email, app_password)
    server.send_message(msg)

print(f"✅ 已成功寄出 {ticker} 報表到 {recipient_email}")
