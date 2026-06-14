import pdfplumber
import ollama


pdf_path = "paper.pdf"
text = ""

with pdfplumber.open(pdf_path) as pdf:
    for page in pdf.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text + "\n"

prompt = f"""
请阅读下面内容，并完成：

1. 一句话总结
2. 研究背景
3. 核心内容
4. 关键词（5个）

内容如下：

{text[:3000]}
"""

response = ollama.chat(
    model="qwen2.5:0.5b",
    messages=[
        {
            "role": "user",
            "content": prompt
        }
    ]
)

print(response["message"]["content"])
