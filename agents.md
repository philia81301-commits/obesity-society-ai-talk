# 肥胖醫學會 AI 主題演講（專案藍圖）

> 本檔為跨 Agent 通用的專案藍圖（AGENTS.md 開放標準）。任何 Agent 的每個 session 都應先讀本檔＋`handoff.md`。

## 專案簡介
為台灣肥胖醫學會 2026 南區學術研討會製作一場約 50 張投影片、40 分鐘的演講，講題「人工智慧在肥胖治療運用的新發展」。**架構為 v2（專業角度）**：以「發展脈絡（過去→現在）＋應用分類（診斷／管理／研究）」的學術回顧為主軸，講者自己已產出的 AI 專案（`agent-roadshow`、`osteoporosis-clinic`、`sarcopenia-clinic`）改列為第二段「現況實務」的案例佐證（機構視角，非個人敘事），最後一段是 AI 資訊安全與個資保護。最終同時產出 PPTX（供大會繳交存查，成品存 OneDrive／演講資料夾，不進 git）與離線可播的單一 HTML（現場播放，本 repo 管理原始碼）。

## 關鍵時程
- **演講日期：2026-09-20**（台灣肥胖醫學會 2026 南區學術研討會）——已完成
- **2026-12-13 台灣肥胖醫學會 AI 場**：沿用本簡報，2026-10-20 插入 3D 體型掃描＋NeRF 4 頁（P13.1–13.4）＋結語段兩部沉浸式作品啟發頁與訓練場域 2 頁（P50.05–50.2），全冊 58 頁；**2026-10-27 第Ⅲ段資安更新**：P43–45 舊反推案例換 2026 新內容（攻防時間差、PHP2Shell、AI 新破口）＋新增 P44.1 風險入口圖，**全冊 59 頁，PPTX v10 已匯**；場名／時長待使用者補
- **講題：人工智慧在肥胖治療運用的新發展**
- 講者：潘湘如 醫師｜高雄榮民總醫院家庭醫學部
- 格式：**40 分鐘是硬限制；張數可彈性調整**，以 50 張為基準（原假設 45-60 分鐘工作坊型，2026-08-14 使用者更新為此格式）
  - 2026-08-17 使用者確認：**投影片張數不必卡死 50**，內容需要就加、講不完就併。
    目前 **51 張**（新增 P27 門診實務）。加減頁時只要顧好總時長與段落配速即可。
- 投稿截止日：**2026-08-18（即當日）** —— 指的是**會訊醫學專論**的截止日，
  非演講投影片繳交日。2026-08-18 使用者告知，已於當日完成 DOCX 並存 OneDrive。

## 目標與路線圖
- [x] 階段一：RDQ 需求訪談確認、專案初始化
- [x] 階段二：整理演講參考資料（見 `reference/material-inventory.md`、`reference/ai-privacy-security-notes.md`）
- [x] 階段三：內容大綱（`content/outline-50slides.md`，v2.1，50張，減重生態系為主線／其餘門診工具為輔線）＋ 摘要 DOCX 已產出
- [x] 階段四：HTML 離線簡報製作 —— 50 頁骨架完成、視覺系統定案（板塊識別色＋SVG 圖標＋資料視覺化）、
      P19／P21／P24 手繪底圖定案、離線化完成並實測。
      2026-08-15 補：**P1 封面底圖與立體標題定案**、P4 卡片放大、**P9 改以國際指引收錄現況取代無出處數字**、
      **P20／P25／P28／P31 四張工具截圖已嵌入**。**剩餘內容補件見 handoff.md**
- [x] 階段五：PPTX 版本製作（存 OneDrive，不進 git）——2026-08-15 產出 v1，50 頁 16:9、25 MB。
      作法為 `slides/build_pptx.py`：Playwright 以 1280×720、2 倍解析度逐頁截圖，
      python-pptx 滿版貼圖並把每頁文字寫進備忘稿（保留可搜尋性）。
      **內容有異動就重跑一次**，成品覆蓋同一資料夾。
- [x] 階段六：臨床數據套用四條鐵律二次核對 —— **P25 性別編碼交叉驗證經使用者於 2026-08-15 決定略過**，
      本階段結案（其餘三條鐵律：n<10 未當亮點、藥物欄位未做分組統計、展示個案皆為現行工具截圖，均無適用問題）
