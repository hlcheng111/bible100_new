# -*- coding: utf-8 -*-
"""Clone L2 builder then patch identity fields for L3 / L4 (temporary scaffold).

After this, proto widgets + reading_i18n still need lesson-specific content
via _fill_t3_l3_content.py / _fill_t3_l4_content.py.
"""
from __future__ import annotations

from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent
SRC = (SCRIPTS / "build_t3_l2_study_pack.py").read_text(encoding="utf-8")


def patch_l3(s: str) -> str:
    s = s.replace("T4-T3-L2", "T4-T3-L3")
    s = s.replace(
        "God the Father Almighty, Maker",
        "Incarnation to Cross",
    )
    s = s.replace(
        'KEYS = ("1:1:1", "5:6:4", "45:11:36", "47:6:18")',
        'KEYS = ("40:1:21", "43:1:14", "50:2:8", "23:53:5")',
    )
    s = s.replace(
        '"我信上帝，全能的父，創造天地的主"',
        '"我信我主耶穌基督：從降生到十架"',
    )
    s = s.replace(
        '"I Believe in God the Father Almighty, Maker of Heaven and Earth"',
        '"I Believe in Jesus Christ: From the Virgin Birth to the Cross"',
    )
    s = s.replace(
        '"Tôi Tin Đức Chúa Trời Toàn Năng Là Cha, Đấng Dựng Nên Trời Đất"',
        '"Tôi Tin Chúa Giê-xu Christ: Từ Giáng Sinh Đến Thập Tự"',
    )
    s = s.replace(
        '"Aku Percaya kepada Allah, Bapa yang Mahakuasa, Khalik Langit dan Bumi"',
        '"Aku Percaya kepada Yesus Kristus: Dari Kelahiran sampai Salib"',
    )
    s = s.replace(
        'scripture_from_key(verses, "1:1:1")',
        'scripture_from_key(verses, "40:1:21")',
    )
    s = s.replace(
        'gallery=["../../images/t4/t3/v3/v3_s009_gestures_1.jpg"],',
        'gallery=["../../images/t4/t3/v3/v3_s009_gestures_1.jpg", "../../images/t4/t3/v3/v3_s010_gestures_2.jpg"],',
    )
    s = s.replace('"root_desk"', '"nativity_cross"')
    s = s.replace('"names_cards"', '"name_cards"')
    s = s.replace("b100_t3_l2_", "b100_t3_l3_")
    s = s.replace("t3l2-", "t3l3-")
    return s


def patch_l4(s: str) -> str:
    s = s.replace("T4-T3-L2", "T4-T3-L4")
    s = s.replace(
        "God the Father Almighty, Maker",
        "Risen Ascended Coming to Judge",
    )
    s = s.replace(
        'KEYS = ("1:1:1", "5:6:4", "45:11:36", "47:6:18")',
        'KEYS = ("46:15:20", "44:1:11", "58:7:25")',
    )
    s = s.replace(
        '"我信上帝，全能的父，創造天地的主"',
        '"復活、升天、再來與審判"',
    )
    s = s.replace(
        '"I Believe in God the Father Almighty, Maker of Heaven and Earth"',
        '"Risen, Ascended, Coming Again to Judge"',
    )
    s = s.replace(
        '"Tôi Tin Đức Chúa Trời Toàn Năng Là Cha, Đấng Dựng Nên Trời Đất"',
        '"Sống Lại, Lên Trời, Tái Lâm và Phán Xét"',
    )
    s = s.replace(
        '"Aku Percaya kepada Allah, Bapa yang Mahakuasa, Khalik Langit dan Bumi"',
        '"Bangkit, Naik ke Surga, Datang Lagi untuk Menghakimi"',
    )
    s = s.replace(
        'scripture_from_key(verses, "1:1:1")',
        'scripture_from_key(verses, "46:15:20")',
    )
    s = s.replace(
        'gallery=["../../images/t4/t3/v3/v3_s009_gestures_1.jpg"],',
        'gallery=["../../images/t4/t3/v3/v3_s010_gestures_2.jpg"],',
    )
    s = s.replace('"root_desk"', '"curve_desk"')
    s = s.replace('"names_cards"', '"hope_cards"')
    s = s.replace("b100_t3_l2_", "b100_t3_l4_")
    s = s.replace("t3l2-", "t3l4-")
    return s


def main() -> None:
    (SCRIPTS / "build_t3_l3_study_pack.py").write_text(patch_l3(SRC), encoding="utf-8")
    (SCRIPTS / "build_t3_l4_study_pack.py").write_text(patch_l4(SRC), encoding="utf-8")
    print("wrote build_t3_l3_study_pack.py and build_t3_l4_study_pack.py scaffolds")


if __name__ == "__main__":
    main()
