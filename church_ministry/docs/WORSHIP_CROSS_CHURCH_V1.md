# 跨教會選配 V1（階段 4.1＋4.2）

> 對齊：`PRODUCT_ROADMAP.md`、`WORSHIP_FEEDBACK_REVIEW_POOL_V1.md`、`WORSHIP_WORK_ORDER_V1.md`  
> 頁面：`modules/worship/worship-cross-hub.html`  
> API：`js/ae_worship_cross_church.js`

## 憲法

1. **預設關閉**（`enabled: false`）。關閉＝階段 3 行為，跨堂入口僅見「未開放／已關閉」。  
2. 跨堂內容**不**自動改任何堂的 `CONTROLLED_VOCAB`／`link_map`／課文。  
3. 不共享完整本堂工單明細、同工通訊錄、聯絡方式。  
4. 只建議、手動確認；無全域統一調度。

## 本機鍵

| 鍵 | 用途 |
|----|------|
| `bible100_cross_church_v1` | `{ enabled, church_id, church_label }` |
| `worship_cross_review_pool_v1` | 4.1 去識別反饋共享池 |
| `worship_cross_help_board_v1` | 4.2 明示可跨堂求助的工單卡 |

說明：本機／單瀏覽器以「不同 `church_id`」模擬多堂；真雲端租戶日後另開契約，鍵名可沿用。

## 4.1 跨堂審核池

- 本堂反饋預設 `share_cross_church: false`。  
- 僅使用者勾選＋全域開關開 → 複製**去識別**摘要進跨堂池（去掉 submitter 稱呼等）。  
- 三角色（小白／神學／契約）審核結果＝`suggestion_note`；各堂自行決定是否採納進自己的審核／素材流程。  
- **禁止**一鍵寫入中央詞表／link_map。

## 4.2 跨堂互助

- 工單須 `allow_cross_help: true` 才發佈到互助板。  
- 外堂報名 → `applications[].status=applied` → **本堂主辦**手動 `confirmed`。  
- 不做全域人材庫；報名只帶 `church_id`／`church_label`／本地 `talent_id`（不傳電話）。

## 禁止

跨堂自動派工、無勾選外流、預設開開關、自動改中央庫、共享完整人員名單。