- [x] 階段七：上台前定稿（2026-08-15 新增；**2026-09-08 結案**：P23 待補依使用者指示整塊移除、
      全簡報字級放大（base 42→46px，出處列固定 13px）、資料更新至 2026-08 月報＋維持期表單、
      PPTX v5 為現行繳交版，P6 於同日依原文 PMID 34335479 修正 n 值／圖例／引註）——**2026-08-16 完成四項**：
      PPTX 右下角頁碼（`build_pptx.py` 不再隱藏 `.slide-number`）、P9 政策段改寫、
      P22 改為整頁資訊呈現（滑桿移除）、P41 補入責任歸屬與醫療廣告界線。
      **2026-08-17（醫院電腦 X108521）再完成三項**：
      Firebase 已啟用（`live-config.js` 設定值已填，commit `99e2a7b`）、
      P9 依 ADA 官方 PDF 逐字掃描補入 §8.8a/§8.8b 的 A→E 落差、
      **新增 P27「門診實務」**（流程圖＋三張去識別化診間實拍，全篇由 50 頁變 51 頁）。
      **剩餘一項**：P23 敏感議題判定範圍（出處為 `減重門診AI管理.pptx` 第 9 張投影片備註，
      該檔在醫院電腦上仍未找到，需使用者自行定位或口述）
- [x] **階段八：肥胖醫學會會訊醫學專論（2026-08-18 新增並當日完成）**——
      任務為另投一篇會訊專論，體例照使用者前一篇〈體重管理的數位轉型〉（`.doc` 附件實測版面）。
      定稿 **12 頁、正文 4,198 字、4 圖 2 表、14 條引註、4 題自我評量附解析**。
      原始稿 `content/article-newsletter-2026.md`，排版程式 `article/build_docx.py`。
      DOCX 與 PDF 存 OneDrive 演講資料夾，**不進 git**（`.gitignore` 已擋 `*.docx`）。

