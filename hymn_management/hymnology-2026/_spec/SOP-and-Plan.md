# 《實用聖詩學》2026 — SOP 與 Antigravity 工程規劃書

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
- **原譜**：第 1 課試點，暫以相對路徑直接引用詩庫圖檔（`../../hymn/image_hymn/`；`dist/lessons/` 為 `../../../hymn/image_hymn/`）；待 12 課加厚完成後統一複製到 `assets/`，並逐張確認版權後才可公開上雲。
- **後續各課**：先建立 12 課原譜對照表（課次、詩頁、圖片、曲調是否相符、中譯、出處、版權），人工確認後再放入。
- **彩色鍵盤**：獨立元件 `assets/hymn-keyboard.js`（不依賴 `abcjs`），頁面放置 `<div data-hymn-keyboard></div>` 即可掛載；提供 `mount`、`lightUp`、`clearAll`、`setKey`、`playTone`、`stopAllTones` 介面；1–7 首調色碼為 `1` 柔紅 `#fde2e4`、`2` 柔橙 `#fdebd0`、`3` 柔黃 `#fcf3cf`、`4` 柔綠 `#d4efdf`、`5` 柔青 `#d6eaf8`、`6` 柔靛 `#d9e2f3`、`7` 柔紫 `#ebdef0`，升降音沿用所屬音級色並標 `#`／`b`。
- **音色**：第 1 課改用瀏覽器內建 Web Audio 離線柔和合成音（triangle＋sine 泛音包絡），保留 `TimingCallbacks` 驅動游標、簡譜高亮、節拍器與循環。
- **第二輪試點補記（僅第 1 課，第 2–12 課維持原樣）**：
  - `setUpAudio` 修法：建立 `TimingCallbacks` 前須呼叫 `state.visualObj.setUpAudio({ chordsOff: true })` 才會產生 `midiPitches`，且點擊「播放」時同步啟動與鍵盤／節拍器共用的 `AudioContext`，並支援暫停續播與錯誤提示。
  - 風琴與和弦：`assets/hymn-keyboard.js` 採基音＋2/3/4 泛音經由 `DynamicsCompressorNode` 限幅輸出；手動支援持續按住與多指／多鍵和弦，並附「和弦」一鍵三和弦開關；播放換音僅熄滅播放亮鍵，不中斷手動按住的音。
  - 簡譜收合：第 1 課簡譜卡預設收合為「看簡譜（1 = C）」，轉調同步更新且列印時自動展開。
  - 新佈局與標題配色：透過 `lesson-01.json` 的 `useRound2Layout` 開關啟用——移除獨立「專題介紹」卡與「本週門」、跳轉列移入頂欄第二行（含「附錄 ▾」選單、Scroll-Spy 與 `scroll-margin-top`）、移除手機底欄、`sec-6` 移為「附錄四：教案」，並依 `lesson-01.json` 各節 `themeColor`（`#1e4e8c`／`#1b6b46`／`#a85212`／`#5b3a8c`／`#0f6b4c`）呈現標題與段首粗體色。
- **待辦**：第 1 課驗收後，再決定是否推廣到其他課。
