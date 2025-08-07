# -*- coding: utf-8 -*-
"""
Created on Thu Jul 31 23:18:50 2025
@author: peiwipip
"""

import os
from transformers import pipeline, AutoTokenizer, AutoModelForSeq2SeqLM

# ✅ 使用英文摘要模型（連線穩定）
model_name = "facebook/bart-large-cnn"
model = AutoModelForSeq2SeqLM.from_pretrained(model_name)
tokenizer = AutoTokenizer.from_pretrained(model_name)

summarizer = pipeline("summarization", model=model, tokenizer=tokenizer)

def generate_summary(text):
    try:
        result = summarizer(text, max_length=60, min_length=10, do_sample=False)
        return result[0]['summary_text'].strip()
    except Exception as e:
        print("⚠️ 摘要產生錯誤：", e)
        return "(摘要失敗)"

# ✅ 產生 PDF 報告
from fpdf import FPDF

def create_pdf(stock_name, summary_text, output_path="report.pdf"):
    pdf = FPDF()
    pdf.add_page()
    # ✅ 加入中文字型（請確保 TTF 檔存在）
    pdf.add_font("NotoSansTC-VariableFont_wght", "", "NotoSansTC-VariableFont_wght.ttf", uni=True)
    pdf.set_font("NotoSansTC-VariableFont_wght", "", 12)

    pdf.cell(200, 10, txt=f"{stock_name} 摘要報告", ln=True, align="C")
    pdf.ln(10)
    pdf.multi_cell(0, 10, txt=summary_text)
    
    # ✅ 如果有圖表圖像可加載
    if os.path.exists("plot.png"):
        pdf.image("plot.png", x=10, y=pdf.get_y()+10, w=180)
    
    pdf.output(output_path)
    print("📄PDF寫入完成。")

# ✅ Email 寄送功能
from email.mime.multipart import MIMEMultipart
from email.mime.application import MIMEApplication
from email.mime.text import MIMEText
import smtplib

def send_email_with_pdf(subject, body, to_email, attachment_path="report.pdf"):
    msg = MIMEMultipart()
    msg['Subject'] = subject
    msg['From'] = "peiwind238@gmail.com"
    msg['To'] = to_email

    msg.attach(MIMEText(body, 'plain'))

    with open(attachment_path, "rb") as f:
        attach = MIMEApplication(f.read(), _subtype="pdf")
        attach.add_header("Content-Disposition", "attachment", filename="report.pdf")
        msg.attach(attach)

    server = smtplib.SMTP_SSL("smtp.gmail.com", 465)
    server.login("peiwind238@gmail.com", "ignxjabrfctgxmvf")  # ✅ 請改成你的 Gmail 應用程式密碼
    server.send_message(msg)
    server.quit()
    print("📭郵件已寄出。")
    
# ✅ 主程式流程
def run_report_pipeline(stock_name, text, email):
    print("📄 正在產生摘要...")
    summary = generate_summary(text)
    print("✂️ 摘要結果：", summary)
    create_pdf(stock_name, summary)
    send_email_with_pdf(f"{stock_name} 摘要報告", "請見附件", email, "report.pdf")
    
# ✅ 測試執行
if __name__ == "__main__":
    stock_name = "華城"
    text = """
    華城今日上漲 3%，受惠於電網政策利多，外資持續買超，成交量明顯放大。法人預估，下半年接單動能仍將延續。
    """
    email = "peiwind238@gmail.com"  # ✅ 改成你的收件者 Email
    run_report_pipeline(stock_name, text, email)


