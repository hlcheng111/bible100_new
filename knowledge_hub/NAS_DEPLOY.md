# NAS 部署與 Tailscale 遠端存取指南

無需將 5TB 檔案上傳至公有雲，只需在 NAS（Synology 群暉 / QNAP / TrueNAS）透過 Docker 啟動本服務，即可在區網與外出時安全使用。

## 1. 準備 `roots.json`（NAS 路徑對應）
在 NAS 上複製一份 `roots.json`，將各館藏區的 `"path"` 改為容器內掛載路徑（可參考 `"nas_hint"`）：
- `F_ARCHIVE` → `/volume1/archive/F`
- `C_WORKERS` → `/volume1/archive/100_無愧工人`
- `C_HYMNBOOK` → `/volume1/archive/诗歌本`

資料庫 `data/knowledge_hub.db` 直接從 Windows 複製過去即可，**不需重新編目**。

## 2. 啟動 Docker 容器（含 `--token` 密碼鎖）
1. 修改 `docker-compose.yml` 中的 `KNOWLEDGE_HUB_TOKEN` 為強密碼。
2. 確認 `volumes` 掛載路徑與你的 NAS 共享資料夾一致（建議設 `:ro` 唯讀）。
3. 執行：
   ```bash
   docker compose up -d --build
   ```

## 3. 區網與外出（Tailscale）存取
- **家中區網**：瀏覽器開啟 `http://<NAS區網IP>:8787/?token=你的密碼`（或將 Token 填入請求標頭 `X-Hub-Token`）。
- **外出／教會講台**：在 NAS 與手機/筆電安裝 **Tailscale**（私人點對點內網，不開公網埠），連上後直接開 `http://<NAS的Tailscale_IP>:8787/?token=你的密碼`。