- [x] **階段九：12/13 台灣肥胖醫學會 AI 場改版（2026-10-20 起）**——
      10-20 插入 3D 體型掃描＋NeRF、沉浸式作品、訓練場域、新封面（58 頁，PPTX v9）；
      10-27 第Ⅲ段資安更新：P43–45 換 2026 AI 資安新內容（數字全回 CrowdStrike／Google GTIG／IBM／Veracode 原始報告核對）、
      P44.1「風險入口在哪裡」（gpt-image-2 插圖＋原生圖說），59 頁，**PPTX v10 已匯 OneDrive `台灣肥胖醫學會1213\`**（v9 使用者已刪）。
      11-02 依商周專欄〈輝達為何突然當起「AI守門員」？〉查證後新增 P45.1（OpenAI 代理人逃出沙盒攻擊 Hugging Face）、
      P45.2（澳洲 Medicare 統計入口等醫療相關越權案，皆無病人個資外洩證據），**61 頁，PPTX v13 已匯 OneDrive `台灣肥胖醫學會1213`**。
      11-04 新增 P11.1（AI 運動場館的商業模式）、P11.2（AI 偵測運動的 PubMed 證據），**63 頁，PPTX v15 已匯 OneDrive `台灣肥胖醫學會1213`**。
      11-26 新文獻（AI-DPP JAMA 2025、減重手術 ML 統合分析、Liu 2026 回顧等）分配進第Ⅰ段與結語，新增 P6.1／P8.1，**65 頁**；
      文獻卡 `reference/refs-1213-ai-evidence-verified.md`，GLP-1 停藥另存 `refs-glp1-discontinuation-verified.md`（本場不用）。
      11-27 OpenEvidence 三段回答（使用者手動查詢）逐篇 PMID 核對，新增 P23.1（聊天機器人共病個案正確率）／P38.5（AI 草擬病人訊息的工作量），舊頁 37 處去 AI 腔，**67 頁**，仍只改 HTML 母本；同日 Q4–Q6（數位＋GLP-1、東亞族群 ML、AI 選藥）核對後補 P6.1／P11／P12，不增頁。
      11-20 去 AI 腔（HTML 53 處＋講稿 3 處）與卡片厚度底座 CSS，**只改 HTML 母本，PPTX 等 12/6 南港 AI 醫療科技展新資訊加入後再匯 v16**；P50 Verghese 引言與 Q&A「地圖／嚮導」句保留待定。
      12-02 P13.1 左圖改為可旋轉 3D 網格人體（Hunyuan3D-2 生成、three.js 0.147 UMD、`slides/models/`＋`slides/vendor/three/`），講稿改寫加 R² Q&A；
      **使用者指示提前匯出 PPTX v16**（67 頁、28.9 MB，OneDrive `台灣肥胖醫學會1213`）；同日 **v17** 在 P13.1 嵌入 24 秒旋轉影片（進頁自動播放＋循環，33.1 MB，`slides/embed_p13_video.py`），**為現行版**。12/6 後再改則匯 v18，匯完要再跑 `embed_p13_video.py`。
      12-07 南港 AI 醫療科技展（使用者手機版 Claude 做的 9 頁 artifact）濃縮成 **P11.3**（居家運動處方＋數位運動 RCT，PubMed 核對），講稿加「動作庫可自建」；**68 頁，PPTX v18＋講稿 DOCX 已匯 OneDrive `台灣肥胖醫學會1213`，v18 為現行版**。
      12-08 數發部王復中司長〈邁向可信任的數位健康生態系〉（GeneOnline 12/7 報導核對）濃縮成 **P47.1**（演講四點 × 減重門診對應表），**69 頁，PPTX v19＋講稿 DOCX 已匯，v19 為現行版**。
      12-10 依使用者判斷刪除 P10 Noom 頁（單一廠商 RCT、App 自填體重），P11 WW 改單欄，**68 頁，PPTX v20＋講稿 DOCX 已匯，v20 為現行版**；講稿改由 `slides/build_notes_docx_1213.py` 產生。

## 補充輪次（階段七結案後的逐頁校對）
- **2026-09-09（家用機）語句與版面校對輪**：全簡報去誇大／去口語（專業醫師口吻）、
  內部查證筆記全數移出畫面（改 HTML 註解備查）、承載內容的 13px 小字升級 quote-box／key-box、
  行末孤字逐頁檢測排除、P51 移除工具連結整頁重設計。**PPTX v6 尚未重匯**，詳見 handoff.md。
- **2026-09-09（醫院機 X108521）P51 底圖輪**：gpt-image-2 生成 P51 封底底圖（羅盤＋神經網路＋體重計＋下降曲線），
  duotone 重上色為 `--accent #1B4332` × `--bg-alt #F6F5F0` 後掛上（opacity 0.12）；
  pull 回家用機校對輪；`.claude/launch.json` port 8765→8770 避開他場簡報 server。
- **2026-09-10（醫院機 X108521）字級 16px 底線清查輪＋PPTX v6**：依記憶「簡報字級鐵則」全面清查，
  15 個註記類 class（sec-mark／ct-*／cb-foot／caveat／ss-key／shot figcaption／fs-cap／ph-era／
  qr-cap／live-*／cn-step／bar-fill）自 12.5–15.6px 統一改**固定 16px**（僅 `.cite` 13px 與頁尾屬例外）；
  全 51 頁實測佔高 ≤0.90（P25 曾 0.903，收 figcaption padding 後 0.897）、無新孤字、無缺字免重跑字型。
  **PPTX v6 已重匯**（51 頁、30.3 MB，存 OneDrive，v5 作廢）。
