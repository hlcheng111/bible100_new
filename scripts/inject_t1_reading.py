# -*- coding: utf-8 -*-
"""相容入口：等同 `python scripts/inject_curriculum_reading.py --track t1`。

新工作請直接用 inject_curriculum_reading.py（--track t1|t2|t3|t4|all）。
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from inject_curriculum_reading import inject_all as _inject_all, main  # noqa: E402


def inject_all(check: bool = False) -> int:
    return _inject_all(check=check, track="t1")


if __name__ == "__main__":
    sys.exit(main(default_track="t1"))
