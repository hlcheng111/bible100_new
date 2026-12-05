# 樂以載道 · 七個 NotebookLM Bundle 完整複製稿

> 給 Gemini Notebook（NotebookLM）Studio／Chat 用。  
> 科碼與 one_job 對照：`PH_111_ONE_JOB_MEDIA_GRADE.md` · `OUTLINE_MAP.md`  
> 日期：2026-12-02（Asia/Hong_Kong）

## 怎麼用

1. 每個 Bundle＝一個 Notebook（或同一 Notebook 內一份「源文說明」＋白名單檔）。
2. 先貼 **§0 固定前置**，再貼該 Bundle 的 **§白名單說明** 與 **§複製區**。
3. Studio 產出皆標 `draft`；人審後才可掛站上 `published`。
4. 四扇門正式名：**找聖詩／學聖詩／研究聖詩／使用聖詩**（勿改成學／帶／寫／審）。
5. 五旅在 `journey_intro.html`（`PH-JOURNEY`），**不是**科碼 `0.1`。

| # | Bundle ID | 涵蓋 | 金樣科 |
|---|-----------|------|--------|
| 1 | `PH-BUNDLE-MAP-INTRO` | 總地圖 + 五旅 + 導論門 | `0.1`（可加 `0.2`） |
| 2 | `PH-BUNDLE-A` | 音樂門 | `A01.1` |
| 3 | `PH-BUNDLE-B` | 文字門 | `B01.1`（可加 `B01.3`） |
| 4 | `PH-BUNDLE-C` | 信仰門 | `C01.1`（可加 `C02.1`） |
| 5 | `PH-BUNDLE-D` | 教會門 | `D01.3`（可加 `D01.4`） |
| 6 | `PH-BUNDLE-E` | 人生門 | `E03.6`（可加 `E02.1`） |
| 7 | `PH-BUNDLE-F` | 綜合門 | `F01` |

媒體等級：**full** 才預設跑齊 Infographic／Video／PPT／精髓；同 Bundle 內其他科見 111 表。

---

## §0 固定前置（每個 Notebook 都貼一次）

```text
你是「樂以載道／實用聖詩學」課件助手。只根據本 Notebook 白名單來源寫作。

核心守則：
1. SSOT＝網站上對應 lesson_id／科碼的正式頁文字。所有輸出僅是萃取精髓草稿，不可新增獨立教義、新論點、未經查證的史實或樂譜參數。
2. 媒體分工（互不越界、不重複轉述全文）：
   - Infographic：方位——我在哪、可往哪、結構；不塞細節與習題。
   - Video Overview：入門導引——目的、收穫、下一步；不長課、不深拆課題。
   - PPT／投影：現場大字步驟——小組／崇拜活動引導，不是完整講義。
   - 學生精髓筆記：必須理解／記住／能應用的觀念、術語、判斷原則、約束；≠原文濃縮，≠短片稿，≠投影步驟。
3. 預設 audience:beginner。僅當交接卡寫 audience:leader 才加深。
4. 紅線：沒有可靠樂譜，不猜調性、拍號、和弦。AI＝draft，必須人工審核後才 published。
5. 每一組輸出綁定同一 lesson_id + canonical_page；每件結尾寫：完整原文與查證請回正式頁。
6. 命名凍結：四扇門＝找／學／研究／使用；七門＝導論／音樂／文字／信仰／教會／人生／綜合；不重編 111 科碼。
7. 校驗：讀者若只能記住一件事，必須是該頁 one_job。
```

---

## Bundle 1｜`PH-BUNDLE-MAP-INTRO`

### 白名單應放入（有才放；無則先寫 brief 當源）

- `practical_hymnology/landing.html`（或匯出純文字）
- `practical_hymnology/journey_intro.html`
- `practical_hymnology/disciplines/0-1-what-is-practical-hymnology.html`
- 可選：`0-2-learning-map-15-lenses.html`
- 本檔 §0 + 下方複製區

### 旁白禁令（地圖／門層）

```text
地圖與導論短片：只說這裡有什麼、怎麼走、底線是什麼；不展開樂理細節、不講完十五看法每一面、不分析示範詩全文、不報未核對譜的調性拍號。
```

### 複製區 A｜總地圖 `PH-MAP`

