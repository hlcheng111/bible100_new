---
name: bible100-safe-lock
description: >-
  Bible100 Safe-Lock：改新亡舊、隱藏寫入、跨批次丟狀態、並行覆蓋防護。
  Use when user mentions Safe-Lock、改新亡舊、亡舊、manifest 覆蓋、整檔重寫 CSV、
  Gate Keeper、Sentinel、ALLOWED 清單、狀態丟失、並行 Agent 搶寫、SSOT 快照、
  或開批次任務要貼狀態防護鐵律。全文見 docs/governance/SAFE_LOCK_V1.md。
  Do NOT overwrite main .cursorrules; apply as task contract + optional future asset pipeline.
---

# Bible100 · Safe-Lock（狀態防護 SKILL）

> 給**批次改 SSOT／清單／未來資產 manifest** 用。  
> 完整大綱：`docs/governance/SAFE_LOCK_V1.md`  
> **禁止**把本套整包寫進主 `.cursorrules`。

---

## 何時啟用

- 一次改多個註冊表／CSV／JSON／導覽或媒體 registry  
- 用戶擔心「改新忘舊／狀態消失／並行互蓋」  
- 規劃資產庫 Gate Keeper／Sentinel（尚未落地前先給三鐵律）

**不必啟用：** 單純改一頁文案、單檔 UI、與 SSOT 無關的小修。

---

## 任務三鐵律（複製進 Prompt）

```
依 bible100-safe-lock：
1) 禁止未授權整檔重寫任何 SSOT；未明示 AUTHORIZE FULL REBUILD 不得全量覆蓋。
2) 開局宣告 ALLOWED 檔案（必要時到列／id）；清單外業務變更＝停工＋diff。
3) 真相＝git diff／測試／快照；記憶不當真相；結束必列實際改動路徑。
本輪 ALLOWED：________
不可丟：________
```

---

## Agent 行為清單

1. **開局**寫出 ALLOWED 清單；未列出則先問或只讀探查，不寫正式庫。  
2. **偏好逐段／逐鍵更新**；禁止「讀整份 → 重序列化整檔」當預設改法。  
3. **結束報告**必含：實際路徑、是否觸及清單外、建議回滾方式（若違規）。  
4. **並行**：未有獨立 Sentinel 腳本前，預設單線程寫入；最多討論「候選分開、合併單點」。  
5. **Commit／push**：仍遵守 `bible100-git-push`；用戶未明示則不擅自 commit。

---

## 四災難速查

| 代號 | 抓法 |
|------|------|
| A 改新亡舊 | diff 是否碰 ALLOWED 外業務欄 |
| B 隱藏寫入 | 報告路徑 vs 實際 diff 是否一致 |
| C 丟狀態／孤兒 | 檔↔庫雙向；非法狀態跳轉 |
| D 並行覆蓋 | 禁止多 Agent 直寫同一正式檔 |

---

## 階段（勿跳級）

| Phase | 內容 |
|-------|------|
| 1 今日 | 三鐵律 + 列路徑 + diff；本 Skill |
| 2 | 資產 manifest 就緒 → staging／patch／狀態機／Python Sentinel |
| 3 | 故障注入全過 → 可控並行（≤3、id 不重疊） |

詳見 `docs/governance/SAFE_LOCK_V1.md` §2–4。

---

## 與其他 Skill／規則

- 改新不忘舊四行鎖：`bible100-collaboration` §七  
- 一波一主題／驗收：`bible100-project-governance`、`PRODUCT_CONSTITUTION_V1`  
- Git 把關：`.cursor/rules/bible100-git-push.mdc`

## 刻意不做

- 不改主 `.cursorrules`  
- 不在本 Skill 回合擅自建立完整 `.workspace-staging`／跑 bootstrap（除非用戶本輪點名）  
- 不把 Grok Build「能並行」解讀成「可多寫手直改正式庫」
