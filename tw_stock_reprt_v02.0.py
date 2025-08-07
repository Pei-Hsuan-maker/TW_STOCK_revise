#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sat Aug  2 01:30:55 2025

@author: peihsuan
"""

# -*- coding: utf-8 -*-
"""
#Created on Thu Jul 31 23:18:58 2025

@author: peiwipip
"""


import os
from transformers import pipeline
from transformers import pipeline, AutoTokenizer, AutoModelForSeq2SeqLM

model_name = "IDEA-CCNL/Randeng-Pegasus-238M-Summary-Chinese"
model = AutoModelForSeq2SeqLM.from_pretrained(model_name, trust_remote_code=True)
tokenizer = AutoTokenizer.from_pretrained(model_name, trust_remote_code=True)

summarizer = pipeline("summarization", model=model, tokenizer=tokenizer)

# 替換成你生成的報告內容
text = """
華城今日上漲 3%，受惠於電網政策利多，外資持續買超，成交量明顯放大。法人預估，下半年接單動能仍將延續。
"""

summary = summarizer(text, max_length=60, min_length=10, do_sample=False)

print("📉 原文：", text.strip())
print("✂️ 摘要：", summary[0]['summary_text'].strip())

from transformers import pipeline

def generate_summary(text):
    result = summarizer(text, max_length=60, min_length=10, do_sample=False)
    return result[0]['summary_text'].strip()
print(summary[0]['summary_text'])

from fpdf import FPDF

def create_pdf(stock_name, summary_text, output_path="report.pdf"):
    pdf = FPDF()
    pdf.add_page()
    pdf.add_font('Noto', '', 'NotoSansTC-Regular.ttf', uni=True)  # 加這行
    pdf.set_font('Noto', '', 12)  

    pdf.cell(200, 10, txt=f"{stock_name} 每日摘要報告", ln=True, align='C')
    pdf.ln(10)

    pdf.multi_cell(0, 10, txt="AI 摘要：")
    pdf.multi_cell(0, 10, txt=summary_text)
    # TODO：可以再加入圖表圖片，使用 pdf.image("plot.png", x=10, y=60, w=180)
    pdf.output(output_path)

import smtplib 
from email.mime.multipart import MIMEMultipart
from email.mime.application import MIMEApplication

def send_email_with_pdf(subject, body, to_email, attachment_path):
    msg = MIMEMultipart()
    msg['Subject'] = subject
    msg['From'] = 'peiwind238@gmail.com'
    msg['To'] = to_email

    with open(attachment_path, 'rb') as f:
        attach = MIMEApplication(f.read(), _subtype='pdf')
        attach.add_header('Content-Disposition', 'attachment', filename='report.pdf')
        msg.attach(attach)

    server = smtplib.SMTP_SSL('smtp.gmail.com', 465)
    server.login("peiwind238@gmail.com", "ignxjabrfctgxmvf")
    server.send_message(msg)
    server.quit()

# 👉 執行流程
summary_text = generate_summary(text)
print("✅ 產出摘要成功：", summary_text)
create_pdf("華城", summary_text)

def run_report_pipeline(stock_name, text, email):
    summary = generate_summary(text)
    print("✅ 摘要：", summary)
    create_pdf(stock_name, summary)
    send_email_with_pdf(f"{stock_name} 摘要報告", "請見附件", email, "report.pdf")

run_report_pipeline("華城", text, "xxx@example.com")


