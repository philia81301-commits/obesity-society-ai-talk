"""P13.1 3D 網格人體 → 旋轉一圈的 MP4 → 嵌入可編輯 PPTX 的 P13.1，進頁自動播放、循環（2026-12-02）

為什麼：build_pptx_editable.py 是逐頁截圖，P13.1 的 3D 在 PPTX 只剩靜止畫面；PowerPoint 不能跑 WebGL，
所以把 360° 旋轉逐格錄成影片嵌進去（作法同 Obesity-lecture slides/anim1129/tools 的 11/29 短動畫）。

用法（每次重匯 PPTX 之後跑一次；本機伺服器要開著，同 build_pptx_editable.py）：
    python embed_p13_video.py <匯出的 pptx> <輸出 pptx>
  - 輸出檔不能已存在（不覆蓋）；每次都重錄（約 2 分鐘），影片存 models/p13_1_rotate.mp4
  - 自動播放＋循環由本腳本直接寫 XML；PowerPoint 只用來唯讀檢查（win32com 動態連線；
    PowerShell 的 COM 在家用機會報 TYPE_E_CANTLOADLIBRARY）。不要讓 PowerPoint 存檔：會把嵌入字型換成完整版，多約 18 MB
  - 伺服器網址同 build_pptx_editable.py：環境變數 SLIDES_URL，預設 http://127.0.0.1:8770/slides/index.html

影片放在投影片最底層（背景圖之上、文字方塊之下），所以「3D 網格模型」標籤維持原生文字方塊。
"""
import os, sys, shutil, subprocess
sys.stdout.reconfigure(encoding='utf-8')
import imageio_ffmpeg
from playwright.sync_api import sync_playwright
from pptx import Presentation
from pptx.util import Emu
from pptx.oxml import parse_xml
from pptx.oxml.ns import nsdecls, qn

HERE = os.path.dirname(os.path.abspath(__file__))
URL = os.environ.get("SLIDES_URL", "http://127.0.0.1:8770/slides/index.html")
MP4 = os.path.join(HERE, "models", "p13_1_rotate.mp4")
POSTER = os.path.join(HERE, "models", "p13_1_rotate_poster.png")
FPS, SECONDS = 30, 24            # 24 秒轉一圈，與 HTML 自轉速度相近；首尾相接可無縫循環
NAME = "P13Video"


def record() -> dict:
    """逐格截 #p13-stage，回傳舞台在投影片上的相對位置（0–1）。"""
    ff = subprocess.Popen([imageio_ffmpeg.get_ffmpeg_exe(), "-y", "-loglevel", "error", "-f", "image2pipe",
                           "-framerate", str(FPS), "-c:v", "png", "-i", "-",
                           "-vf", "crop=trunc(iw/2)*2:trunc(ih/2)*2",
                           "-c:v", "libx264", "-profile:v", "high", "-pix_fmt", "yuv420p", "-crf", "18",
                           "-movflags", "+faststart", "-an", MP4], stdin=subprocess.PIPE)
    with sync_playwright() as pw:
        try:
            b = pw.chromium.launch(channel="chrome")
        except Exception:
            b = pw.chromium.launch()
        pg = b.new_page(viewport={"width": 1280, "height": 720}, device_scale_factor=2)
        pg.goto(URL, wait_until="load")
        pg.wait_for_function("typeof Reveal !== 'undefined' && Reveal.isReady()")
        pg.evaluate("document.fonts.ready")
        pg.evaluate("""() => {
            const secs = [...document.querySelectorAll('.slides > section')];
            Reveal.slide(secs.findIndex(s => s.contains(document.getElementById('p13-stage'))));
        }""")
        pg.wait_for_timeout(800)
        # 標籤與提示不進影片：標籤由 PPTX 原生文字方塊呈現，提示在 PPTX 不適用
        pg.add_style_tag(content=".stage3d .s3-tag, .stage3d .s3-hint { display:none !important; }")
        assert pg.evaluate("window.p13RenderAt && window.p13RenderAt(0)"), "3D 沒有起來（WebGL？）"
        # PPTX 底圖是整個 1280×720 視窗的截圖（含 Reveal 四周留白），所以位置以視窗為基準，不是 .slides
        box = pg.evaluate("""() => {
            const s = document.getElementById('p13-stage').getBoundingClientRect();
            return {x:s.left/innerWidth, y:s.top/innerHeight, w:s.width/innerWidth, h:s.height/innerHeight};
        }""")
        stage = pg.locator("#p13-stage")
        n = FPS * SECONDS
        for i in range(n):
            pg.evaluate(f"window.p13RenderAt({i * 360 / n})")
            png = stage.screenshot(type="png")
            if i == 0:
                open(POSTER, "wb").write(png)       # 封面格＝正面
            ff.stdin.write(png)
            if (i + 1) % 120 == 0:
                print(f"  錄製 {i + 1}/{n}")
        b.close()
    ff.stdin.close(); ff.wait()
    assert ff.returncode == 0, "ffmpeg 失敗"
    print(f"影片：{MP4}（{os.path.getsize(MP4) / 1e6:.1f} MB，{n} 格）")
    return box


