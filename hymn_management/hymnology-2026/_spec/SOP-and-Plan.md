# 《實用聖詩學》2026 — SOP 與 Antigravity 工程規劃書

> 通用教科書工程規劃見 [bible100-textbook](../../../.cursor/skills/bible100-textbook/SKILL.md)。

## 單一真源與防呆門檻
- SSOT：Google 文件（2.0 課程進度與教學計畫）＋專案內結構化資料（content/、scores/）＋離線可印單課 HTML（lessons/lesson-01.html～lesson-12.html；dist/ 留作編譯匣）。
- 結構與導覽原則：人用入口在模組根（hymnology-2026/index.html）；每課一頁；側欄短名（僅課程總覽＋12 週短詩名）；本課跳轉在課頁頂。
- 單課結構：導讀短卡 → 研讀正文（約 4,000 字，H2/H3 色階、行高 1.75–1.85、細字英文簡譯）→ 唱譜區（單欄連續、五線/簡譜對齊、校對狀態徽章）→ 四維深析（直落四卡，對應第 6 課 25% 報告）→ 三大附錄（文本與曲調對照框、一曲多用微縮示範、AI 四賽道審校清單）→ 延伸教材與本課課業 → 詞彙附錄（同頁頁底，不跳頁）。
- 禁令：不暗沉/黑底、詞彙不另開頁、正文無工程免責口吻、桌面可回總覽、手機（<768px）抽屜＋雙捷徑、禁止在聊天室盲改整份成品 HTML。

## 里程碑
- M1：目錄樹、lesson.schema.json、scores/ein-feste-burg.json、content/lesson-01.json、templates/lesson.html、dist/lessons/lesson-01.html（1280px / 375px 自檢）。
- M2：總覽頁、互動路線圖、全學期評核進度條、Bible100 外連。
- M3：第 2–12 課批次擴充與狀態徽章。

## 原譜與彩色鍵盤
  - 原譜與樂譜定稿（第 1 課）：第 1 課《堅固保障》旋律依 `../hymn/image_hymn/5711c33d8362dc9e618b4583.png`、`5711c33d8362dc9e618b4584.png` 女高音聲部逐音轉錄為 9 句弱起 4/4 ABC 譜（格律 `8.7.8.7.6.6.6.6.7`，標為「已依原譜轉錄旋律」）；中譯採用 Hymn Companions 所載「上主是我堅固保障，莊嚴雄峻永堅強…」（譯者與詩本出處待查）。其餘第 2–12 課原譜待對照表確認後再放入。