- **2026-09-15（醫院機 X108521）可編輯 PPTX v7**：使用者要「改動會呈現」的版本，新寫
  `slides/build_pptx_editable.py`＋`slides/pptx_fonts.py`：截圖前把文字設透明當**投影片背景**
  （`<p:bg>`，點不到、拖不動），文字依 DOM 量測逐段放成原生文字方塊（630 個），
  Noto Sans／Serif TC 子集切成靜態 Regular／Bold／Black 以 Windows `TTEmbedFont` 產 EOT **嵌進檔案**。
  v7 為 51 頁、26 MB，存 OneDrive 與 `F:\南區\`；v6（截圖版）仍保留當備援播放版。
- **2026-09-16（家用機 DESKTOP-LVSV9Q5）P12 出處補查＋改字＋可編輯 PPTX v8**：三個 subagent 平行補查
  P12 兩張數字卡與結論句（`reference/p12-glp1-ai-source-check-20260916.md`），依查證結果改字——
  左卡「基因風險分數（CTS-GRS）預測噁心風險」＋正式增刊引用（DDW 2025 Su2057、OR 5.0、p=0.0058）、
  右卡「TiP DecScore：處方與模型建議一致與否」＋全體 55.1% vs 47.4%、caveat 拿掉「僅」；
  `citation-verification.md` 主張 4／7 補註（含 57.9%/28.6% 誤讀更正）。同日另一 session 的 P8 修正
  （Warwick 450→JMIR 2025 n=412）一併入庫。**PPTX v8 已匯**（51 頁、26.6 MB，含 P8＋P12），
  `pptx_fonts.py` 改走 `TTEmbedFontFromFileA` 解決家用機系統同名字型衝突。

## ⚠️ 2026-08-16 重要事實修正（P9）

P9 原本斷言「**AI 至今未寫進任何一條肥胖治療建議條文**」，**此說法不成立**。
使用者提供的 `成人肥胖指引 2025〈科技與虛擬醫療在體重管理的運用〉`（**講者本人執筆**）
含 6 條 GRADE 建議，其中兩條直接針對 AI：AI 聊天機器人（2C）、臨床決策輔助系統 CDSS（2C），
另有醫療科技介入整體列 1A。骨鬆指引對照句（「肥胖領域還沒輪到」）也連帶失效。

P9 已改寫為**證據等級落差**論述（1A → 2C），並亮出講者的作者身分。
⚠️ **日後任何「AI 未被指引收錄」的表述都要先核對這份指引**，不要再犯。
來源檔：`C:\Users\phili\OneDrive\文件\obesity\docx\[終版]_成人肥胖指引2025_...docx`（42 篇附 DOI 文獻）。

## 待確認事項（不擋流程，先記錄）
- [x] ~~P22 改成什麼形式~~ 2026-08-16 定案：整頁靜態機制對照，滑桿移除
- [x] ~~簡報視覺風格~~ 版面／字型／色彩已定案（見下），**但BG底圖的具體圖案風格仍未定案**，見 handoff.md
- [x] ~~大綱 P29-31／P33-35「減重門診月報自動化＋遊戲」案例素材~~ 已定位並納入大綱（2026-08-14）
- [x] ~~2026新素材數字查證~~ 已完成，見 `reference/citation-verification.md`，結果已回填大綱
- [ ] 大綱裡標記「⚠️需查證」的 2026 新素材數字，製作前需回頭核實原始文獻

## HTML簡報設計定案（2026-08-14）
- 版面／字型／色彩：學術沉穩風，白底墨綠（`#1B4332`），標題用Noto Serif TC，內文Noto Sans TC，詳見 `slides/spec.yaml` 的 `design_system`
- 內容結構：`slides/spec.yaml`（50張，已過 `validate_spec.py`）——Ⅱ現況實務段以減重門診工具為主線（評估表單雙軌蒐集→AI管理系統RAG→月度分析自動化＋遊戲），骨鬆／肌少症／HP-clinic／pneumonia-clinic為輔線
- BG／ICON分布：BG 15頁（每個板塊開篇＋Ⅱ段每個子案例開篇）、ICON 5頁，皆已超出skill建議值但為使用者明確要求
- **BG底圖風格尚未定案**：已試4版皆被否決，詳見 handoff.md「下一步」

