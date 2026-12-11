# Bible100 · 百步四寶動作語言系統（B100-KINETIC）

**狀態**：正式總規格（2026-12-11）  
**範圍**：T1–T4 與未來 OT／NT 百步共用；網頁 SVG、課堂口令、靜態插畫、短片腳本同一套記號。  
**媒體對齊**：`docs/MEDIA_AND_PACKAGING_SPEC.md`（插畫無字、四語共用）。  
**引擎**：`languages/interactive/t4/shared/b100_kinetic_stage.js` → `window.B100KineticStage`

---

## 1. 視角強制鎖定（視角 A · 第一人稱同向）

| 畫面 | 學員身體 | 顏色 |
|------|----------|------|
| **左** | 你的**左手**＝神 | 深藍 `#1d4ed8`＋金邊 |
| **右** | 你的**右手**＝人 | 青綠 `#0d9488`＋淺邊 |
| **右上** | 永生／目標 | 綠系 `#059669` |

讀圖方向（左→右）與學員雙手 **100% 同向、不鏡像**。禁止「對面鏡像教練」視角。

---

## 2. 身體構圖與 7 大錨點

### 構圖模式

| mode | 用途 |
|------|------|
| `FULL` | 全身：軍裝／走路／地圖行進（引擎可 stub） |
| `HALF` | 半身：頭・肩・胸・腰（約 3:16／主禱文／信經預設） |
| `CLOSEUP` | 手部特寫 |

### 錨點

`HEAD`（正／左右轉／仰／低）· `HAND_L` · `HAND_R` · `CHEST` · `WAIST` · `FEET`（站穩／前後步／行走）

### 手形（HAND shape）

| id | 含義 |
|----|------|
| `open` | 攤掌舉起 |
| `hold_sin` | 捧紅色罪書重擔 |
| `join` | 雙手相接 |
| `cross` | 雙臂平伸＋中央暖光十字架 |
| `pray` | 合十 |
| `point` | 指向 |
| `rise` | 並合向上抬升 |

---

## 3. 空間九宮格＋景深＋流向

### 九宮格（固定命名）

```
TL  TC  TR
ML  MC  MR
BL  BC  BR
```

### 景深

`near` / `mid` / `far`

### 動態流向箭頭

| token | 含義 |
|-------|------|
| `rise` ↑ | 上升 |
| `drop` ↓ | 急墜 |
| `bounce_fail` ⤴⤵ | 自救撞壁（可標 3 次失敗） |
| `flow_r` → | 水平右移 |
| `arc_down` ↘ | 弧線俯就 |
| `toss` ↗ | 拋棄／拋出 |
| `turn_180` ↻ | 轉身 |

---

## 4. 地圖＋人物場景（OT／NT 百步預留）

1. **底層**：簡化聖地輪廓與地標（如拿撒勒→耶路撒冷、紅海）  
2. **中層**：虛線路線箭頭  
3. **前景**：人物動作（本規格之 HAND／流向）

網頁首版以 `HALF` 動作舞台為主；地圖層後續擴充。

---

## 5. Pack 欄位（additive）

放在 `proto_content.kinetic_steps`（不動既有必填鍵）：

```json
{
  "id": "k10-01",
  "mode": "half",
  "left": { "cell": "TL", "shape": "open" },
  "right": { "cell": "TC", "shape": "open", "dim": true },
  "flows": [{ "type": "rise" }],
  "props": { "cross": false, "sinBook": false, "eternal": false },
  "labels": {
    "left": { "zh-Hant": "神", "en": "God", "vi": "Chúa", "id": "Allah" },
    "right": { "zh-Hant": "人", "en": "Human", "vi": "Người", "id": "Manusia" }
  },
  "cue": { "zh-Hant": "…", "en": "…", "vi": "…", "id": "…" }
}
```

**外語規則**：SVG 標籤必須走四語物件；外語頁可 `showLabels: false` 僅靠顏色，確保中文殘留 &lt; 5%。

---

## 6. 四媒材統一 Prompt 模板

### ① 課堂文字口令

`[步次] · 左手／右手 · 手形 · 流向 · 一句經文／教理`

### ② 網頁 SVG JSON

即 `kinetic_steps` → `B100KineticStage.render(svg, step, { lang, showLabels })`

### ③ 靜態 AI 生圖（無字教育插畫）

- 視角 A；半身輪廓淡灰；左藍右手青綠；**畫面內零文字**  
- 風格：清晰教學插畫、柔和光、適合投影

### ④ 6–8 秒動態短片

- 固定機位、半身構圖、單步一鏡或 2–3 鏡切  
- 僅肢體流動；字幕由外部平台／課頁疊加

---

## 7. 跨平台獨立萬用母頭（15 行 · 可整段複製）

```
You are generating Bible teaching gesture media for Bible100 (B100-KINETIC).
Camera: first-person SAME-DIRECTION view (NOT a mirror). Viewer's LEFT hand = God (deep blue #1d4ed8 + gold rim); RIGHT hand = Humanity (teal #0d9488). Eternal life marker sits UPPER-RIGHT when relevant.
Composition: waist-up HALF body silhouette in soft gray as reference; clear left/right forearm + open palm vectors (not abstract circles).
Hands may: open, join, hold a small red "sin book", stretch into a cross pose with warm central cross glow, rise together, or pray.
Show motion with dashed arrows: rightward flow, drop down, failed bounce-up x3, arc-down rescue, toss-away, rise to upper-right.
NO text, letters, captions, or watermarks inside the image/video frame. Text is added later in the LMS.
Style: clean educational illustration, soft light, high clarity for classroom projection, culturally respectful Christian teaching (not cartoon slapstick).
Keep background simple (soft sky / room wash); focus on torso + arms.
Do not reverse left/right. Do not put God on the right.
Output must work for ZH/EN/VI/ID classrooms with the same image.
If a short clip: 6–8 seconds, locked camera, one gesture phrase, smooth ease-in/out.
```

---

## 8. 匯出

`python scripts/export_media_prompts.py --file languages/interactive/t4/packs/T4-T1-L1_study_pack.json`  
→ `docs/media_prompts/T4-T1-L1_prompts.md`