```text
【地圖層｜四扇門總導覽｜PH-MAP】
canonical_page: hymn_management/practical_hymnology/landing.html
audience: beginner
one_job: 說出今天要選哪一扇門（找／學／研究／使用），並知道小白可先「學聖詩」或「前言五旅」。

▶ 本頁核心課題大綱
1. 定位：讀詩、懂詩、用詩的工具地圖（不是純神學課、不是純樂理課）。
2. 四扇門：找聖詩、學聖詩、研究聖詩、使用聖詩——各一句用途。
3. 小白優先：學聖詩（內含七門），或先走前言五旅。
4. 地圖穩：一次只做一件事；不用一次讀完 111 科。
5. 三種媒體各司其職，避免混淆。

🗺️ 資訊圖任務：四扇門路徑圖；標「學聖詩 → 七門」；只畫路徑不寫專業細節。
📽️ Video Overview（2–3 分）：歡迎；是什麼；適合誰；第一入口；媒體怎麼用；零專業內容。
🖥️ PPT：本層不做課堂 PPT；工作坊開幕可 1 張開場封面卡。

✍️ 學生精髓筆記（NotebookLM）
根據白名單 landing 原文，萃取小白精髓，分三塊：
1) 這套實用聖詩學是做什麼的、適合什麼人
2) 四扇門用途與小白起步路線
3) 資訊圖／短片／投影各自作用
禁止七門專業知識與聖詩案例。結尾導回 canonical_page。
```

### 複製區 B｜五旅 `PH-JOURNEY`

```text
【導覽層｜聖詩五旅｜PH-JOURNEY】
canonical_page: hymn_management/practical_hymnology/journey_intro.html
audience: beginner
one_job: 能按順序說出五步——遇見、看見、追問、查證、回來——並知道查證不可跳過。

▶ 本頁核心課題大綱
1. 五旅是讀一首聖詩的思考流程，不是另一套 111 科。
2. 五步各一句核心動作。
3. 區分：感受／觀察／可核實事實。
4. 十五看法＝可選視角，不是每首強制十五面。
5. 走完可進七門或一首示範課。

🗺️ 五旅環圖（只流程）。
📽️ Video（1–2 分）：為什麼叫五旅；學完可用它讀任何一首；不逐題拆解。
🖥️ PPT（3–5 張）：五步標題 + 每步一句動作。

✍️ 學生精髓：整體目的；五步簡潔定義；查證原則；學完能做什麼；常見誤區（跳過查證）。不附長篇示範詩分析。
```

### 複製區 C｜導論門 `PH-GATE-intro`

```text
【七門｜導論門｜PH-GATE-intro】
canonical_page: hymn_management/practical_hymnology/landing.html#learn-intro
audience: beginner
one_job: 知道導論門是「操作手冊與底線」，並說出第一站科碼 0.1。
第一站：0.1 甚麼是實用聖詩學
五旅頁：PH-JOURNEY（勿與 0.1 混名）
0.2：學習地圖與十五看法（可選下一站）

▶ 本頁核心課題大綱
1. 導論＝遊戲規則、底線、思考框架。
2. 指出五旅與十五看法「在哪裡」（鏈接級），不在此講完。
3. 查證優先；AI 草稿須人審；無可靠譜不臆測。
4. 本門科目僅導航，細節在各科頁。
5. 第一站 0.1。

🗺️ 導論科樹，高亮 0.1；旁註五旅→前言。
📽️ Video（1–2 分）：為何先導論；看完能做什麼；第一站哪裡。
🖥️ PPT（5–8 頁）：定位、工具清單、底線、起步路徑。

✍️ 學生精髓：導論角色；五旅／十五看法各一句（不強制用完）；三條查證紅線；學完能力；下一科 0.1。
```

### 複製區 D｜金樣科 `0.1`

