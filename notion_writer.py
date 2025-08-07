from notion_client import Client
from datetime import datetime

# 初始化 Notion API
notion = Client(auth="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")

# 自動寫入函式
def write_to_notion(database_id, stock_code, date, raw_text, summary, change, volume):
    notion.pages.create(
        parent={"database_id": database_id},
        properties={
            "股票代號": {"title": [{"text": {"content": stock_code}}]},
            "日期": {"date": {"start": date}},
            "漲跌幅": {"number": change},
            "總成交量": {"number": volume},
            "摘要A": {"rich_text": [{"text": {"content": summary}}]},
            "原文": {"rich_text": [{"text": {"content": raw_text}}]}
        }
    )
    print("✅ 已成功寫入 Notion！")
