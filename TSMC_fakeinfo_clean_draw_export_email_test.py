# 📘 TSMC 股價假資料：清潔與分析範例

import pandas as pd
import random
from faker import Faker
from datetime import timedelta, date
import matplotlib.pyplot as plt

# 初始化
fake = Faker()
start_date = date(2022, 1, 1)
data = []

# 📌 建立 10000 筆帶錯誤的假資料
for i in range(10000):
    d = start_date + timedelta(days=i % 365)
    if i % 200 == 0:
        o = None
        h = random.uniform(500, 600)
        l = random.uniform(500, 600)
        c = random.uniform(500, 600)
        v = random.randint(1000000, 5000000)
    elif i % 333 == 0:
        o = round(random.uniform(500, 600), 2)
        h = o - 5
        l = o + 10
        c = round(random.uniform(500, 600), 2)
        v = -10000
    else:
        o = round(random.uniform(500, 600), 2)
        h = o + round(random.uniform(0, 20), 2)
        l = o - round(random.uniform(0, 20), 2)
        c = round(random.uniform(l, h), 2)
        v = random.randint(1000000, 5000000)
    data.append([d, o, h, l, c, v])

df_dirty = pd.DataFrame(data, columns=["date", "open_price", "high_price", "low_price", "close_price", "volume"])

# ✅ Step 1: 移除缺值
step1 = df_dirty.dropna()

# ✅ Step 2: 移除成交量為負數
step2 = step1[step1["volume"] >= 0]

# ✅ Step 3: 價格邏輯過濾
step3 = step2[
    (step2["high_price"] >= step2["open_price"]) &
    (step2["low_price"] <= step2["open_price"])
]

df_cleaned = step3.reset_index(drop=True)

# ✅ Step 4: 加入欄位 daily_range, average_price
df_cleaned["daily_range"] = df_cleaned["high_price"] - df_cleaned["low_price"]
df_cleaned["average_price"] = (
    df_cleaned["high_price"] + df_cleaned["low_price"] + df_cleaned["close_price"]
) / 3

# ✅ Step 5: 找出價差最大的一天
max_range_row = df_cleaned[df_cleaned["daily_range"] == df_cleaned["daily_range"].max()]
print("價差最大的一天：")
print(max_range_row)

# ✅ Step 6: 成交量分群
from pandas.api.types import CategoricalDtype
vol_cat = CategoricalDtype(categories=["低", "中", "高"], ordered=True)
df_cleaned["volume_level"] = pd.qcut(df_cleaned["volume"], q=3, labels=["低", "中", "高"]).astype(vol_cat)
print(df_cleaned["volume_level"].value_counts())

# ✅ Step 7: 收盤價折線圖
plt.figure(figsize=(12, 5))
plt.plot(df_cleaned["date"], df_cleaned["close_price"], label="Close Price")
plt.title("台積電收盤價走勢圖")
plt.xlabel("Date")
plt.ylabel("Close Price")
plt.xticks(rotation=45)
plt.tight_layout()
plt.legend()
plt.show()

# ✅ Step 8: 成交量分佈圖
plt.figure(figsize=(10, 4))
plt.hist(df_cleaned["volume"], bins=30, color='skyblue')
plt.title("成交量分佈直方圖")
plt.xlabel("Volume")
plt.ylabel("筆數")
plt.tight_layout()
plt.show()

# ✅ Step 9: 匯出 CSV 與 Excel 與圖檔
df_cleaned.to_csv("tsmc_fake_cleaned.csv", index=False)
df_cleaned.to_excel("tsmc_fake_cleaned.xlsx", index=False)

# ✅ Step 10: 自動系統將 Excel 報表簽上 Email 發送
import smtplib
from email.message import EmailMessage

smtp_server = "smtp.gmail.com"
smtp_port = 587
sender = "peiwind238@gmail.com"
app_password = "ignxjabrfctgxmvf"
receiver = "peiwind238@gmail.com"

msg = EmailMessage()
msg["Subject"] = "TSMC 股價清潔報表"
msg["From"] = sender
msg["To"] = receiver
msg.set_content("您好\uff0c請查看附件中的股價清潔報表\u3002")

with open("tsmc_fake_cleaned.xlsx", "rb") as f:
    file_data = f.read()
    msg.add_attachment(
        file_data,
        maintype="application",
        subtype="vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        filename="tsmc_fake_cleaned.xlsx"
    )

with smtplib.SMTP(smtp_server, smtp_port) as server:
    server.starttls()
    server.login(sender, app_password)
    server.send_message(msg)

print("✅ 報表已自動發送至 peiwind238@gmail.com")
