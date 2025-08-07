import requests
from bs4 import BeautifulSoup

def fetch_udn_news(keyword=None, limit=5):
    url = "https://money.udn.com/money/index"
    headers = {"User-Agent": "Mozilla/5.0"}
    res = requests.get(url, headers=headers)
    res.encoding = "utf-8"
    soup = BeautifulSoup(res.text, "html.parser")

    news = []
    tags = soup.select("div.story__content a")
    print(f"✅ UDN 抓到 {len(tags)} 則新聞")

    for tag in tags:
        title = tag.get_text(strip=True)
        link = tag.get("href")
        if not link:
            continue
        if not link.startswith("http"):
            link = "https://money.udn.com" + link

        # 關鍵字過濾
        if keyword and keyword not in title:
            continue

        news.append({
            "source": "聯合報",
            "title": title,
            "link": link
        })

        if len(news) >= limit:
            break

    return news
