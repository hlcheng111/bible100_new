# -*- coding: utf-8 -*-
"""Generate T4-T4-L2..L10 V2 armor pages. Run: python scripts/gen_t4_t4_armor_batch_v2_pages.py"""
from __future__ import annotations

import argparse

from _gen_t4_armor_page import generate_lesson


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--only", nargs="+", type=int, metavar="N", help="Lesson numbers 2-10")
    args = parser.parse_args()
    lessons = args.only if args.only else list(range(2, 11))
    for n in lessons:
        generate_lesson(n)
        print(f"Page L{n} OK")


if __name__ == "__main__":
    main()