```text
【單科｜甚麼是實用聖詩學｜0.1】
canonical_page: hymn_management/practical_hymnology/disciplines/0-1-what-is-practical-hymnology.html
media_grade: full
one_job: 能用自己的話說：實用聖詩學＝讀／懂／用聖詩的工具，不是純學院課。

▶ 本頁核心課題大綱
1. 定義與使命。
2. 與學院聖詩學之別（以源文為準）。
3. 實用＝能唱、能教、能查證。
4. 紅線與查證習慣。
5. 下一站：0.2 或 PH-JOURNEY。

🗺️ 定義三圈：讀／懂／用。
📽️ Video：回答「這門學問是什麼」；不做網站操作導覽（那是 PH-MAP）。
🖥️ PPT（3–5 張）：定義一句、三能力、紅線、下一站。

✍️ 學生精髓：是什麼；實用三義；非什麼；紅線；學完能口述定義並選下一站。
```

### 本 Bundle Studio 建議一次跑

1. Mind Map：樂以載道 → 四扇門 → 學 → 七門；五旅並列  
2. Infographic：`PH-MAP` + 五旅環圖  
3. Video：地圖精簡版 + 導論門短片（可兩個版本並存）  
4. FAQ：地圖／五旅／導論常見迷路  
5. Study Guide：小白自學前 30 分鐘路徑  
6. 精髓筆記：上列四個 id 各一份  

---

## Bundle 2｜`PH-BUNDLE-A`（音樂門）

### 白名單

- 門頁說明／`landing.html#learn-A` 相關文字  
- `disciplines/A01-1-score-reading.html`  
- 可選 light：`A01-3-rhythm.html`、`A04-arranging-accompaniment.html`  
- `PH_111_ONE_JOB_MEDIA_GRADE.md` 中 A 門列  
- §0 + 旁白禁令（譜未核對不報調性拍號和弦）

### 複製區｜門 `PH-GATE-A`

```text
【七門｜音樂門｜PH-GATE-A】
canonical_page: hymn_management/practical_hymnology/landing.html#learn-A
audience: beginner
one_job: 知道音樂門學的是「有紀律的譜面觀察」，第一站是 A01.1 讀譜。
第一站：A01.1

▶ 本頁核心課題大綱
1. 定位：從音樂層面讀聖詩——讀譜、節奏、可唱性；不是高階作曲班。
2. 邊界：可觀察事實 vs 猜測推論。
3. 紅線：無可靠樂譜，不臆測調性、拍號、和弦。
4. 能力：看懂譜面訊息、旋律走向、節奏如何配合歌詞（有譜才寫死）。
5. 第一站 A01.1。

🗺️ 音樂門科目樹，高亮 A01.1。
📽️ Video（1–2 分）：學什麼、適合誰、不做什麼、第一站。
🖥️ PPT（5–8 頁）：邊界、可觀察／不可猜、起步。

✍️ 學生精髓：目標與邊界；紅線；觀察項目（旋律／節奏／句長）；適合誰；第一站 A01.1。
```

### 複製區｜金樣 `A01.1`

```text
【單科｜讀譜｜A01.1】
canonical_page: hymn_management/practical_hymnology/disciplines/A01-1-score-reading.html
media_grade: full
one_job: 能指出譜面可觀察區塊，並堅守：未核對譜不寫死調性／拍號／和弦。

▶ 本頁核心課題大綱
1. 可客觀觀察：譜號、拍號位置、音符時值、旋律輪廓、句線（有譜才填具體值）。
2. 只陳述看到的事實。
3. 練習：在示範譜上標記可觀察項（無核對則標待核對）。
4. 習慣：我看到什麼 vs 我猜想什麼。
5. 與 ScoreAnalyser／候選譜流程一致：候選不上正式分析。

🗺️ 兩欄圖【可觀察｜不可臆測】。
📽️ Video：建立觀察紀律，不是高深樂理課。
🖥️ PPT（3–5 張）：可觀察清單、禁止臆測、練習指令。

✍️ 學生精髓：本課目標；可觀察訊息；紅線；觀察／推測分離；學完可做的簡單練習。不作樂理深講。
```

### Studio 建議

- Data Table：A 門科目索引（代碼｜中文｜one_job｜media）—可從 111 表 A 段貼入源文後生成  
- FAQ 必含：沒有可靠樂譜為什麼不能猜調性  
- Quiz≤5：對準 A01.1 one_job  

---

## Bundle 3｜`PH-BUNDLE-B`（文字門）

### 白名單

- `landing.html#learn-B`  
- `B01-1-literary-appreciation.html`  
- 可選 full：`B01-3-rhetoric.html`、`B03-1-hymn-translation.html`  
- §0  

