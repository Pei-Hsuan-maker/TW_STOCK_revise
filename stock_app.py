# -*- coding: utf-8 -*-
"""
Created on Thu Jul 31 00:16:58 2025

@author: peiwi
"""
import matplotlib.pyplot as plt
import io
import base64
from flask import Flask, render_template, request
import yfinance as yf

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    price = None
    ticker = ""
    error = None
    plot_url = None
    
    if request.method == 'POST':
        ticker = request.form['ticker']
        try:
            stock = yf.Ticker(ticker)
            df = stock.history(period="1mo")
            if df.empty:
                error = "找不到資料，請檢查股票代號是否正確"
            else:
                price = df['Close'].iloc[-1]
# 抓近 7 天資料
                hist_df = stock.history(period="1mo")

# 畫圖
                plt.figure(figsize=(8, 4))
                plt.plot(hist_df.index, hist_df['Close'], marker='o', linestyle='-')
                plt.title(f"{ticker} 近一月股價走勢")
                plt.xlabel("日期")
                plt.ylabel("收盤價")
                plt.grid(True)

# 存成 base64 圖片字串
                img = io.BytesIO()
                plt.tight_layout()
                plt.savefig(img, format='png')
                img.seek(0)
                plot_url = base64.b64encode(img.getvalue()).decode()

        except Exception as e:
            error = f"讀取失敗：{e}"
    return render_template('index.html', price=price, ticker=ticker, error=error, plot_url=plot_url)


if __name__ == '__main__':
    app.run(debug=True)