## 資料夾結構
```
obesity-society-ai-talk/
├── agents.md
├── handoff.md
├── .gitignore
├── rdq/
│   └── RDQ-spec-obesity-society-ai-talk-20260814.md   需求規格卡（revisions:4）
├── index.html                        ★觀眾填答頁（手機版，GitHub Pages 發布，P2 的 QR 指向這裡）
├── reference/
│   ├── material-inventory.md          舊簡報＋自製專案素材盤點（含減重評估表單／醫師輸入工具位置）
│   ├── ai-privacy-security-notes.md   AI醫療隱私個資講義筆記
│   ├── citation-verification.md       2026新素材數字查證報告
│   ├── guideline-ai-scan-20260815.md  ★ADA 2026與國際肥胖學會「AI收錄現況」掃描（P9 的出處依據）
│   ├── osteoporosis-guideline-scan-20260815.md  ★骨鬆工具判定邏輯的指引溯源（P31 標註依據）
│   ├── firebase-setup.md              ★現場互動的建置步驟＋Firestore 安全性規則全文
│   ├── north-talk-20260524-digest.md  ★北區場（2026-05-24）56 頁逐頁摘要＋數字可信度分級
│   │                                    ＋附錄：同資料夾第二份簡報（TFDA 法規／2026-05 生成式 AI 指引）
│   ├── legal-citations-20260816.md    ★醫師法／醫療法條號查證（P41 引註依據，含查不到的部分）
│   ├── ada-sec8-digital-scan-20260817.md  ★ADA 2026 Sec8 官方 PDF 逐字掃描（P9 的 A→E 落差依據）
│   ├── clinic-photo-redaction-20260817.md ★門診實拍去識別化紀錄（換照片前必讀）
│   ├── p12-glp1-ai-source-check-20260916.md ★P12 兩張數字卡＋結論句的出處補查（改字總表、Q&A 備忘、
│   │                                        OR/p 解讀、同行反駁 8 條、建議講稿）
│   ├── huang-ai-guardian-source-check-20261102.md ★商周專欄（黃仁勳／AI 守門員）查證＋P45.1／P45.2 一手來源
│   ├── ai-sports-vision-source-check-20261104.md ★P11.1／P11.2 查證（AI 運動場館、PubMed 檢索範圍與限制）
│   ├── refs-1213-ai-evidence-verified.md  ★12/13 場 AI 新文獻卡（P6.1／P8.1 等出處，含原摘要 10 處更正）
│   └── refs-glp1-discontinuation-verified.md  GLP-1 停藥後體重回升文獻卡（備用，12/13 場不用）
├── content/
│   ├── outline-50slides.md            50張投影片大綱 v2.1（檔名沿用，實際已 51 頁）
│   ├── article-newsletter-2026.md     ★會訊醫學專論原始稿（階段八，Markdown 為單一真實來源）
│   └── exam-questions-ch11-20260910.md  肥胖專科醫師命題 8 題備選（v4 定案選 1/3/4/5/7/8 共 6 題，
│                                        定稿 DOCX 存 OneDrive 不進 git）
├── article/                           ★會訊專論的排版與製圖工具（階段八）
│   ├── build_docx.py                  Markdown→DOCX（版面比照學會既有專論體例）
│   ├── build_figs.py                  產生圖一／圖二（Playwright 截圖）與圖四（PIL 組圖）
│   ├── fig1_flow.html                 圖一：減重門診 AI 生態系流程
│   ├── fig2_datalayer.html            圖二：資料蒐集自動化概念圖（原為實際截圖，改為概念圖）
│   └── figs/                          上述兩張的 PNG 輸出 ＋ 圖四組圖
└── slides/
    ├── index.html                     ★簡報本體（51頁，離線可播）
    ├── spec.yaml                      HTML簡報規格（html-slide-builder skill 格式，已驗證）
    ├── live-config.js                 ★現場互動設定（Firebase config 已填，2026-08-17 啟用）
    ├── build_fonts.py                 中文字型子集化腳本（改內文後需重跑，見下方離線化）
    ├── build_qr.py                    產生 P2 的作答 QR（網址改了要重跑）
    ├── build_pptx.py                  HTML→PPTX 截圖版（v1–v6；備援播放用）
    ├── build_pptx_editable.py         ★HTML→**可編輯** PPTX（v7 起；底圖＋原生文字方塊＋嵌入字型）
    ├── pptx_fonts.py                  字型嵌入模組（fontTools 切靜態實例 → t2embed 產 EOT；
    │                                  2026-09-16 起優先 TTEmbedFontFromFileA 直接指定檔案，避開系統同名字型）
    ├── build_summary_docx.py          一頁 A4 演講摘要 DOCX（2026-09-13 產出，內容寫在檔內 CONTENT 區塊）
    ├── build_summary_docx_1213.py     12/13 場一頁摘要（文章體，2026-11-24 前言改寫）
    ├── vendor/                        reveal.js 5.1.0 本地副本（reset.css／reveal.css／reveal.js）
    ├── fonts/                         Noto Sans/Serif TC 子集 woff2（*-VF.ttf 來源檔、embed/ 靜態快取不進 git）
    └── images/                        P1 封面底圖、P19／P21／P24 手繪底圖（已定案採用）
                                       ＋ p51_qa_bg_duotone_20260909.png（P51 封底底圖，duotone 墨綠版）
                                       ＋ p20/p25/p27/p30 四張工具操作截圖
                                       ⚠️ 新圖不可命名 cover_*.png（.gitignore 擋掉該樣式）
                                       generated/ 為 draw 技能原始輸出，不進 git

最終成品（摘要 DOCX、簡報 PPTX）不進本 repo（見工作約定）。
⚠️ 路徑因電腦而異：**家用 DESKTOP-LVSV9Q5 沒有 D 槽**，
2026-08-15 起改存 C:\Users\phili\OneDrive\文件\演講\2026演講\肥胖醫學會南區研討會\
（**2026-09-10 實查確認**：醫院機的同一份雲端資料夾掛在
`C:\Users\office\OneDrive\文件\演講\2026演講\肥胖醫學會南區研討會\`——v1–v6 都在這裡；
**`D:\潘湘如\演講\` 是另一份本機資料夾，不是 OneDrive 同步範圍，別存那裡**）
```

