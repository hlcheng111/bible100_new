# Sidebar IA 契约 V1（B100 Sidebar Kit）

> **版本**：20261208s1e（診斷修復）  
> **開合**：頂1＝層1 全收；頂2＝只開一區；層2／3 預設收；層3＝白底扁鏈  
> **G／AI**：跨模頁只換右欄，不 silent 換側欄；工具總覽＝全站地圖另皮  

## 七模節奏變化表（S1d）

| 模組 | 側欄 | 名格 | 層1 分區色 |
|------|------|------|-----------|
| 教材 | `languages/index_cn.html` | 橙褐 | OT／NT／T4（T1–T3 子色） |
| 研讀 | `bible_study/sidebar.html` | 深藍 | track／tools／versions／commentary／geo／interlinear |
| 難題 | `qna/sidebar_landing.html` | 琥珀 | ask／bank（薄側） |
| 教會 | `sidebar_church_layout_v1` | 天空藍 | **A–H 成熟度碼**（金樣） |
| 樂以載道 | `sidebar_lexidao` | 近黑金 | 找／學／研究／主日／使用／工作坊＋層內間色 |
| 學校 | `school_management/sidebar.html` | 青綠 | home／workbench／graduation… |
| AI | `ai_tools/sidebar_lab.html` | 紫 | 會友／備課／事工… |

**標號統一（A–H vs emoji）：以後再整理。** 教會鎖定 A–H（治理／成熟度）；他模暫用領域名＋既有 emoji，**勿**強改頂2／他頁為 A–H，以免導航失聯。

## 一句話

**命名与 href 只写 SSOT；侧栏 HTML 只留空壳 + 渲染脚本；壳内有 sidebarFrame 则内容页不叠顶栏。**

## S0 行為鎖（2026-12-08）

| 動作 | 左欄 | 右欄 |
|------|------|------|
| **頂1** 點模組 | 該模 **層1 側欄**（分區可全收） | 該模 **L1 landing** |
| **頂2** 點分區 | 展開對應 **層2**（他區收） | 該區 **L2 landing** |
| **側欄點層2** | 展開層2 | 同 L2 landing（與頂2 一致） |
| **側欄點層3** | 標亮 | 功能頁（預設右欄 iframe） |

**皮（各模同一佈局）：** 色名格 → 本模搜尋 → 分區層1（可全收起）→ 層2／層3（層3 預設收）。  
字級主 **10px**／英 **7px**；標題 ≥2 詞；**禁**工程說明／路徑教學文案。  
連結預設右欄；僅外站／全螢幕工具新分頁。

## 字段契约（每项）

| 字段 | 必填 | 说明 |
|------|------|------|
| `id` | ✓ | 稳定 ID，供测试与 i18n |
| `label` | ✓ | 中文主标（可含 emoji／序号） |
| `en` | ✓ | 英文副标（小字，不拼 H1） |
| `href` | ✓* | 正式相对路径（*landing 可用 planPath） |
| `i18nKey` | 推荐 | 对接 `b100_chrome_i18n` / 4–6 语 |
| `primary` |  | 是否主路（左边线加粗） |
| `maturity` |  | `wip` / `demo` → 徽章 |
| `group` / `categories` |  | 二层 `details` + **N 项** 计数 |

## 三层结构

```
一层 sb-kit-zone / sb-kit-l1   → 大區（收＝白；開＝近黑＋淺金字）
二层 sb-kit-cat / sb-kit-l2    → 分類（米色＋左色條＋disclosure 三角）
三层 sb-kit-item / sb-kit-l3   → 扁細鏈（少邊框、少 padding）
```

### 教材模組（languages · 2026-12-08 拍板）

- **側欄只鎖 3 層認路**：區（T1–T4／OT／NT）→ 分類（主線／放射）→ 課項鏈。
- **課內 Tab**（standard／child／advance／appendix）＝教學層，**不算**側欄第 4 層。
- **OT／NT** 與 T4 **同一公式**；排程：**先完成 T4 再開工 OT／NT**。
- 四語＝換 `languages/{locale}/` 軌道，不是側欄多一層語言樹。

## 导航

- 同模块内：`data-b100-nav="content"` + 相对 `href`
- 跨模块：`data-b100-nav="module"` + `data-b100-sidebar` / `data-b100-content`
- **禁止** `href="#"` 作主链

## 多语（4–6 语）

1. SSOT 保留 `label` + `en`（zh-Hant + en 默认可读）
2. `i18nKey` → 渲染器输出 `data-i18n` + `data-i18n-bridge="1"`
3. 由 `js/b100_chrome_i18n.js` + 模块 pack 覆盖 vi/id/ch/ad
4. 表单与经文正文 **不** 走侧栏 i18n

## 新模块 checklist

- [ ] `js/<module>_menu_ssot.js`
- [ ] 侧栏 HTML 空 host + 载入 Kit CSS/JS
- [ ] landing 由 SSOT 渲染（可选）
- [ ] `tests/test_<module>_sidebar_contract.py`
- [ ] Hub 注册 `config/modules.json`（hub_sidebar + hub_content）

## 相关

- `docs/governance/UNIFIED_NAVIGATION.md`
- `js/g_do_admin_menu_ssot.js`（G Do 范例）
- `js/cm_b_menu_ssot.js`（CM B 范例）
