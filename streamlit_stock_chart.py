import streamlit as st
import yfinance as yf
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="多檔股票圖表分析", layout="wide")
st.title("📈 多檔股票互動圖表分析（含混跌箭頭與百分比）")

# 🧩 股票輸入
symbols = st.multiselect(
    "選擇要比較的股票代碼（例如 1519.TW, 2330.TW, 1609.TW）",
    ["1519.TW", "2330.TW", "0050.TW", "1609.TW"],
    default=["1519.TW", "2330.TW"]
)

# 🕒 選擇時間區間
days = st.slider("選擇區間（最近 N 天）", min_value=7, max_value=180, value=30)
use_normalized = st.radio("顯示價格類型", ["原始價格", "標準化（起始 = 100）"])

# 🛠 資料抓取與整合
price_dfs = []
for symbol in symbols:
    df = yf.download(symbol, period=f"{days}d", interval="1d", auto_adjust=True)
    if df.empty or "Close" not in df.columns:
        st.warning(f"⚠️ {symbol} 無法取得有效資料")
        continue
    df = df[["Close"]].rename(columns={"Close": symbol})
    price_dfs.append(df)
if not price_dfs:
    st.stop()

    # 合併收盤價
merged_df = pd.concat(price_dfs, axis=1)
merged_df.columns = merged_df.columns.get_level_values(-1)  # ✅ 拿掉多層欄位
merged_df.index = pd.to_datetime(merged_df.index)
merged_df = merged_df.dropna()  # 移除有缺值的行

    # 標準化（每一檔從100起跳）
normalized_df = merged_df / merged_df.iloc[0] * 100
normalized_df = normalized_df.reset_index()
# 🔍 檢查欄位，這一步保證 melt 不會出錯
st.write("✅ normalized_df 的欄位有：", normalized_df.columns.tolist())
time_col = normalized_df.columns[0]
# 自動取得第一欄的名稱（時間欄位）
    
    # Melt 轉長格式
long_df = normalized_df.melt(
    id_vars=time_col, 
    var_name="股票代碼", 
    value_name="標準化價格"
    ).rename(columns={time_col: "日期"})

    # 使用 Plotly 畫圖
    
fig = px.line(
    long_df,
    x="日期",
    y="標準化價格",
    color="股票代碼",
    title="多檔股票標準化走勢圖（起始=100)"
)

fig.update_layout(hovermode="x unified")
# 顯示圖表
st.plotly_chart(fig, use_container_width=True)
