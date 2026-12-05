#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
監聽 hymn_management/docs/whatsapp_media/：偵測新 ZIP → 自動 --extract --zip → 重生頁面。

小白用法：雙擊 docs/whatsapp_media/start_watch.bat 一次（可放開機啟動），
之後只把 ZIP 丟進資料夾，不必再點 extract bat。

零第三方依賴（輪詢，不需 watchdog）。
"""
from __future__ import annotations

import logging
import subprocess
import sys
import time
from pathlib import Path

HYMN = Path(__file__).resolve().parents[1]
ROOT = HYMN.parent
WATCH_FOLDER = HYMN / "docs" / "whatsapp_media"
BUILD_SCRIPT = HYMN / "scripts" / "build_whatsapp_media_pages.py"
DONE_LIST = WATCH_FOLDER / ".processed_zips.txt"
LOG_FILE = WATCH_FOLDER / "zip_watch.log"
POLL_SEC = 2.0
STABLE_ROUNDS = 4
STABLE_INTERVAL = 0.5


def setup_log() -> None:
    WATCH_FOLDER.mkdir(parents=True, exist_ok=True)
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s",
        handlers=[
            logging.FileHandler(LOG_FILE, encoding="utf-8"),
            logging.StreamHandler(sys.stdout),
        ],
    )


def load_processed() -> set[str]:
    if not DONE_LIST.is_file():
        return set()
    return {ln.strip() for ln in DONE_LIST.read_text(encoding="utf-8").splitlines() if ln.strip()}


def mark_done(name: str) -> None:
    with DONE_LIST.open("a", encoding="utf-8") as f:
        f.write(name + "\n")


def is_stable(fp: Path) -> bool:
    if not fp.is_file():
        return False
    prev = -1
    for _ in range(STABLE_ROUNDS):
        try:
            cur = fp.stat().st_size
        except OSError:
            return False
        if cur == prev and cur > 0:
            return True
        prev = cur
        time.sleep(STABLE_INTERVAL)
    return False


def run_pipeline(zip_path: Path) -> None:
    logging.info("===== 處理 %s =====", zip_path.name)
    cmd = [
        sys.executable,
        str(BUILD_SCRIPT),
        "--extract",
        "--zip",
        str(zip_path),
    ]
    subprocess.run(cmd, cwd=str(ROOT), check=True)
    logging.info("完成 extract+regen：%s", zip_path.name)
    mark_done(zip_path.name)


def main() -> int:
    setup_log()
    logging.info("監聽：%s", WATCH_FOLDER)
    logging.info("把 ZIP 丟進上述資料夾即可自動抽取（Ctrl+C 結束）")
    seen_busy: set[str] = set()
    while True:
        processed = load_processed()
        try:
            zips = sorted(WATCH_FOLDER.glob("*.zip"), key=lambda p: p.stat().st_mtime)
        except OSError as e:
            logging.error("掃描失敗：%s", e)
            time.sleep(POLL_SEC)
            continue
        for zp in zips:
            if zp.name in processed or zp.name in seen_busy:
                continue
            if not is_stable(zp):
                logging.info("等候寫入完成：%s", zp.name)
                continue
            seen_busy.add(zp.name)
            try:
                run_pipeline(zp)
            except subprocess.CalledProcessError as e:
                logging.error("管線失敗 %s：%s", zp.name, e)
            except Exception as e:
                logging.error("未知錯誤 %s：%s", zp.name, e, exc_info=True)
            finally:
                seen_busy.discard(zp.name)
        time.sleep(POLL_SEC)


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except KeyboardInterrupt:
        logging.info("已停止監聽")
        raise SystemExit(0)