def embed(src: str, dst: str, box: dict) -> int:
    shutil.copy2(src, dst)
    p = Presentation(dst)
    idx = next(i for i, s in enumerate(p.slides)
               if any(sh.has_text_frame and sh.text_frame.text.strip() == "3D 網格模型" for sh in s.shapes))
    s = p.slides[idx]
    assert not any(sh.name == NAME for sh in s.shapes), "這頁已經有影片"
    W, H = p.slide_width, p.slide_height
    mv = s.shapes.add_movie(MP4, Emu(int(box["x"] * W)), Emu(int(box["y"] * H)),
                            Emu(int(box["w"] * W)), Emu(int(box["h"] * H)),
                            poster_frame_image=POSTER, mime_type="video/mp4")
    mv.name = NAME
    tree = s.shapes._spTree
    tree.remove(mv._element)
    tree.insert(2, mv._element)                     # 最底層：nvGrpSpPr、grpSpPr 之後
    # 自動播放＋循環：直接寫 <p:timing>（XML 取自 PowerPoint 對同一影片設定後的存檔）。
    # 不用 PowerPoint 存檔——它會把嵌入字型從子集換成完整字型，檔案多約 18 MB。
    sld = s._element
    for old in sld.findall(qn("p:timing")):
        sld.remove(old)
    # 順序規定：cSld → clrMapOvr → transition → timing → extLst
    after = [sld.find(qn(t)) for t in ("p:cSld", "p:clrMapOvr", "p:transition")]
    pos = max(sld.index(e) for e in after if e is not None) + 1
    sld.insert(pos, parse_xml(TIMING.format(ns=nsdecls("p"), spid=mv.shape_id, dur=SECONDS * 1000)))
    p.save(dst)
    print(f"已嵌入第 {idx + 1} 張（shape id {mv.shape_id}），進頁自動播放、循環")
    return idx + 1


TIMING = ('<p:timing {ns}><p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot"><p:childTnLst>'
          '<p:seq concurrent="1" nextAc="seek"><p:cTn id="2" dur="indefinite" nodeType="mainSeq"><p:childTnLst>'
          '<p:par><p:cTn id="3" fill="hold"><p:stCondLst><p:cond delay="indefinite"/><p:cond evt="onBegin" delay="0"><p:tn val="2"/></p:cond></p:stCondLst><p:childTnLst>'
          '<p:par><p:cTn id="4" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>'
          '<p:par><p:cTn id="5" presetID="1" presetClass="mediacall" presetSubtype="0" fill="hold" nodeType="afterEffect"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>'
          '<p:cmd type="call" cmd="playFrom(0.0)"><p:cBhvr><p:cTn id="6" dur="{dur}" fill="hold"/><p:tgtEl><p:spTgt spid="{spid}"/></p:tgtEl></p:cBhvr></p:cmd>'
          '</p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn>'
          '<p:prevCondLst><p:cond evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:prevCondLst>'
          '<p:nextCondLst><p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst></p:seq>'
          '<p:video><p:cMediaNode vol="80000"><p:cTn id="7" repeatCount="indefinite" fill="hold" display="0"><p:stCondLst><p:cond delay="indefinite"/></p:stCondLst></p:cTn>'
          '<p:tgtEl><p:spTgt spid="{spid}"/></p:tgtEl></p:cMediaNode></p:video>'
          '</p:childTnLst></p:cTn></p:par></p:tnLst></p:timing>')


def check(dst: str, slide_no: int):
    """PowerPoint 唯讀開檔：讀影片長度與動畫設定、匯出該頁 PNG，不存檔。"""
    import win32com.client.dynamic as d
    app = d.Dispatch("PowerPoint.Application")
    pres = app.Presentations.Open(os.path.abspath(dst), True, False, False)    # 唯讀、不顯示視窗
    try:
        sl = pres.Slides.Item(slide_no)
        shp = next(sl.Shapes.Item(i) for i in range(1, sl.Shapes.Count + 1) if sl.Shapes.Item(i).Name == NAME)
        seq = sl.TimeLine.MainSequence
        ps = shp.AnimationSettings.PlaySettings
        print(f"PowerPoint 檢查：影片 {shp.MediaFormat.Length} ms、動畫 {seq.Count} 個"
              f"（觸發 {seq.Item(1).Timing.TriggerType}）、循環 {ps.LoopUntilStopped}")
        sl.Export(os.path.join(HERE, "models", "p13_1_pptx_check.png"), "PNG", 1600, 900)
    finally:
        pres.Close()
        if app.Presentations.Count == 0:
            app.Quit()


if __name__ == "__main__":
    args = sys.argv[1:]
    if len(args) != 2:
        sys.exit(__doc__)
    src, dst = map(os.path.abspath, args)
    assert os.path.exists(src), src
    assert not os.path.exists(dst), f"輸出檔已存在，不覆蓋：{dst}"
    n = embed(src, dst, record())
    check(dst, n)
    print(f"完成：{dst}（{os.path.getsize(dst) / 1e6:.1f} MB）")
