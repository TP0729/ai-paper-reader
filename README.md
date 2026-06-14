# AI Paper Reader

## 项目简介

AI Paper Reader 是一个基于 Python、Ollama 和本地大语言模型 Qwen2.5 的 AI 论文阅读助手。

项目可以读取 PDF 文件内容，并调用本地大模型生成结构化分析结果，包括一句话总结、研究背景、核心内容和关键词。

## 功能

- 读取 PDF 文档
- 提取 PDF 文本内容
- 调用本地 Qwen2.5 模型
- 生成结构化论文分析结果

## 技术栈

- Python
- pdfplumber
- Ollama
- Qwen2.5

## 项目流程

```text
PDF文件
↓
Python读取PDF
↓
Prompt设计
↓
本地大模型Qwen
↓
生成结构化分析结果
```

## 运行方式

```bash
pip install pdfplumber ollama
python main.py
```

请将需要分析的 PDF 文件命名为：

```text
paper.pdf
```

并放在项目根目录下。

## 项目收获

- 学会使用 Python 读取 PDF 文件
- 理解 Prompt Engineering 的基本使用
- 学会调用本地大语言模型
- 理解 AI 应用开发的基本流程