### 複製區｜門 `PH-GATE-B`

```text
【七門｜文字門｜PH-GATE-B】
canonical_page: hymn_management/practical_hymnology/landing.html#learn-B
audience: beginner
one_job: 知道文字門先「看詞面」，文本觀察不直接等於神學定論；第一站 B01.1。
第一站：B01.1

▶ 本頁核心課題大綱
1. 定位：歌詞作為文本——字句、句式、意象、結構。
2. 譯本對照的意義（意思／語氣／可唱性）。
3. 訓練：文法、比喻、重複、敘事視角。
4. 邊界：文本觀察 ≠ 直接下神學定論；要與信仰門參照。
5. 第一站 B01.1。

🗺️ 文字門科目樹，高亮 B01.1。
📽️ Video：學什麼、為何對照譯本、能得到什麼。
🖥️ PPT：門導覽、提問框架、邊界。

✍️ 學生精髓：核心原則；觀察維度；譯本對照價值；局限；第一站。
```

### 複製區｜金樣 `B01.1`

```text
【單科｜文學賞析｜B01.1】
canonical_page: hymn_management/practical_hymnology/disciplines/B01-1-literary-appreciation.html
media_grade: full
one_job: 能對一節詞標出：誰在說話、對誰說、重複了什麼。

▶ 本頁核心課題大綱
1. 歌詞當文學文本。
2. 可觀察：說話者、對象、重複、句式。
3. 不作神學終審。
4. 練習：對一節標「我看到的結構」。
5. 下一站可 B01.3 修辭或 B03.1 翻譯。

🗺️ 文本觀察清單圖。
📽️ Video：建立「先看詞面」習慣。
🖥️ PPT（3–5）：觀察項、禁止一步跳神學、練習指令。

✍️ 學生精髓：目標；觀察維度；與信仰門分工；誤區；學完小練習。
```

### 可選加跑｜`B01.3`／`B03.1`

用通用模板，one_job 見 111 表；media=full。

---

## Bundle 4｜`PH-BUNDLE-C`（信仰門）

### 白名單

- `landing.html#learn-C`  
- `C01-1-biblical-background.html`  
- 可選：`C02-1`…`C02-4`、`C01-4`、`C04-1`（皆 full）  
- §0；強調：聖詩＝信仰回應 ≠ 系統神學教科書；不編造經文  

### 複製區｜門 `PH-GATE-C`

```text
【七門｜信仰門｜PH-GATE-C】
canonical_page: hymn_management/practical_hymnology/landing.html#learn-C
audience: beginner
one_job: 知道要以聖經為準閱讀聖詩，並說出第一站 C01.1。
第一站：C01.1

▶ 本頁核心課題大綱
1. 定位：辨識聖詩承載的聖經主題與神學陳述。
2. 訓練：對照聖經，檢視詩句表達。
3. 區分：個人感悟 vs 穩固教義。
4. 聖詩是信仰回應，不等同系統神學條文。
5. 第一站 C01.1；教義金樣可接 C02.1。

🗺️ 信仰門科目樹，高亮 C01.1。
📽️ Video：意義；如何以聖經為標準讀詩。
🖥️ PPT：門導覽、平衡原則。

✍️ 學生精髓：聖詩作為信仰回應；以經為準；分辨感悟與教義；第一站。
```

### 複製區｜金樣 `C01.1`

```text
【單科｜聖經背景｜C01.1】
canonical_page: hymn_management/practical_hymnology/disciplines/C01-1-biblical-background.html
media_grade: full
one_job: 能為一節詞找出可能相關經文，並標「已核／待查」。

▶ 本頁核心課題大綱
1. 詩句可能連到的經文／背景。
2. 先找引用與回響，不下完整教義系統。
3. 無把握標「待查」。
4. 練習：一節→候選經文→核對狀態。
5. 下一站可 C01.4 詩篇或 C02.x。

🗺️ 找→核→寫 流程圖。
📽️ Video：為何先背景再教義。
🖥️ PPT：三步大字 + 練習指令。

✍️ 學生精髓：目標；步驟；待查原則；非系統神學；學完能做什麼。
```

---

