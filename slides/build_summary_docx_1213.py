"""12/13 台灣肥胖醫學會場（63 頁版）一頁 A4 演講摘要 DOCX。

文章體（段落敘述，非逐頁條列）；字型與版面沿用 build_summary_docx.py（9/20 南區場）。

版面沿用 article/build_docx.py 的字型體例（中文新細明體、英文 Calibri），
但為了塞進一頁，左右邊界 1.9cm、上下 1.4／1.2cm、內文 10.5pt、行距 1.12–1.2。
段落標題色 #1B4332 與簡報 --accent 一致。

用法：python build_summary_docx.py [輸出路徑.docx]
內容有異動時直接改本檔的 CONTENT 區塊後重跑。
"""
import sys
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

CN_FONT = "新細明體"
EN_FONT = "Calibri"
ACCENT = RGBColor(0x1B, 0x43, 0x32)
GREY = RGBColor(0x55, 0x55, 0x55)
BODY = 12

DEFAULT_OUT = Path(
    r"C:\Users\office\OneDrive\文件\演講\2026演講\台灣肥胖醫學會1213"
    r"\台灣肥胖醫學會1213_AI在肥胖治療_一頁摘要_文章版_潘湘如_20261124.docx"
)

# ---------- 內容（依 12/13 場 63 頁版整理，2026-11-23） ----------

TITLE = "人工智慧在肥胖治療運用的新發展"
SUBTITLE = "演講摘要｜2026 年台灣肥胖醫學會學術研討會｜2026 年 12 月 13 日"
SPEAKER = "潘湘如 醫師｜高雄榮民總醫院 家庭醫學部"

LEAD = (
    "AI 已應用於各行各業，醫療領域也包含在內。肥胖是慢性疾病，需要長期的體重管理；"
    "現今的治療目標除了減輕體重，也須同時評估其他慢性疾病，治療強度因人而定。"
    "在醫療端，AI 可用來製作簡便、快速的評估工具；在病人端，可提供數位影音衛教，醫病雙方都能受益。"
    "個案的追蹤管理則可透過數位平台進行大數據分析，也有助於日後發展預測模型。"
)

SECTIONS = [
    (
        "AI 研究從預測風險走到輔助決策",
        [
            "早期研究多在驗證 AI 能否辨識肥胖風險，並發現體重相近的人，代謝風險可以相差很大。"
            "隨後穿戴裝置與數位行為介入累積了較完整的證據，能提高活動量，對體重的效果卻有限，"
            "可見監測必須與臨床照護結合。近兩年的焦點轉向 GLP-1 藥物，AI 開始用來預測副作用、"
            "判斷哪些病人最可能受益，讓有限的藥物與人力用在合適的人身上；體型掃描等新的量測方式也逐步成熟。"
            "國內外指引已開始提到 AI，但證據等級仍低，目前欠缺的是來自真實門診的實務經驗。",
        ],
    ),
    (
        "門診導入先從資料結構化做起",
        [
            "在門診導入 AI，最先要處理的是資料。看診時把問診內容結構化記錄，同一份資料就能同時用於病歷書寫、"
            "病人衛教與成效分析。在這個基礎上，以院內衛教資料與治療指引為知識庫的問答系統，"
            "可以回答病人常見的重複問題，並把敏感議題交回醫療人員；每月自動產出的門診成效報告，"
            "讓團隊能逐月檢視治療成果，統計結果也能轉化為病人看得懂的衛教素材。"
            "同樣的做法可以延伸到骨質疏鬆、肌少症等其他門診。借助 AI 協助開發，"
            "這類工具從構想到上線往往只需數天。",
        ],
    ),
    (
        "資訊安全要在工具設計階段就決定",
        [
            "工具愈好用，病人資料流動得愈頻繁，個資保護必須同步考量。病歷屬於法律特別保護的個人資料，"
            "AI 產生的建議也不能取代醫師的判斷與責任。近年攻擊者借助 AI，入侵與擴散的速度大幅加快，"
            "AI 工具本身也可能成為資料外洩的途徑。對門診自製的工具而言，較穩妥的做法是讓資料留在本機運算、"
            "不上傳到外部伺服器，從源頭減少外洩的機會，並在設計之初就把這項原則納入。",
        ],
    ),
    (
        "結語與展望",
        [
            "想在自己門診開始的醫療人員，可以從最耗時的例行工作著手，先做出簡單可用的版本，"
            "在實際門診中修正，再逐步擴充；資料結構的設計比功能更值得優先投入。"
            "未來結合 3D 實景重建的訓練場域，可讓學員在重現的病人生活環境中，練習找出影響體重的因素，"
            "為肥胖照護教育提供新的方式。",
        ],
    ),
]

