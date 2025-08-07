import os
from datetime import datetime
import yfinance as yf
import pandas as pd

# 設定股票與期間
symbols = ["1519.TW", "2330.TW"]
days = 30

# 儲存歷史資料資料夾
today = datetime.today().date()
save_dir = "history_data"
os.makedirs(save_dir, exist_ok=True)
save_path = os.path.join(save_dir, f"{today}_stock_data.csv")

# 抓資料
dfs = []
for symbol in symbols:
    df = yf.download(symbol, period=f"{days}d", interval="1d", auto_adjust=True)
    if df.empty or "Close" not in df.columns:
        continue
    df = df[["Close"]].rename(columns={"Close": symbol})
    dfs.append(df)

if not dfs:
    print("⚠️ 無有效資料，結束任務")
    exit()

# 合併與標準化
merged_df = pd.concat(dfs, axis=1)
merged_df.index = pd.to_datetime(merged_df.index)
merged_df = merged_df.dropna()
normalized_df = merged_df / merged_df.iloc[0] * 100

# 改成長格式並存檔
normalized_df = normalized_df.reset_index()
long_df = normalized_df.melt(id_vars="Date", var_name="股票代號", value_name="價格")
long_df.rename(columns={"Date": "日期"}, inplace=True)
long_df.to_csv(save_path, index=False)

print(f"✅ 已儲存當日報表：{save_path}")