- **後續各課**：先建立 12 課原譜對照表（課次、詩頁、圖片、曲調是否相符、中譯、出處、版權），人工確認後再放入。
- **彩色鍵盤**：獨立元件 `assets/hymn-keyboard.js`（不依賴 `abcjs`），頁面放置 `<div data-hymn-keyboard></div>` 即可掛載；提供 `mount`、`lightUp`、`clearAll`、`setKey`、`playTone`、`stopAllTones` 介面；1–7 首調色碼為 `1` 柔紅 `#fde2e4`、`2` 柔橙 `#fdebd0`、`3` 柔黃 `#fcf3cf`、`4` 柔綠 `#d4efdf`、`5` 柔青 `#d6eaf8`、`6` 柔靛 `#d9e2f3`、`7` 柔紫 `#ebdef0`，升降音沿用所屬音級色並標 `#`／`b`。
- **音色**：第 1 課改用瀏覽器內建 Web Audio 離線柔和合成音（triangle＋sine 泛音包絡），保留 `TimingCallbacks` 驅動游標、簡譜高亮、節拍器與循環。
- **第二輪試點補記（僅第 1 課，第 2–12 課維持原樣）**：
  - `setUpAudio` 修法：建立 `TimingCallbacks` 前須呼叫 `state.visualObj.setUpAudio({ chordsOff: true })` 才會產生 `midiPitches`，且點擊「播放」時同步啟動與鍵盤／節拍器共用的 `AudioContext`，並支援暫停續播與錯誤提示。
  - 風琴與和弦：`assets/hymn-keyboard.js` 採基音＋2/3/4 泛音經由 `DynamicsCompressorNode` 限幅輸出；起音 `35ms` 淡入、收音 `95ms` 指數淡出，`scheduleEnd` 預先錨定持續音量 `0.22` 後平順淡出，`stopNow` 先取消排程再依當下實際音量淡出（消除「嗒」聲雜音）；不同音高自然淡入淡出銜接，僅同音高連續重複保留 `40ms` 空隙；手動支援持續按住與多指／多鍵和弦，並附「和弦」一鍵三和弦開關；播放換音僅熄滅播放亮鍵，不中斷手動按住的音。
  - 四維深析（僅第 1 課試點）：`useRound2Layout` 啟用後，大標題改為「四維深析：《堅固保障》」，移除 `reportBadge` 與每張卡 `reportWeightNote`（`lesson.schema.json` 亦改為選填），四張卡標題整合副題，卡後補上連結至 `./lesson-06.html` 的 25% 報告說明。
  - 簡譜收合：第 1 課簡譜卡預設收合為「看簡譜（1 = C）」，轉調同步更新且列印時自動展開。
  - 新佈局與標題配色：透過 `lesson-01.json` 的 `useRound2Layout` 開關啟用（目前僅在第 1 課試點，第 2–12 課維持原樣）。頁面順序為「課首 → 課文 `#study-body`（含本課導言） → 本課帶走三句 `#takeaway-three`（含去處連結） → 本課詩歌 `#sing-first` → 唱譜 `#score-section`（核校說明收進校對狀態、使用說明＋收合式進階視唱提示置於播放器前） → 四維深析 → 附錄一至四（`sec-6` 移為附錄四：教案） → 實踐（延伸研讀含外部單元連結） → 下週預告 `#lesson-wrapup` → 詞彙 `#glossary`」；頂欄第二行提供「課文｜詩歌｜唱譜｜深析｜附錄 ▾｜實踐｜回訪｜詞彙」與 Scroll-Spy。
- **待辦**：第 1 課驗收後，再決定是否推廣到其他課。

## 逐課加厚規劃

### 順序
1. 收尾第 1 課樂譜：補上第 2–4 節歌詞，音域改為 C4–D5。
2. 完成第 1 課樣板：傳統聖詩學導言、各節教學提示（特別教訓）、AI 審校前後對照、可點的工具連結。
3. 在第 1 課試做參考詩歌、資訊圖與 PPT。
4. 整理 12 課原譜對照表與參考詩總表，人工確認。
5. 用第 2 課驗證樣板，再推到第 3–12 課。

### 兩項約定
- **參考詩歌**：每課 3–5 首，寫明年代、神學傳統、風格與選用理由。先排 12 課總表，再隨各課加厚放入。只放簡介和連結，不必每首做唱譜。
- **資訊圖與 PPT**：第 1 課先試做，定下樣式與位置。資訊圖放在課文開頭，PPT 放在附錄四「教案」旁邊。第 2–12 課加厚時先留位置，該課課文確認後再製作。

### 選用的補充內容
直接併入各課的「特別教訓」或現有附錄，不另立模組。
1. **AI 改前改後對照**（第 1 課附錄三）：示範「AI 初稿問題 → 人工修正 → 修正理由」。可取第 5 句臨時升記號 #4 被誤改為例。
2. **AI 神學偏差**（第 1 課附錄三先提一項，第 5 課附錄三展開）：檢查 AI 生成或改寫的歌詞是否寫錯教義，例如把恩典寫成交易、把三一論寫成模態論。
3. **版本演變卡**（第 1 課）：說明《堅固保障》曲調與中譯的版本差異。可對照 1936《普天頌讚》第 333 首楊蔭瀏譯詞（https://hymnary.org/hymn/HUP1936/333）、本課採用的 Hymn Companions 版本，以及詩本第 81 首原譜上的中譯。年代與出處須查證後才寫。
4. **三種深淺的說明卡**（第 6 課）：同一首詩寫出神學院版、司琴詩班提示卡、會眾 30 秒導聆。
5. **選詩四格檢查**（第 6 課）：沿用教義、牧養、格律、音樂結構四維名稱。
6. **教會班過關門檻**（第 12 課）：非學分班改用通過／修改三項——不倒字、不跑調；不越線、不侵權；可交接、可重用。