FOOTNOTE = "各項文獻出處詳見簡報。"


# ---------- 排版工具 ----------

def set_run(run, *, size=BODY, bold=False, color=None):
    run.font.size = Pt(size)
    run.font.name = EN_FONT
    run.font.bold = bold
    if color is not None:
        run.font.color.rgb = color
    run._element.rPr.rFonts.set(qn("w:eastAsia"), CN_FONT)


def add_rich(p, text, *, size=BODY, color=None):
    """處理 **粗體**。"""
    parts = text.split("**")
    for i, part in enumerate(parts):
        if part:
            set_run(p.add_run(part), size=size, bold=(i % 2 == 1), color=color)


def para(doc, text="", *, size=BODY, align=None, before=0, after=3, line=1.15,
         color=None, bold=False):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.space_before = Pt(before)
    pf.space_after = Pt(after)
    pf.line_spacing = line
    if align is not None:
        p.alignment = align
    if text:
        if bold:
            set_run(p.add_run(text), size=size, bold=True, color=color)
        else:
            add_rich(p, text, size=size, color=color)
    return p


def bottom_border(p, color="1B4332", sz=8):
    pPr = p._p.get_or_add_pPr()
    pbdr = OxmlElement("w:pBdr")
    b = OxmlElement("w:bottom")
    b.set(qn("w:val"), "single")
    b.set(qn("w:sz"), str(sz))
    b.set(qn("w:space"), "1")
    b.set(qn("w:color"), color)
    pbdr.append(b)
    pPr.append(pbdr)


def heading(doc, text):
    p = para(doc, before=10, after=4, line=1.1)
    set_run(p.add_run(text), size=13, bold=True, color=ACCENT)
    p.paragraph_format.keep_with_next = True
    bottom_border(p, sz=6)
    return p


def bullet(doc, text):
    p = doc.add_paragraph(style="List Bullet")
    pf = p.paragraph_format
    pf.space_before = Pt(0)
    pf.space_after = Pt(2)
    pf.line_spacing = 1.12
    # 懸掛縮排：換行後對齊項目文字而非符號（覆寫 List Bullet 樣式的縮排＋補 tab stop）
    pf.left_indent = Cm(0.55)
    pf.first_line_indent = Cm(-0.55)
    pf.tab_stops.add_tab_stop(Cm(0.55))
    add_rich(p, text)
    return p


def body(doc, text, *, before=1):
    """文章內文：首行縮排兩字、左右對齊。"""
    p = para(doc, text, before=before, after=5, line=1.38,
             align=WD_ALIGN_PARAGRAPH.JUSTIFY)
    p.paragraph_format.first_line_indent = Pt(BODY * 2)
    return p


# ---------- 主流程 ----------

def build(dest: Path):
    doc = Document()
    st = doc.styles["Normal"]
    st.font.name = EN_FONT
    st.font.size = Pt(BODY)
    st.element.rPr.rFonts.set(qn("w:eastAsia"), CN_FONT)

    s = doc.sections[0]
    s.page_width, s.page_height = Cm(21.0), Cm(29.7)
    s.left_margin = s.right_margin = Cm(1.9)
    s.top_margin = Cm(1.4)
    s.bottom_margin = Cm(1.2)

    # 標題區
    p = para(doc, after=1, line=1.0, align=WD_ALIGN_PARAGRAPH.CENTER)
    set_run(p.add_run(TITLE), size=20, bold=True, color=ACCENT)
    para(doc, SUBTITLE, size=10, after=0, line=1.0, align=WD_ALIGN_PARAGRAPH.CENTER, color=GREY)
    p = para(doc, SPEAKER, size=10, after=4, line=1.0, align=WD_ALIGN_PARAGRAPH.CENTER, color=GREY)
    bottom_border(p, sz=12)

    # 導言
    body(doc, LEAD, before=8)

    for head, paras in SECTIONS:
        heading(doc, head)
        for t in paras:
            body(doc, t)

    para(doc, FOOTNOTE, size=9, before=2, after=0, line=1.1, color=GREY)

    dest.parent.mkdir(parents=True, exist_ok=True)
    doc.save(dest)
    print("saved:", dest)


if __name__ == "__main__":
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_OUT
    build(out)
