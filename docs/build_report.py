# -*- coding: utf-8 -*-
"""Konversi laporan Markdown menjadi HTML dan PDF."""
import os
import markdown
from xhtml2pdf import pisa

BASE = os.path.dirname(os.path.abspath(__file__))
MD = os.path.join(BASE, "LAPORAN_UTS-MAD_22415007_AscjulNurHidayah.md")
HTML = os.path.join(BASE, "LAPORAN_UTS-MAD_22415007_AscjulNurHidayah.html")
PDF = os.path.join(BASE, "LAPORAN_UTS-MAD_22415007_AscjulNurHidayah.pdf")

with open(MD, "r", encoding="utf-8-sig") as f:
    text = f.read()

body = markdown.markdown(
    text,
    extensions=["tables", "fenced_code", "sane_lists"],
)

css = """
@page { size: A4; margin: 2cm 2cm 2cm 2.2cm; }
body { font-family: Helvetica, Arial, sans-serif; font-size: 10.5pt; line-height: 1.45; color: #222; }
h1 { font-size: 18pt; text-align: center; margin-bottom: 4pt; }
h2 { font-size: 14pt; margin-top: 14pt; border-bottom: 1px solid #ccc; padding-bottom: 2pt; }
h3 { font-size: 11.5pt; margin-top: 12pt; }
p { text-align: justify; }
code { font-family: Courier, monospace; font-size: 9pt; background: #f2f2f2; }
pre { font-family: Courier, monospace; font-size: 8.5pt; background: #f5f5f5;
      border: 1px solid #ddd; padding: 6pt; white-space: pre-wrap; }
table { border-collapse: collapse; width: 100%; margin: 6pt 0; font-size: 9pt; }
th, td { border: 1px solid #999; padding: 4pt; vertical-align: top; }
th { background: #e8eef7; }
blockquote { color: #555; border-left: 3px solid #999; padding-left: 8pt; }
"""

html = f"""<!DOCTYPE html>
<html lang="id"><head><meta charset="utf-8">
<title>Laporan UTS MAD - Ascjul Nur Hidayah</title>
<style>{css}</style></head>
<body>{body}</body></html>"""

with open(HTML, "w", encoding="utf-8") as f:
    f.write(html)

with open(PDF, "wb") as f:
    status = pisa.CreatePDF(html, dest=f, encoding="utf-8")

print("HTML:", HTML)
print("PDF :", PDF)
print("Error:", status.err)