### 暫緩與注意
- 不新增 M01–M12 模組。
- 閱讀分層只用「必讀」和「進階」兩層。
- 不另立 100 分評量表；可借用其評分描述，補進第 12 課現有 40% 評分標準。
- 曲式張力滑桿與分層標註，等各課樂譜版本定下再考慮。
- CCLI 的涵蓋範圍因地區和出版者而異，寫進教材前先確認。

### 參考聖詩與原譜對照檔案位置（初稿）
- 12 課參考聖詩總表（Markdown）：`_spec/reference-hymns-12w.md`
- 12 課參考聖詩資料源（JSON）：`content/reference-hymns.json`
- 12 課原譜對照表（只存 `_spec/` 待確認）：`_spec/score-sources-12w.md`
- 獨立參考聖詩頁建置腳本與輸出：`scripts/build-reference-hymns.mjs` → `reference-hymns.html`

### 單課樣板新增結構與套用至下一課的設定項目
- **`teachingNote`**（各課 JSON `studyBody[].teachingNote`）：選填欄位（`title`、`body`、可選 `href` 與 `linkLabel`），每節最多一則 3–5 行重點提示，標題前加「特別教訓：」，供指向四維深析或附錄。
- **`content/ai-tools.json`**：集中管理 AI 聖樂四賽道示範工具（名稱、官網、用途、收費），由各課 `aiToolsConfig`（`placement`: `sec-5` 或 `appendix-3`，`trackIds`: 欲顯示賽道陣列）控制位置與賽道。
- **延伸參考聖詩**：建置時直接讀取 `content/reference-hymns.json` 依 `lesson.lessonNumber` 對應週次之正選 3 首渲染於「本課詩歌」區末尾，並連向 `reference-hymns.html#week-N`。
- **套用樣板至下一課時須設定的欄位**：
  1. `scorePlayerConfig`（啟用 `useRound2Layout`、`enableColorKeyboard`、`useOfflineSynth`、`hideProgramSelect`、`collapseJianpu`）
  2. `lessonPlanSectionId`（指定哪一節移入「附錄四：教案」，並支援 `90 分鐘流程`／`90 分鐘課堂流程`）
  3. `pillarTags[].href` 與 `introCard.objectives[].href`（各自指向本課正確段落錨點）
  4. `studyBody[].themeColor` 與 `fourDimensions.cards[].themeColor`（移除 `reportBadge` 與 `reportWeightNote`）
  5. `firstStanzaNote`、`firstStanzaLines`、`stanzas2to4`（動態顯示 `看第 2–N 節`）與 `hymnalOriginalScore`
  6. `extensions[].url`（將該課 `linkedCourses` 網址置入延伸教材）
  7. 選填預留欄位：`introCard.beginnerTip`、`infographic`（課文開頭）、`ppt`（附錄四教案旁）

### 英文簡譯規則（第 1、2 課起及後續各課加厚通用）
1. **標註範圍**：歌名、人名、詩集與書名、信經、神學術語、音樂術語、禮儀節期、AI 與技術名詞。
2. **出現原則**：於每一節第一次出現時以現有 `<small>` 細字樣式附上英文簡譯，同一節內不重複。
3. **簡潔原則**：只附簡短英文詞彙或詞彙附錄的一句英文簡釋（`definitionEn`），不將整段課文翻成英文。
4. **歌名格式**：採用通行英文歌名；原文非英文（如德文、拉丁文）者，英文在前、原文在後，例如 `A Mighty Fortress Is Our God（Ein feste Burg ist unser Gott）`。
5. **華人原創詩歌**：優先採用官方英文名；無官方英文名時採用意譯，並註明「意譯」。
6. **詞彙集中管理**：於 `content/terms-en.json` 集中記錄中文詞彙與英文簡譯對照，確保全學期 12 課用詞一致。
