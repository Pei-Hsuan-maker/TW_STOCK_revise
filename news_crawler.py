#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sat Aug  2 15:52:49 2025

@author: peihsuan
"""

import requests
from bs4 import BeautifulSoup
from datetime import datetime

def fetch_udn_news(keyword="華城", limit=3):
    url = "https://money.udn.com/money/index"
    headers = {"User-Agent": "Mozilla/5.0"}
    res = requests.get(url, headers=headers)
    res.encoding = "utf-8"
    soup = BeautifulSoup(res.text, "html.parser")

    news = []
    for link_tag in soup.select("div.story__headline a"):
        title = link_tag.get_text(strip=True)
        link = link_tag.get("href")
        if not link.startswith("http"):
            link = "https://money.udn.com" + link
        if keyword in title:
            content = fetch_news_content_udn(link)
            news.append({"source": "聯合報", "title": title, "link": link, "content": content})
        if len(news) >= limit:
            break
    return news

def fetch_ltn_news(keyword="台積電", limit=3):
    url = "https://ec.ltn.com.tw/"
    headers = {"User-Agent": "Mozilla/5.0"}
    res = requests.get(url, headers=headers)
    res.encoding = "utf-8"
    soup = BeautifulSoup(res.text, "html.parser")

    news = []
    for link_tag in soup.select("div.whitecon a.tit"):
        title = link_tag.get_text(strip=True)
        link = link_tag.get("href")
        if not link.startswith("http"):
            link = "https:" + link
        if keyword in title:
            content = fetch_news_content_ltn(link)
            news.append({"source": "自由時報", "title": title, "link": link, "content": content})
        if len(news) >= limit:
            break
    return news

def fetch_ctee_news(keyword="台積電", limit=3):
    url = "https://www.ctee.com.tw/"
    headers = {"User-Agent": "Mozilla/5.0"}
    res = requests.get(url, headers=headers)
    res.encoding = "utf-8"
    soup = BeautifulSoup(res.text, "html.parser")

    news = []
    for link_tag in soup.select("div.item a"):
        title = link_tag.get("title", "").strip()
        link = link_tag.get("href")
        if not link or not title:
            continue
        if not link.startswith("http"):
            link = "https://www.ctee.com.tw" + link
        if keyword in title:
            content = fetch_news_content_ctee(link)
            news.append({"source": "工商時報", "title": title, "link": link, "content": content})
        if len(news) >= limit:
            break
    return news


# ========== 抓取各站全文 ==========

def fetch_news_content_udn(url):
    try:
        soup = BeautifulSoup(requests.get(url).text, "html.parser")
        content = "\n".join(p.get_text(strip=True) for p in soup.select("div.article-content__editor p"))
        return content
    except:
        return ""

def fetch_news_content_ltn(url):
    try:
        soup = BeautifulSoup(requests.get(url).text, "html.parser")
        content = "\n".join(p.get_text(strip=True) for p in soup.select("div.text p"))
        return content
    except:
        return ""

def fetch_news_content_ctee(url):
    try:
        soup = BeautifulSoup(requests.get(url).text, "html.parser")
        content = "\n".join(p.get_text(strip=True) for p in soup.select("div.article-body p"))
        return content
    except:
        return ""


# ========== 主程式測試 ==========
if __name__ == "__main__":
    keyword = "台積電"
    all_news = fetch_udn_news(keyword) + fetch_ltn_news(keyword) + fetch_ctee_news(keyword)

    for item in all_news:
        print(f"📌 來源：{item['source']}")
        print(f"📰 標題：{item['title']}")
        print(f"🔗 連結：{item['link']}")
        print(f"📄 內文前80字：{item['content'][:80]}...\n")
        
        
