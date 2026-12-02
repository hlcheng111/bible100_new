# Bible100 · Safe-Lock v1（狀態防護大綱）

> **狀態**：記錄在案 · 可查可用  
> **生效方式**：任務 Prompt ／ Skill `bible100-safe-lock`；**不**覆寫主 `.cursorrules`  
> **日期**：2026-12-02（Asia/Hong_Kong）

---

## 0. 這份文件是什麼

把「改新亡舊、隱藏寫入、跨批次丟狀態、並行覆蓋」收成**領域狀態防護契約**。

| 是 | 不是 |
|----|------|
| 任務級鐵律 + 未來資產庫大綱 | Grok Build 開箱自動防護 |
| Git + 檔案快照 +（未來）腳本 Sentinel 為真相 | 靠 Agent 聊天記憶當真相 |
| 可掛在獨立流水線／窄規則 | 全域改寫 `.cursorrules` |

**現況註記（bible100_new）：** 本倉尚無 `assets/infographic/manifest.csv`／`glossary-master.json` 那套 Atom 流水線。今日適用對象＝任何 SSOT 註冊表、CSV／JSON 清單、導覽／媒體 registry。完整 Gate Keeper 集群等**真有資產 manifest 庫**再啟用 Phase 2+。

---

## 1. 任務級三條鐵律（今日即可貼進任務）

```
SAFE-LOCK · 任務三鐵律（每輪必帶）

1) 禁止未授權整檔重寫任何 SSOT（CSV／JSON 註冊表／manifest）。
   未明示「AUTHORIZE FULL REBUILD, ACCEPT HISTORY LOSS」＝禁止全量覆蓋。

2) 開局宣告 ALLOWED 清單（檔案路徑，必要時到列／asset_id）。
   超出清單的業務欄位變更＝改新亡舊 → 停工 → 出示 diff → 回滾或請人決。

3) 真相＝ git diff／既有測試／檔案快照；Agent 記憶與摘要不當真相。
   改完必列「實際改動路徑」；有隱藏變更＝違規。
```

### 災難對照（背這四個名字即可）

| 代號 | 名稱 | 一句話 |
|------|------|--------|
| A | 改新亡舊 | 只准改清單內；清單外業務欄被改＝CRITICAL |
| B | 自我改了自己不知道 | 無預告寫入／報告漏列＝未授權篡改 |
| C | 跨批次丟狀態／孤兒 | 檔在庫無、庫有檔無、非法狀態跳轉 |
| D | 並行競爭覆蓋 | 子任務只出候選；正式合併單點；禁多寫手直改正式庫 |

---

## 2. 大綱（完整 Safe-Lock 架構 · 待資產庫就緒再落地）

### Layer 0 · Git 回滾底線

- 突變前：還原點（commit 或 stash；**須使用者明示可 commit** 才做正式 commit）
- 驗證失敗：回滾到還原點，輸出事故說明
- 與 `bible100-git-push` 對齊：未授權不得擅自 push；restore point 以本機／任務約定為準

### Layer 1 · 正式庫 vs Staging

```
正式真理源（唯 Gate Keeper／人類可寫）
  …/manifest 或既有 SSOT 路徑

.workspace-staging/          # 可選；資產流水線啟用時建立
  patches/ snapshots/ leases/ audit-reports/

.sentinel/                   # 可選；獨立稽核輸出
  invariant-check-last.json
  orphan-inventory.csv
  violation-log.csv
```

- Worker：**唯讀**正式庫 → 只輸出 patch／候選  
- Gate Keeper：**唯一**合併寫入正式庫

### Layer 2 · Row 級指紋 + CAS（資產庫用）

未來 manifest 列建議欄：`version_numeric`、`content_checksum`、`lease_holder`、`patch_source`…  
合併前比對 before 指紋；不符＝競爭，拒絕合併。  
並行僅允許 **allowed id 互不重疊**；初期上限 2～3 worker。

### Layer 3 · Sentinel 不變量（腳本優先於口頭）

檢查優先序：改新亡舊 → 孤兒正反查 → 狀態機 → checksum／版本倒退 → 跨批次指標消失 → 未宣告檔案變更 → stale lease。  
**長期目標**：獨立 Python Sentinel（第二陪審團），不單靠 Agent 自審。

### Layer 4 · Gate Keeper 五關

1. 租約／CAS  
2. 授權清單  
3. 合併前模擬稽核  
4. 高風險人工閘（神學／T1／atom_approved）  
5. 合併後再稽核；失敗則回滾

---

## 3. 落地階段（勿跳級）

| Phase | 做什麼 | 何時 |
|-------|--------|------|
| **1 今日** | 任務貼三鐵律；改完列路徑 + diff；一波一主題 | 任何 SSOT／多檔批次 |
| **2** | 真有資產 manifest 後：staging／patch 契約、狀態機表、獨立 Sentinel 腳本 | 資產庫開工當輪 |
| **3** | 故障注入 6 測全過後，才開可控並行（≤3、id 不重疊） | 連續多批無 CRITICAL |

**禁止：** 未建 Sentinel／未過注入測試就「幾十 Agent 並行寫正式庫」。

---

## 4. 故障注入（Phase 2+ 回歸）

1. 宣告只改 A，卻改 B → 必須攔截  
2. CAS 版本不符 → 必須攔截  
3. 非法狀態跳閘 → 必須攔截  
4. 宣告改一筆卻整檔重寫 → 必須攔截  
5. 孤兒／缺檔 → 必須列出  
6. 重複／過期租約 → 必須攔截  

任一漏網＝規則／腳本缺口，修完再跑生產批次。

---

## 5. 口訣（可貼任務結尾）

```
TRUTH = GIT + SNAPSHOT + (PATCH LOG).
AGENT MEMORY IS NOT TRUTH.
NO FULL SSOT REWRITE WITHOUT EXPLICIT HUMAN AUTHORIZATION.
OUTSIDE ALLOWED LIST = DESTROY OLD DATA → STOP.
```

---

## 6. 相關入口

| 用途 | 路徑 |
|------|------|
| 本大綱（SSOT 文件） | `docs/governance/SAFE_LOCK_V1.md` |
| Agent Skill | `.cursor/skills/bible100-safe-lock/SKILL.md` |
| 改新不忘舊（合作默契） | `.cursor/skills/bible100-collaboration/SKILL.md` §七 |
| Git 提交把關 | `.cursor/rules/bible100-git-push.mdc` |
| 產品一波一主題 | `docs/governance/PRODUCT_CONSTITUTION_V1.md` |

**刻意不做（本輪）：** 改主 `.cursorrules`；建立 `.workspace-staging` 實目錄；實作 Sentinel Python；部署完整 `.grok/rules`。
