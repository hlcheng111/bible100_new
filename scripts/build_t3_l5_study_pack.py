# -*- coding: utf-8 -*-
"""Build T4-T3-L5 study pack. Run: python scripts/build_t3_l5_study_pack.py"""
from _fill_t3_l5_l7_runtime import build_l5
from _t3_creed_common import load_canon_verses


def main() -> None:
    build_l5(load_canon_verses())


if __name__ == "__main__":
    main()
