# -*- coding: utf-8 -*-
"""Re-render T2/T3/T4-L1 from A_PILLAR (SVG coaches + galleries)."""
from __future__ import annotations

import importlib.util
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent


def main() -> None:
    path = SCRIPTS / "gen_t4_thick_shell.py"
    spec = importlib.util.spec_from_file_location("gen_t4_thick_shell", path)
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader
    spec.loader.exec_module(mod)
    for cfg in mod.A_PILLAR:
        out = mod.OUT / f"{cfg['id']}.html"
        out.write_text(mod.render(cfg), encoding="utf-8")
        print("thickened", out.name, "thumbs", len(cfg.get("thumbs") or []))


if __name__ == "__main__":
    main()
