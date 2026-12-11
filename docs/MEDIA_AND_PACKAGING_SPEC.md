# 媒體與資產「三層存放＋獨立打包」規範

**狀態**：正式公約（2026-12-11）  
**對齊**：`config/cloud_deploy_tiers.json` · `config/asset_offload_manifest.json` · `config/cloud_pack_4p8_exclude.txt`  
**範圍**：本機總量已逾 7 GB；雲端空間必須 **&lt; 4.5 GB**；各模組須可獨立成站／離線包／選配 APK。

---

## 1. 目錄分治（拒絕根目錄單一大 image 夾）

| 位置 | 用途 | 上限／規則 |
|------|------|------------|
| `assets_shared/` | 全站極小共用圖（Logo／icon） | **&lt; 5 MB**；禁止堆課程圖 |
| `languages/interactive/t4/assets/{common,t1,t2,t3,t4}/` | 四寶 V2 成品輕量圖 | 模組自給自足 |
| 未來 `languages/interactive/ot/assets/`、`…/nt/assets/` | 舊約／新約 V2 圖 | 同上 |
| 各模組自有 `…/assets/` | 詩歌、教會事工等 | **禁止**再塞回根目錄大圖夾 |

**圖片原則（V2 強制）**

- **去文字化、四語共用同一套圖**；文字由 HTML／JS 疊加，不依語種複製多份。
- 成品統一 **WebP**（寬 ≤ 960px；單張目標 **40–120 KB**）。
- 所有 V2 課頁 Hero 主圖必須採用橫式 **16:9**（`960×540` WebP，滿版 `object-fit: cover`，少留空白邊框）。
- **嚴禁** `.emz`／`.wmz`／未壓縮大 PNG 進入 V2 成品路徑。

**舊檔不動**：既有舊圖檔本波**不得搬移或刪除**，避免舊頁破圖；待全 T4 V2 化後再批次轉檔封存。

---

## 2. PC／Google Drive／YouTube 三層分工

### Tier 1 — 隨站／APK 離線內建

- WebP／SVG 輕量成品圖 + HTML／JS／CSS + 正式經文 JS
- 目標：**整站成品 &lt; 500 MB**；**單模組離線包 &lt; 30 MB**
- 對應雲端：`cloud_deploy_tiers` 的 p0／p1／p2 精簡路徑；`cloud_pack_4p8_exclude.txt` 已排除大媒體

### Tier 2 — Google Drive 主備份＋本機專案外硬碟

- PPT／PPTX、Word、PSD、AI 原圖、未壓縮音訊
- **不進**雲端站與 Git
- 網頁僅於「教師附錄」提供外部下載連結
- 登記處：`config/asset_offload_manifest.json`（填 Drive 連結）

### Tier 3 — YouTube 主播放＋Drive 低碼率備份

- 動作示範／培訓影片**絕不**直接塞 MP4 進主站
- 網頁：點擊延遲載入 YouTube；離線自動降級為圖卡步驟
- 小語區離線包／APK：選配 **480p MP4／64kbps MP3** 另包流程（不進預設雲端包）

---

## 3. 與現有 config 對齊註記

| 檔案 | 對齊方式 |
|------|----------|
| `config/cloud_deploy_tiers.json` | 繼續分層上傳；本 SPEC 為媒體／體積的產品公約；`notes.media_packaging_spec` 指向本文 |
| `config/asset_offload_manifest.json` | Tier 2／3 外掛包清單；新增 T4／教材輕量包條目時勿把原圖塞進站 |
| `config/cloud_pack_4p8_exclude.txt` | 已排除 `*.mp4`、`*.pptx`、`*.docx`、越文 `.files/` 等；與 Tier 2／3 一致 |

---

## 4. 獨立打包（模組／子模組）

未來每個模組／子模組（T4、T1 單柱、詩歌等）打包時：

1. 只收該模組 HTML／JS／CSS + 其 `assets/` 下 WebP／SVG（Tier 1）
2. 經文／文案走正式 JS；不嵌 PPT／原圖
3. 影片改 YouTube 或選配媒體包（Tier 3）
4. 教師素材用 Drive 連結（Tier 2）

驗收口訣：**成品圖進站；原檔進 Drive；影片進 YouTube。**
