# T4 圖庫路徑定案 V1

> 定案：2026-05-22 · 站內殼圖（STORAGE A）  
> Manifest：`languages/images/t4/_manifest.csv`

## 1. 根目錄

```
languages/images/t4/
├── _manifest.csv          # 全庫清單（pillar/slot/來源/unit）
├── shared/                # 跨柱共用（未來）
├── t1/ … t4/
│   ├── legacy/            # 舊 chapterN.files 遷入（全保留）
│   ├── cover/             # Landing／課封面大圖
│   ├── lesson/            # 課頁正式使用（PPT 截圖精選等）
│   └── external_refs/     # 站外 URL 清單（不強制下載）
├── canon_vi_erchuan/      # 二川 ARCHIVE 暫存（未能即用圖表）
│   ├── _manifest_staged.csv
│   ├── 4t_table/          # 精簡表版 companion images
│   └── whyhow_pptx/       # Why&How PPT media
```

| 夾 | 用途 |
|----|------|
| `legacy/` | 舊頁全部本地圖；課頁「舊圖廊」引用；**不刪原 `chapterN.files`**（雙軌） |
| `cover/` | Landing／hero |
| `lesson/` | 教練步驟旁、真理卡片等正式插圖 |
| `external_refs/` | 舊 HTML 外連圖／YT 縮圖 URL；離線優先改本地後再進 `lesson/` |
| `canon_vi_erchuan/` | 二川母庫暫存；`staged_for_later` → 美編波再精選進 `lesson/`／Landing；對表見 `legacy_extracts/ERCHUAN_4T_MAP_V1.md` |

## 2. 課頁引用規則

- 新課相對路徑：自 `languages/interactive/t4/*.html` → `../../images/t4/{pillar}/…`
- **禁止**新課直接寫死 `https://…` 圖為主視覺（可作「延伸參考」連結）
- 未來新圖：先入對應 `lesson/` 或 `cover/`，再登記 `_manifest.csv`（或重跑 `scripts/migrate_t4_legacy_images.py` 後手補 note）

## 3. 對應舊頁

| 柱 | 舊頁 | 圖來源 |
|----|------|--------|
| T1 | `chapter1.html` | `chapter1.files` + `image_T4/chapte1.jpg` / `chapte2.jpg` + `1 約316…` |
| T2 | `chapter5.html` | `chapter5.files` + `2 主禱文動作版` |
| T3 | `chapter9.html` | `chapter9.files` + `3 使徒信經動作版` |
| T4 | `chapter13.html` | `chapter13.files` + `4 屬靈軍裝動作版` |

## 4. 腳本

```powershell
python scripts/migrate_t4_legacy_images.py
python scripts/extract_t4_chapter_text.py
```

內文摘錄：`docs/curriculum/legacy_extracts/`
