# 崇拜工單與聖詩裝備 V1（階段 3.3）

> 對齊：`PRODUCT_ROADMAP.md`、`smart_ministry/docs/SMART_MINISTRY_DATA_RULES.md`  
> 人員主鍵：`talent_id`＝`member_id`（Smart Ministry canonical）  
> 頁面：`smart_ministry/worship_workbench.html`

## 邊界

- 人材／工單寫入 **`bible100_smart_ministry_main`**，不寫樂以載道中央庫。  
- 跨模組只傳 `member_id`／`plan_id`／`scene_id`／詞表 id。  
- **建議候選＋報名**；確認指派由策劃手動；不強制排班。  
- 工單頁不新開公開通訊錄。

## 聖詩裝備

`assessments[]` 中 `type: "hymn_equipment"`（每位 talent 邏輯上一筆，API 覆寫）。

`payload`：`roles[]`、`theme_ids[]`、`season_ids[]`、`available_slots[]`、`difficulty_max`、`unit_done[]`、`notes`  
角色建議碼：`song_leader`｜`pianist`｜`choir_director`｜`hymn_teacher`｜`organist`  
時段碼：`sunday_am`｜`sunday_pm`｜`saturday`｜`weekday_eve`｜`flexible`（建議人選會對工單 `when` 文字）

## 工單

集合：`worship_work_orders[]`  
狀態：`open`｜`filled`｜`closed`｜`cancelled`  
報名：`signups[].status`＝`applied`｜`confirmed`｜`withdrawn`  
確認後才寫入 `assignee_talent_ids`。  
選配（階段 4.2）：`allow_cross_help`（預設 false）→ 經跨教會開關發佈至 `worship_cross_help_board_v1`（見 `WORSHIP_CROSS_CHURCH_V1.md`）。

### 詩單綁定與本場資源（接線 V1 · 階段一）

- UI：`smart_ministry/worship_workbench.html` 以 `WorshipSundayPlan.listPlans()` 下拉選 `plan_id`（亦可事後綁定既有工單）。未綁定則**不顯示**資源卡。
- 查詢參數（契約鍵仍以 `plan_id` 為準；別名並行）：
  - `plan_id`＝`worship_set_id`（同值）
  - `work_order_id`（若已建立工單）
  - `crm_from=workbench`
- 資源卡分組：🎤唱／📖懂／💛活／🤝服／📋團隊與主日桌／🎓工作坊。多數標 **「僅入口」**（有連結＋參數，不冒充自動預載）。
- **不做（本輪）**：目標頁依參數自動載入本場聖詩／短稿；固定側欄塞滿願景；未綁定時仍堆資源連結。

## API（SmartMinistryCanonical）

`getHymnEquipment`／`saveHymnEquipment`／`listHymnEquipmentAll`  
`createWorshipWorkOrder`／`saveWorshipWorkOrder`／`listWorshipWorkOrders`  
`signupWorshipWorkOrder`／`setSignupStatus`／`suggestForWorshipWorkOrder`