## Bundle 5｜`PH-BUNDLE-D`（教會門）

### 白名單

- `landing.html#learn-D`  
- `D01-3-song-selection.html`  
- 可選：`D01-4`、`D01-9`、`D04-2`  
- §0  

### 複製區｜門 `PH-GATE-D`

```text
【七門｜教會門｜PH-GATE-D】
canonical_page: hymn_management/practical_hymnology/landing.html#learn-D
audience: beginner
one_job: 知道聖詩是群體的歌唱與崇拜服事，第一站是 D01.3 詩歌選擇。
第一站：D01.3

▶ 本頁核心課題大綱
1. 定位：聖詩在崇拜、禮儀、群體中的角色。
2. 場合、傳統、不同教會使用差異（觀察級）。
3. 群體歌唱，不只個人靈修詩。
4. 尊重傳統，同時辨識本會適用。
5. 第一站 D01.3；領詩可接 D01.4。

🗺️ 教會門科目樹，高亮 D01.3。
📽️ Video：群體記憶與告白；崇拜中的功能。
🖥️ PPT：門導覽、場景與選詩思路。

✍️ 學生精髓：群體屬性；崇拜功能；歷史禮儀一句；第一站。
```

### 複製區｜金樣 `D01.3`

```text
【單科｜詩歌選擇｜D01.3】
canonical_page: hymn_management/practical_hymnology/disciplines/D01-3-song-selection.html
media_grade: full
one_job: 能用場合／會眾／信息／可唱性四格，為主日選一首並寫三點理由。

▶ 本頁核心課題大綱
1. 四格決策：場合、會眾、信息、可唱性。
2. 選詩是服事，不是口味戰。
3. 尊重傳統與本會適用。
4. 本站不承諾自動生成崇拜歌單。
5. 練習：當場試選一首並寫理由。

🗺️ 選詩四格圖。
📽️ Video：選詩服事定位。
🖥️ PPT：四格大字 + 試選指令。

✍️ 學生精髓：四格；常見誤區；學完能列出「為何選這首」三點。
```

---

## Bundle 6｜`PH-BUNDLE-E`（人生門）

### 白名單

- `landing.html#learn-E`  
- `E03-6-suffering-hope.html`  
- 可選：`E02-1-chinese-church-chinese-hymnody.html`  
- §0；PII／牧養個案不進 Notebook  

### 複製區｜門 `PH-GATE-E`

```text
【七門｜人生門｜PH-GATE-E】
canonical_page: hymn_management/practical_hymnology/landing.html#learn-E
audience: beginner
one_job: 知道聖詩可承接生命處境，但共鳴不取代教義與牧養；第一站 E03.6。
第一站：E03.6

▶ 本頁核心課題大綱
1. 定位：聖詩與哀傷、盼望、掙扎、感恩等處境。
2. 陪伴不同生命階段的靈修回應。
3. 處境共鳴 ≠ 取代聖經教義判斷與專業關懷。
4. 歷史／華人／跨文化在本門其他科，先走生命金樣。
5. 第一站 E03.6。

🗺️ 人生門科目樹，高亮 E03.6。
📽️ Video：聖詩怎樣承接真實情緒；界線一句。
🖥️ PPT：門導覽、處境對照思路、界線。

✍️ 學生精髓：處境與詩的關係；價值；界線；第一站。
```

### 複製區｜金樣 `E03.6`

```text
【單科｜苦難與盼望｜E03.6】
canonical_page: hymn_management/practical_hymnology/disciplines/E03-6-suffering-hope.html
media_grade: full
one_job: 能標出苦難句與盼望句，並守住：共鳴≠取代教義與牧養。

▶ 本頁核心課題大綱
1. 歌詞如何承接苦難／盼望。
2. 共鳴有價值。
3. 界線：不取代牧養與教義。
4. 練習：標出苦難句／盼望句（不使用真實個案姓名）。
5. 敏感內容不上公開 API／不進分享庫 raw。

🗺️ 處境—詩句對照示意（無個案）。
📽️ Video：陪伴真實情緒 + 界線。
🖥️ PPT：找句練習 + 界線一句。

✍️ 學生精髓：關係；價值；界線；學完練習。禁止輸出任何真實會友資料。
```

---

