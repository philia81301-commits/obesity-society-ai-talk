"""12/13 場講稿 DOCX：依 HTML 每頁 aside.notes 逐頁輸出（2026-12-10 入庫，格式比照 v18／v19 講稿）。

為什麼：v18／v19 的講稿腳本只留在 session scratchpad，刪頁後無法重產；改入庫，
內容一律從 slides/index.html 讀，HTML 是唯一母本。

用法：python build_notes_docx_1213.py <版本號，如 v20> <輸出.docx>
  - 頁序＝`.slides > section` 的 DOM 順序（與 PPTX 張次一致）
  - 頁標題取該頁第一個 h1／h2；講稿一行一段，沒有 aside.notes 的頁標「（本頁無講稿）」
  - 輸出檔不能已存在（不覆蓋）
"""
import os
import re
import sys

from bs4 import BeautifulSoup
from docx import Document
from docx.oxml.ns import qn
from docx.shared import Emu, Pt, RGBColor

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
FONT = "Microsoft JhengHei"
GREEN = RGBColor(0x1B, 0x43, 0x32)


def pages():
    html = open(os.path.join(HERE, "index.html"), encoding="utf-8").read()
    soup = BeautifulSoup(html, "html.parser")
    out = []
    for sec in soup.select(".slides > section"):
        h = sec.find(["h1", "h2"])
        title = re.sub(r"\s+", " ", h.get_text(" ", strip=True)) if h else ""
        title = re.sub(r"(?<=[^\x00-\x7f]) (?=[^\x00-\x7f])", "", title)  # 中文之間的 <br> 空白
        aside = sec.find("aside", class_="notes")
        paras = []
        if aside:
            for line in aside.get_text().splitlines():
                line = line.strip()
                if line:
                    paras.append(line)
        out.append((title, paras))
    return out


def run(p, text, size, bold=False, color=None):
    r = p.add_run(text)
    r.font.name = FONT
    r._element.get_or_add_rPr().get_or_add_rFonts().set(qn("w:eastAsia"), FONT)
    r.font.size = Pt(size)
    r.font.bold = bold
    if color is not None:
        r.font.color.rgb = color
    return r


def main(ver, dst):
    if os.path.exists(dst):
        sys.exit(f"輸出檔已存在，不覆蓋：{dst}")
    doc = Document()
    s = doc.sections[0]
    s.left_margin = s.right_margin = Emu(791845)
    s.top_margin = s.bottom_margin = Emu(720090)

    run(doc.add_paragraph(), "人工智慧在肥胖治療運用的新發展｜講稿", 18, bold=True)
    run(doc.add_paragraph(),
        f"2026 台灣肥胖醫學會學術研討會（2026/12/13）｜潘湘如 醫師｜對應 PPTX {ver}",
        11, color=RGBColor(0x59, 0x59, 0x59))

    ps = pages()
    with_notes = 0
    for i, (title, paras) in enumerate(ps, 1):
        h = doc.add_paragraph()
        h.paragraph_format.space_before = Pt(14)
        run(h, f"第 {i} 頁　{title}", 13, bold=True, color=GREEN)
        if not paras:
            run(doc.add_paragraph(), "（本頁無講稿）", 11, color=RGBColor(0x80, 0x80, 0x80))
            continue
        with_notes += 1
        for t in paras:
            p = doc.add_paragraph()
            p.paragraph_format.space_after = Pt(4)
            run(p, t, 12)
    doc.save(dst)
    print(f"已輸出：{dst}\n共 {len(ps)} 頁，其中 {with_notes} 頁有講稿")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
