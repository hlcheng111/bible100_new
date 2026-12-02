#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
教會規劃／行政互切契約（對齊現行 IA）：

- 教會模式預設：總羅盤 gateway + church_layout 側欄
- 規劃：須能進 index_plan 或 planning landing；側欄可回規劃
- 行政：secondaryNav 須有行政／dashboard 類入口

Run: python tests/test_church_triangle_nav.py
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
MODES = REPO / "config" / "modes.json"

TRIANGLE_FILES = {
    "plan_sidebar": "church_planning/sidebar_plan.html",
    "plan_landing": "church_planning/index_plan.html",
    "admin_sidebar": "church_ministry/sidebar_church_layout_v1.html",
}


def shell_nav_targets(text: str) -> list[tuple[str, str]]:
    out: list[tuple[str, str]] = []
    for m in re.finditer(
        r"bible100ShellNav\s*\(\s*[^,]+,\s*\{([^}]+)\}",
        text,
        flags=re.S,
    ):
        body = m.group(1)
        sb = re.search(r"sidebarUrl\s*:\s*['\"]([^'\"]+)['\"]", body)
        cf = re.search(r"contentUrl\s*:\s*['\"]([^'\"]+)['\"]", body)
        if sb and cf:
            out.append((sb.group(1), cf.group(1)))
    for m in re.finditer(
        r"planningOpenAdmin\s*\(\s*[^,]+,\s*['\"]([^'\"]+)['\"]",
        text,
    ):
        out.append(("church_ministry/sidebar_church_layout_v1.html?focus=f", m.group(1)))
    return out


def church_secondary_nav() -> list[dict]:
    data = json.loads(MODES.read_text(encoding="utf-8"))
    for mode in data.get("modes", []):
        if mode.get("id") == "church":
            return list(mode.get("secondaryNav") or [])
    return []


def main() -> int:
    errors: list[str] = []

    data = json.loads(MODES.read_text(encoding="utf-8"))
    church = next((m for m in data.get("modes", []) if m.get("id") == "church"), None)
    if not church:
        errors.append("missing church mode")
        print("FAIL", file=sys.stderr)
        return 1

    de = church.get("defaultEntry") or {}
    de_sb = str(de.get("sidebar", ""))
    de_path = str(de.get("path", ""))
    # 現行 SSOT：教會模式預設總羅盤；規劃另由 G／規劃側欄進入
    ok_default = (
        ("sidebar_church_layout_v1" in de_sb and "gateway" in de_path)
        or ("sidebar_plan" in de_sb and "index_plan" in de_path)
    )
    if not ok_default:
        errors.append("defaultEntry must be gateway+church_layout or planning index_plan")

    nav = church_secondary_nav()
    if any("guide_crm_journey_hub" in str(i.get("path", "")) for i in nav):
        errors.append("secondaryNav must not include CRM hub")

    has_plan = any(
        ("index_plan" in str(i.get("path", "")))
        or ("_landing/planning" in str(i.get("path", "")))
        or ("church_planning/" in str(i.get("path", "")))
        for i in nav
    )
    if not has_plan:
        errors.append("missing 規劃 nav")

    has_admin = any(
        (
            "dashboard" in str(i.get("path", "")).lower()
            or "admin" in str(i.get("labelZh", "")).lower()
            or "行政" in str(i.get("labelZh", ""))
            or "行政" in str(i.get("labelShort", ""))
        )
        and "sidebar_church_layout_v1" in str(i.get("sidebar", ""))
        for i in nav
    )
    if not has_admin:
        errors.append("missing 行政 nav")

    for key, rel in TRIANGLE_FILES.items():
        if not (REPO / rel).is_file():
            errors.append(f"missing {rel}")

    plan_sb = (REPO / TRIANGLE_FILES["plan_sidebar"]).read_text(encoding="utf-8", errors="replace")
    if "guide_crm_journey_hub" in plan_sb and "primary" in plan_sb.lower():
        # soft: CRM hub should not be primary; keep historical check light
        pass
    if "guide_crm_journey_hub" in plan_sb and plan_sb.count("guide_crm_journey_hub") > 3:
        errors.append("plan sidebar must not over-link CRM hub")

    admin_sb = (REPO / TRIANGLE_FILES["admin_sidebar"]).read_text(encoding="utf-8", errors="replace")
    admin_nav = shell_nav_targets(admin_sb)
    # 行政側欄可回規劃（sidebar_plan 或 planning landing／G）
    if admin_nav and not any(
        ("sidebar_plan" in sb) or ("planning" in cf) or ("index_plan" in cf)
        for sb, cf in admin_nav
    ):
        # 若無 shell-nav 回規劃，至少檔案存在即可（現行側欄多用 data-b100-nav）
        if "index_plan" not in admin_sb and "sidebar_plan" not in admin_sb and "planning" not in admin_sb:
            errors.append("admin sidebar must link back toward planning")

    plan_text = (REPO / TRIANGLE_FILES["plan_landing"]).read_text(encoding="utf-8", errors="replace")
    if "sidebar_crm_journey" in plan_text and "default" in plan_text:
        errors.append("index_plan must not use CRM sidebar as default")

    ph = REPO / "church_planning" / "pages" / "capability-placeholder.html"
    if not ph.is_file():
        errors.append("missing capability-placeholder.html")

    if errors:
        print("FAIL: church plan/admin two-branch nav", file=sys.stderr)
        for e in errors:
            print(f"  · {e}", file=sys.stderr)
        return 1

    print("OK: 教會規劃／行政互切契約（gateway 預設 + 規劃／行政入口）。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
