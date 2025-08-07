import streamlit as st
import yfinance as yf
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="📈 股票分析系統", layout="wide")
st.title("📊 多檔股票走勢圖（原始 / 標準化 切換 + 漲跌排行榜）")

# 選擇股票與天數
symbols = st.multiselect(
    "請選擇股票代碼：",
    ["1519.TW", "2330.TW", "0050.TW", "1609.TW"],
    default=["1519.TW", "2330.TW"]
)

days = st.slider("查詢最近 N 天", min_value=7, max_value=180, value=30)
use_normalized = st.radio("顯示價格類型", ["原始價格", "標準化（起始 = 100）"])

# 資料抓取
dfs = []
for symbol in symbols:
    df = yf.download(symbol, period=f"{days}d", interval="1d", auto_adjust=True)
    if df.empty or "Close" not in df.columns:
        st.warning(f"⚠️ 無資料：{symbol}")
        continue
    df = df[["Close"]].rename(columns={"Close": symbol})
    dfs.append(df)

if not dfs:
    st.stop()

# 合併後處理
merged_df = pd.concat(dfs, axis=1)
merged_df.columns = merged_df.columns.get_level_values(-1)  # 移除 MultiIndex
merged_df.index = pd.to_datetime(merged_df.index)
merged_df = merged_df.dropna()

# 切換標準化
if use_normalized == "標準化（起始 = 100）":
    data_df = merged_df / merged_df.iloc[0] * 100
else:
    data_df = merged_df.copy()

# Reset index 並轉為長格式
data_df = data_df.reset_index()
time_col = data_df.columns[0]

long_df = data_df.melt(
    id_vars=time_col,
    var_name="股票代號",
    value_name="價格"
).rename(columns={time_col: "日期"})

# 畫圖
fig = px.line(
    long_df,
    x="日期",
    y="價格",
    color="股票代號",
    title=f"📈 股票趨勢圖（{use_normalized}）"
)
fig.update_layout(hovermode="x unified")
st.plotly_chart(fig, use_container_width=True)

# 漲跌幅排行榜
st.subheader("📊 漲跌幅排行榜")
last_row = merged_df.iloc[-1]
first_row = merged_df.iloc[0]
change_df = ((last_row - first_row) / first_row * 100).sort_values(ascending=False)
change_df = change_df.round(2).rename("漲跌幅 (%)").to_frame()
st.dataframe(change_df)

import io

# --- 匯出圖表為 PNG ---
st.subheader("📥 匯出資料")

export_png = st.button("📤 匯出圖表（PNG）")
if export_png:
    try:
        import plotly.io as pio
        buf = io.BytesIO()
        pio.write_image(fig, buf, format="png", engine="kaleido")
        st.download_button(
            label="下載圖表 PNG",
            data=buf,
            file_name="stock_trend_chart.png",
            mime="image/png"
        )
    except Exception as e:
        st.error(f"⚠️ 匯出圖表失敗：{e}")
        st.info("請先安裝套件：`pip install -U kaleido`")

# --- 匯出原始資料為 CSV ---
csv_data = long_df.to_csv(index=False).encode("utf-8")
st.download_button(
    label="📄 匯出查詢資料（CSV）",
    data=csv_data,
    file_name="stock_data.csv",
    mime="text/csv"
)