## Bundle 7｜`PH-BUNDLE-F`（綜合門）

### 白名單

- `landing.html#learn-F`  
- `F01-one-song-many-disciplines-workshop.html`  
- 可選：八週工作坊週目標摘要（無 PII）  
- §0；提醒先修他門  

### 複製區｜門 `PH-GATE-F`

```text
【七門｜綜合門｜PH-GATE-F】
canonical_page: hymn_management/practical_hymnology/landing.html#learn-F
audience: beginner
one_job: 知道綜合門是整合輸出層，建議先修他門；第一站 F01。
第一站：F01

▶ 本頁核心課題大綱
1. 定位：整合導論／音樂／文字／信仰／教會／人生的工具，看同一首歌。
2. 一詩多學；選 2–3 面即可，不要求十五面全開。
3. 連到 26 首深研範本、八週工作坊的整合練習。
4. 輸出層：先修再進。
5. 第一站 F01。

🗺️ 六門匯流到綜合的關係圖。
📽️ Video：何時適合進來；不做百科。
🖥️ PPT：門導覽、「選鏡→走讀→短筆記」步驟。

✍️ 學生精髓：角色；選鏡原則；先修條件；第一站 F01。
```

### 複製區｜金樣 `F01`

```text
【單科｜一歌多學工作坊｜F01】
canonical_page: hymn_management/practical_hymnology/disciplines/F01-one-song-many-disciplines-workshop.html
media_grade: full
one_job: 能選 2–3 個視角走同一首歌，產出一頁短筆記（非百科）。

▶ 本頁核心課題大綱
1. 用已學工具看同一首。
2. 選 2–3 面即可。
3. 輸出短筆記模板（觀察／經文待查／應用一句）。
4. 先修提醒。
5. AI 提問可輔助，交回文字須人審。

🗺️ 六門→本課匯流圖。
📽️ Video：何時進綜合、產出物長什麼樣。
🖥️ PPT：選鏡→走讀→寫一頁 三步大字卡。

✍️ 學生精髓：整合角色；選鏡原則；先修；學完產出物樣貌。不附完整 26 首分析。
```

---

## 通用單科模板（dormant／light 升格時用）

```text
【單科｜{{title_zh}}｜{{code}}】
canonical_page: hymn_management/practical_hymnology/disciplines/{{filepath}}
media_grade: {{full|light|dormant}}
audience: beginner
one_job: {{從 PH_111_ONE_JOB_MEDIA_GRADE.md 貼上}}

▶ 本頁核心課題大綱
1. 本頁定位：……
2. 核心學習點：……
3. 邊界與紅線：……
4. 實作任務：……
5. 後續推薦路徑：……

🗺️ 資訊圖任務：（dormant 可只做一張封面方位圖）
📽️ Video Overview：（僅 full 預設；light 可緩；dormant 不跑）
🖥️ PPT投影任務：（full：3–5 張；light：可只要步驟卡；dormant：不做）

✍️ 學生精髓筆記：
根據 {{code}} 已審白名單源文，萃取小白精髓。
結構：定位 → 核心重點清單 → 邊界/誤區 → 學完能做的事。
只提煉觀念/術語/規則；不複製全文、不長案例；
精髓 ≠ 短片稿 ≠ 投影步驟；結尾導回 canonical_page。
校驗：記住一件事＝one_job。
```

---

## 驗收（小白口試）

| Bundle | 通過標準 |
|--------|----------|
| 1 MAP-INTRO | 能說四扇門各一句 + 五旅五步名 + 0.1 是定義科 |
| 2 A | 能說紅線（不猜調性）+ A01.1 任務 |
| 3 B | 能對一節標誰說／對誰／重複 |
| 4 C | 能為一節標經文已核／待查 |
| 5 D | 能用四格說為何選一首 |
| 6 E | 能標苦難／盼望句並說出界線 |
| 7 F | 能選 2–3 鏡寫一頁短筆記 |

---

## 相關檔

- `PH_111_ONE_JOB_MEDIA_GRADE.md` — 111 科 one_job + full／light／dormant  
- `OUTLINE_MAP.md` — 科碼與檔名  
- `PH_MASTER.md` — 母規約索引  
- `MODULE_STATUS.md` — 模組現況  
