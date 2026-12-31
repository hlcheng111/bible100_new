# 學習資源（studio）· 小白放檔說明

每一科一個資料夾，資料夾名＝科碼把「.」換成「-」：

| 科目 | 資料夾 |
|---|---|
| A01.1 讀譜 | `studio/A01-1/` |
| C02.1 神論 | `studio/C02-1/` |
| F01 | `studio/F01/` |

有資料夾的科，科目頁「開場一景」下面就會出現「學習資源 · 看 · 聽 · 練」。沒有資料夾的科，頁面不變。

## 三步

1. 打開科目頁 →「學習資源」→「同工區」→ 按 **① 複製本科內容**，貼進 NotebookLM 當來源，在 Studio 產生九寶。
2. 下載後照下表**改檔名**，放進該科資料夾。
3. 跟 Cursor 說「更新 A01.1 媒體」（它會跑 `python scripts/build_studio.py` 檢查並更新頁面）。

最後按 **② 匯出給 AI 審稿**，對照正文找錯；由牧者或老師人審後，在 `info.txt` 把 `status` 改掉，並填 `reviewer`、`date`。

## 標準檔名（每種一個）

| 資源 | 檔名 | 也可只貼網址（寫在 info.txt） |
|---|---|---|
| 影片概覽 | `video.mp4`／`video.webm` | `video: https://youtu.be/...`（建議） |
| 音頻概覽 | `audio.mp3`／`.m4a`／`.wav`／`.ogg` | `audio: https://...` |
| 資訊圖 | `infographic.png`／`.jpg`／`.webp`／`.svg` | 可 |
| 心智圖 | `mindmap.png`／`.jpg`／`.webp`／`.svg` | 可 |
| 簡報 | `slides.pdf`／`slides.pptx` | `slides: https://...`（Google 簡報等） |
| 報告 | `report.md`（建議）／`report.pdf` | 可 |
| 閃卡 | `flashcards.csv`（兩欄：正面,背面）／`.json` | 不可，要放檔 |
| 測驗 | `quiz.csv`（題目,選項A,選項B,選項C,選項D,答案,解說；答案填 A–D）／`.json` | 不可，要放檔 |
| 資料表 | `datatable.csv`（第一列是標題） | 不可，要放檔 |

CSV 可用 Excel 另存（UTF-8 或繁中 Big5 都讀得到）。範例見 `A01-1/flashcards.csv`、`A01-1/quiz.csv`。

## 守則

- AI 做的一律先標「AI 草稿・待人審」（`info.txt` 預設就是）。
- 單檔請小於 **10 MB**（雲端主機上限）。
- `.mp4`、`.pdf` **不會同步上雲**；雲端版請在 `info.txt` 貼網址（影片放 YouTube）。
- `.png`、`.mp3`、`.mp4`、`.pdf`、`.pptx` 不進 Git，備份靠本機備份。
- 不要寫 `C:\...` 或 `file:///...` 這類本機路徑；檢查腳本會擋。
- `studio.js`、`studio_index.js` 是自動產生的，不要手改。
