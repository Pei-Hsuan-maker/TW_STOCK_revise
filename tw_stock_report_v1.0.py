# -*- coding: utf-8 -*-
"""
Created on Thu Jul 31 14:05:35 2025

@author: peiwi
"""

import yfinance as yf
import mplfinance as mpf
import os
from datetime import datetime
import smtplib
import pandas as pd
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
from getpass import getpass

# ---- [使用者設定區] ----
ticker = input("請輸入股票代碼（例如 1519.TW）：")
receiver_email = input("請輸入收件人 Email（例如 you@gmail.com）：")
your_email = input("你的 Gmail 地址：")
your_app_password = getpass("請輸入 Gmail 應用程式密碼（不是登入密碼）：")

# ---- [報表資料準備區] ----
date_str = datetime.now().strftime("%Y-%m-%d")
output_dir = os.path.join(os.path.expanduser("~"), "Desktop", "tw_stock")
os.makedirs(output_dir, exist_ok=True)

stock = yf.Ticker(ticker)
df = stock.history(period='30d')
df = df[['Open', 'High', 'Low', 'Close', 'Volume']]
df.index = pd.to_datetime(df.index)
df.index.name = 'Date'

# ---- [產生 K 線圖] ----
img_path = os.path.join(output_dir, f"{ticker}_kline_{date_str}.png")
mpf.plot(df, type='candle', mav=(5,7), volume=True, style='charles',
         title=f"{ticker} K 線圖（{date_str}）",
         ylabel='價格', ylabel_lower='成交量',
         savefig=img_path)
print(f"✅ K 線圖已儲存：{img_path}")

# ---- [寄 Email] ----
msg = MIMEMultipart()
msg['From'] = your_email
msg['To'] = receiver_email
msg['Subject'] = f"{ticker} 股價報表（{date_str}）"

# 附加圖片
with open(img_path, "rb") as f:
    part = MIMEBase("application", "octet-stream")
    part.set_payload(f.read())
    encoders.encode_base64(part)
    part.add_header("Content-Disposition", f"attachment; filename={os.path.basename(img_path)}")
    msg.attach(part)

# 寄出
with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
    server.login(your_email, your_app_password)
    server.send_message(msg)

print(f"📩 已成功寄出圖表到：{receiver_email}")