## 離線化（2026-08-14 完成，現場播放的命脈）

演講廳網路不可靠，簡報**所有資產一律本地**，`index.html` 內**不得出現任何 CDN 連結**。
已實測：載入時零外部請求，字型與底圖皆正常。

| 資產 | 位置 | 備註 |
|------|------|------|
| reveal.js 5.1.0 | `slides/vendor/` | reset.css／reveal.css／reveal.js |
| 中文字型 | `slides/fonts/*-subset.woff2` | variable font，單檔涵蓋 100–900 全字重 |
| 底圖 | `slides/images/*.png` | 3 張，共約 6.7 MB |

**⚠️ 改動 `index.html` 內文後，必須重跑字型子集化**，否則新字會變豆腐：

```bash
cd slides && python build_fonts.py
```

腳本會自動比對缺字並警告；來源 VF 檔（27MB，不進 git）缺少時會自動下載。
子集包含「簡報實際用字 ＋ Big5 常用字 5400 字」作安全邊際，小幅改字通常不會缺。

> 踩過的坑：Google Fonts CDN 的 `chinese-traditional` 分割子集**缺全形標點（，／：）與羅馬數字（Ⅰ Ⅱ Ⅲ）**，
> 直接拿來用會滿頁豆腐字。因此改為從完整 variable font 自行切子集。

## 同步層級（本專案初始化至第 2 層級）

| 層級 | 平台 | 位置 | 讀取時機 |
|------|------|------|---------|
| L1 | 本地（`C:\projects\obesity-society-ai-talk\`） | `agents.md`＋`handoff.md` | 每個 session |
| L2 | GitHub（**跨電腦同步唯一管道**） | philia81301-commits/obesity-society-ai-talk（公開） | 指定時 |
| L3 | Obsidian | `2ndBrain/obesity-society-ai-talk/專案工作流程.md`（2026-08-15 補建） | 需要完整背景脈絡時 |

## 工作約定
- 任何 Agent、任何電腦：**開工先讀 `handoff.md`，收工必更新 `handoff.md`**
- 修改共用檔案前先讀最新內容，避免覆蓋其他 Agent 的變更
- 所有回應與文件使用繁體中文
- 修改前先確認計畫，優先保留原有資料結構
- **repo 為公開**：門診數據一律去識別化、聚合呈現，套用臨床資料鐵律（性別編碼交叉驗證、n<10 不當亮點、藥物欄位先掃 distinct 值、個案限近一年仍回診者）；原始 `.xlsx`／`.csv` 等資料檔一律不進 git（見 `.gitignore`）
- PPTX／Word 等最終成品存放於 OneDrive 演講資料夾（家用機 `C:\Users\phili\OneDrive\文件\演講\2026演講\`、
  醫院機 `C:\Users\office\OneDrive\文件\演講\2026演講\`；**醫院 D 槽不是同步範圍**），不進本 repo；本 repo 只放 HTML 原始碼與文件
