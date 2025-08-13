import pandas as pd
import matplotlib.pyplot as plt
import matplotlib
import subprocess


matplotlib.use('Agg')
matplotlib.rcParams['font.family'] = 'AppleGothic'

# 模擬資料
data = {
    'date': pd.date_range(start='2025-08-01', periods=8),
    'sales': [1200, 1350, 1280, 1600, 1700, 1580, 1800, 1900],
    'clicks': [400, 420, 410, 500, 550, 530, 600, 580]
}
df = pd.DataFrame(data)

# ==========  1. 多圖疊加 ==========

# 假設你已經有這些資料
plt.figure(figsize=(10, 5))
x = df['date']
y1 = df['sales']
y2 = df['clicks']
plt.plot(df['date'], df['sales'], x, y1, color= 'blue', marker='o', label='銷貨額')
plt.plot(df['date'], df['clicks'], x, y2, color = 'orange', marker='s', label='點擊數', linestyle='--')

plt.title("銷貨額與點擊數變化")
plt.xlabel("日期")
plt.ylabel("數值")

# 加上每個點的數值標籤
for i, (xi, yi) in enumerate(zip(x, y1)):
    plt.text(xi, yi + 50, str(yi), ha='center', fontsize=9)

for i, (xi, yi) in enumerate(zip(x, y2)):
    plt.text(xi, yi + 50, str(yi), ha='center', fontsize=9, color='red')

plt.legend()
plt.grid(True)
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("/Users/peihsuan/Desktop/tw_stock/Airflow/chart_1519_1.png", dpi=300)
plt.close()
             
# ========== 🏷️ 2. 加註最高銷售點 ==========
plt.figure(figsize=(10, 5))
plt.plot(df['date'], df['sales'], label='銷售額', marker='o')
max_idx = df['sales'].idxmax()
max_date = df.loc[max_idx, 'date']
max_value = df.loc[max_idx, 'sales']
plt.annotate(f"最高銷貨: {max_value}", 
             xy=(max_date, max_value), 
             xytext=(max_date, max_value + 100), 
             arrowprops=dict(facecolor='red', shrink=0.05))
plt.title("標記最高銷貨額")
plt.xlabel("日期")
plt.ylabel("銷貨額")
plt.grid(True)
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("/Users/peihsuan/Desktop/tw_stock/Airflow/chart_1519_2.png", dpi=300)
plt.close()

# ========== 🔺 3. 動態色彩長條圖（漲=綠，跌=紅） ==========
plt.figure(figsize=(10, 5))
colors = ['green' if i > 0 else 'red' for i in df['sales'].diff().fillna(0)]
plt.bar(df['date'], df['sales'], color=colors)
plt.title("銷貨漲跌長條圖")
plt.xlabel("日期")
plt.ylabel("銷貨額")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("/Users/peihsuan/Desktop/tw_stock/Airflow/chart_1519_3.png", dpi=300)
plt.close()

# ========== 🔁 4. 雙軸圖：銷售 vs 點擊 ==========
fig, ax1 = plt.subplots(figsize=(10, 5))
ax1.set_xlabel('日期')
ax1.set_ylabel('銷貨額', color='blue')
ax1.plot(df['date'], df['sales'], color='blue', label='銷售額', marker='o')
ax1.tick_params(axis='y', labelcolor='blue')

ax2 = ax1.twinx()
ax2.set_ylabel('點擊數', color='orange')
ax2.plot(df['date'], df['clicks'], color='orange', label='點擊數', marker='s', linestyle='--')
ax2.tick_params(axis='y', labelcolor='orange')

plt.title("雙軸圖：銷貨 vs 點擊")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("/Users/peihsuan/Desktop/tw_stock/Airflow/chart_1519_4.png", dpi=300)
plt.close()

def generate_report():
    result = subprocess.run(
        ['/Users/peihsuan/airflow_env/bin/python', '/Users/peihsuan/Desktop/tw_stock/upper_grams.py'],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True
    )
    print("stdout:", result.stdout)
    print("stderr:", result.stderr)  # 看這行！！
    if result.returncode != 0:
        print("執行 upper_grams.py 發生錯誤！") 

    generate_report()