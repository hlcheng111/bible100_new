# -*- coding: utf-8 -*-
"""Build T4-T4-L1 study pack + thin reading i18n.

Run:
  python scripts/build_t4_l1_study_pack.py
"""
from __future__ import annotations

import html as _html

from _t4_armor_common import (
    base_pack_shell,
    load_canon_verses,
    q,
    safety_appendix_common,
    scripture_from_key,
    write_pack,
    write_reading_i18n,
)
from _t4_parity_packs import ARMOR, GALLERY, IMG_FIVE, LESSONS, _DRAFT

UNIT_ID = "T4-T4-L1"
HERO = IMG_FIVE
KEYS = ("49:6:10", "49:6:11", "49:6:13")

WORSHIP_BY_STEP = {
    0: q(
        "宣召：承認力量從主來（弗 6:10）",
        "Call to Worship: strength from the Lord (Eph 6:10)",
        "Kêu gọi thờ phượng: sức từ Chúa (Eph 6:10)",
        "Panggilan ibadah: kuasa dari Tuhan (Ef 6:10)",
    ),
    7: q(
        "祝福差遣：穿好裝備回到一週的生活（弗 6:13）",
        "Benediction & sending: armored for the week (Eph 6:13)",
        "Chúc phúc & sai phái: mang giáp vào tuần mới (Eph 6:13)",
        "Berkat & pengutus: berperlengkapan untuk minggu (Ef 6:13)",
    ),
}

WORSHIP_DEFAULT = q(
    "讀經證道：領受真理、救恩與神的話",
    "Scripture & sermon: receive truth, salvation, and God's Word",
    "Đọc Kinh Thánh & giảng: lãnh lẽ thật, cứu rỗi và Lời Đức Chúa Trời",
    "Pembacaan Alkitab & khotbah: menerima kebenaran, keselamatan, dan Firman Allah",
)

# Per-step teaching lines (AI draft EN/VI/ID — badges mark review in translation_policy)
STEP_COPY: list[tuple[dict, dict]] = [
    (
        q(
            "先站穩：力量從主來，不是靠自己。",
            "Stand firm first: strength is from the Lord, not self-powered effort.",
            "Đứng vững trước: sức từ Chúa, không phải tự sức mình.",
            "Berdiri teguh dulu: kuasa dari Tuhan, bukan usaha sendiri.",
        ),
        q(
            "保羅先說「要靠著主」，才說「要穿戴」；力量的來源在主。",
            "Paul says 'be strong in the Lord' before 'put on'—power flows from God.",
            "Phao-lô nói 'mạnh trong Chúa' trước 'mặc giáp'—quyền năng từ Chúa.",
            "Paulus bilang 'kuat di dalam Tuhan' sebelum 'kenakan'—kuasa dari Allah.",
        ),
    ),
    (
        q(
            "頭：救恩頭盔——守住思想與身份。",
            "Head: helmet of salvation guards thought and identity.",
            "Đầu: mão cứu rỗi giữ tư tưởng và danh tính.",
            "Kepala: ketopong keselamatan menjaga pikiran dan identitas.",
        ),
        q(
            "頭盔保護什麼？思想與身份：我是屬基督的人。",
            "What does it guard? Mind and identity: I belong to Christ.",
            "Bảo vệ gì? Tư tưởng và danh tính: tôi thuộc về Christ.",
            "Melindungi apa? Pikiran dan identitas: aku milik Kristus.",
        ),
    ),
    (
        q(
            "胸：公義護心鏡——護住心與良心。",
            "Chest: breastplate of righteousness protects heart and conscience.",
            "Ngực: giáp công bình che tim và lương tâm.",
            "Dada: pelindung kebenaran melindungi hati dan hati nurani.",
        ),
        q(
            "護心鏡保護什麼？心與良心；靠基督的義，不靠表現。",
            "It guards heart and conscience—Christ's righteousness, not performance.",
            "Che gì? Tim và lương tâm—công bình của Christ, không phải thành tích.",
            "Melindungi hati dan nurani—kebenaran Kristus, bukan prestasi.",
        ),
    ),
    (
        q(
            "腰：真理帶子——繫緊整套裝備。",
            "Waist: belt of truth buckles the whole armor together.",
            "Eo: đai lẽ thật buộc chặt cả bộ giáp.",
            "Pinggang: sabuk kebenaran mengikat seluruh perlengkapan.",
        ),
        q(
            "為什麼帶子要束緊？真理把整套裝備固定好，不鬆散、不雙重標準。",
            "Truth holds every piece in place—no loose living or double standards.",
            "Vì sao thắt chặt? Lẽ thật giữ mọi món vững, không hai mặt.",
            "Mengapa kencang? Kebenaran memegang semua bagian, tanpa standar ganda.",
        ),
    ),
    (
        q(
            "腳：平安福音鞋——站得穩，也預備走路。",
            "Feet: shoes of the gospel of peace—steady and ready to walk.",
            "Chân: giày Tin Lành bình an—đứng vững và sẵn sàng đi.",
            "Kaki: sepatu injil damai—teguh dan siap melangkah.",
        ),
        q(
            "鞋是預備做什麼？預備走路，把平安的福音帶出去。",
            "Shoes prepare us to walk and carry the gospel of peace outward.",
            "Giày để làm gì? Để đi và mang Tin Lành bình an ra ngoài.",
            "Sepatu untuk apa? Berjalan membawa injil damai ke luar.",
        ),
    ),
    (
        q(
            "左手：信心盾牌——擋住火箭。",
            "Left hand: shield of faith extinguishes flaming arrows.",
            "Tay trái: khiên đức tin chặn tên lửa.",
            "Tangan kiri: perisai iman memadamkan anak panah.",
        ),
        q(
            "盾牌擋什麼？那惡者的火箭：謊言、控告、突然的打擊。",
            "It blocks the evil one's arrows—lies, accusation, sudden blows.",
            "Chặn gì? Tên lửa của kẻ ác—nói dối, vu khống, đòn bất ngờ.",
            "Menangkal apa? Anak panah si jahat—kebohongan, tuduhan, serangan mendadak.",
        ),
    ),
    (
        q(
            "右手：聖靈寶劍——用神的話回應謊言。",
            "Right hand: sword of the Spirit—the Word answers lies.",
            "Tay phải: gươm Thánh Linh—Lời Chúa đáp nói dối.",
            "Tangan kanan: pedang Roh—Firman menjawab kebohongan.",
        ),
        q(
            "寶劍攻擊的是誰？謊言與試探，不是人。",
            "The sword strikes deception and temptation, never people.",
            "Gươm tấn công gì? Nói dối và cám dỗ, không phải người.",
            "Pedang menyerang apa? Kebohongan dan pencobaan, bukan manusia.",
        ),
    ),
    (
        q(
            "全身穿好：靠著聖靈多方禱告。",
            "Fully dressed: pray in the Spirit on all occasions.",
            "Mặc trọn: cầu nguyện trong Thánh Linh mọi lúc.",
            "Kenakan lengkap: berdoa dalam Roh pada segala waktu.",
        ),
        q(
            "穿好以後做什麼？靠著聖靈常常禱告，也為眾聖徒祈求。",
            "After arming, keep praying in the Spirit for all the saints.",
            "Sau khi mặc xong? Tiếp tục cầu nguyện và cầu cho các thánh đồ.",
            "Setelah berperlengkapan? Terus berdoa dan berdoa bagi orang kudus.",
        ),
    ),
]


def _armor_positions() -> list[dict]:
    lesson = LESSONS["T4-T4-L1"]
    positions: list[dict] = []
    for idx, step in enumerate(lesson["steps"]):
        ar = step["_armor"]
        zh, gesture, en_g, vi_g, _pos = ARMOR[ar]
        worship = WORSHIP_BY_STEP.get(ar, WORSHIP_DEFAULT)
        creed, join = STEP_COPY[idx]
        positions.append(
            {
                "id": f"s{ar}",
                "icon": "🦶" if ar == 0 else "🛡️",
                "badge": q(f"第 {ar} 步", f"Step {ar}", f"Bước {ar}", f"Langkah {ar}"),
                "label": q(zh, en_g, vi_g, en_g),
                "creed": creed,
                "steps": q(gesture, en_g, vi_g, en_g),
                "worship": worship,
                "join": join,
            }
        )
    return positions


def _quiz_pack() -> list[dict]:
    raw = _DRAFT[1]["quiz"]
    items = []
    keys = ("49:6:12", "49:6:11", "49:6:17", "49:6:14", "49:6:10")
    for i, row in enumerate(raw):
        question, opts, ans, tip = row
        options_zh = list(opts)
        options_en = [
            [
                "People who offend me",
                "Not flesh and blood; rulers of darkness",
                "The government",
                "My family",
            ],
            ["3 guard · 3 attack", "5 guard · 1 attack", "All attack", "All guard"],
            ["Human eloquence", "The Word of God", "Correct opinions", "Anger"],
            ["Waist–chest–feet–shield–head–sword", "Head–chest–waist–feet–shield–sword", "Feet to head", "Any order"],
            ["Self-effort", "Put on Christ", "Memorize only", "Defeat others"],
        ][i]
        options_vi = options_en[:]
        options_id = options_en[:]
        items.append(
            {
                "id": f"t4l1-q{i + 1}",
                "verse_key": keys[i],
                "question": q(
                    question,
                    [
                        "Who is our battle against according to Ephesians 6:12?",
                        "How many pieces guard vs. attack?",
                        "What is the only attacking sword?",
                        "Which order do we use in class?",
                        "Putting on the armor equals what?",
                    ][i],
                    [
                        "Đối tượng chiến đấu trong Eph 6:12 là gì?",
                        "Bao nhiêu món phòng, bao nhiêu món tấn công?",
                        "Gươm tấn công duy nhất là gì?",
                        "Thứ tự nào dùng trên lớp?",
                        "Mặc giáp nghĩa là gì?",
                    ][i],
                    [
                        "Lawan siapa menurut Efesus 6:12?",
                        "Berapa perlindung vs. serangan?",
                        "Pedang serangan satu-satunya?",
                        "Urutan mana di kelas?",
                        "Mengenakan perlengkapan berarti apa?",
                    ][i],
                ),
                "options": {
                    "zh-Hant": options_zh,
                    "en": options_en,
                    "vi": options_vi,
                    "id": options_id,
                },
                "answer_index": ans,
                "explanation": q(
                    tip,
                    [
                        "We do not wrestle flesh and blood (Eph 6:12).",
                        "The 5+1 diagram in the source slides.",
                        "The sword of the Spirit is God's Word (Eph 6:17).",
                        "Body order for classroom gestures.",
                        "Put on Christ (Rom 13:14; slide 48).",
                    ][i],
                    tip,
                    tip,
                ),
            }
        )
    return items


def _gestures() -> list[dict]:
    rows = []
    for ar in range(8):
        zh, gesture, en_g, vi_g, _ = ARMOR[ar]
        rows.append(
            {
                "step": ar,
                "title": q(f"第 {ar} 步｜{zh}", f"Step {ar} · {en_g}", f"Bước {ar} · {zh}", f"Langkah {ar} · {en_g}"),
                "cue": q(gesture, en_g, "(草稿) " + vi_g, en_g),
                "verse_ref": "Eph 6:10–18",
                "desc": q(
                    "本課本建議・待校對；跟著亮起的人形部位做手勢。",
                    "Lesson gesture draft · follow the lit body map.",
                    "Động tác gợi ý · theo sơ đồ cơ thể.",
                    "Gerakan saran · ikuti peta tubuh.",
                ),
            }
        )
    return rows


def _reading_i18n(verses: dict) -> dict[str, dict[str, str]]:
    def vt(key: str, field: str) -> str:
        return _html.escape(verses[key][field], quote=False)

    def sec(title: str, p_en: str, p_vi: str, p_id: str) -> str:
        return (
            f'<section class="b100r-sec tone-plain"><h3>{_html.escape(title)}</h3>'
            f"<p>{p_en}</p></section>"
        )

    en_html = (
        "<h2>The Nature of the Battle &amp; the Whole Armor / L1 Stand Firm &middot; Lesson 1 of 10</h2>"
        + sec(
            "1. Opening: Not fighting people — stand like a firefighter",
            "Spiritual struggle is not wrestling people. God's full armor is firefighter gear: stand firm in the Lord, then put on six pieces — five defend, one attacks lies.",
            "Chiến đấu không phải với người; giáp đầy đủ như đồ cứu hỏa: đứng vững trong Chúa rồi mặc sáu món.",
            "Perjuangan rohani bukan melawan manusia; perlengkapan lengkap seperti pemadam: berdiri di Tuhan lalu kenakan enam bagian.",
        )
        + sec(
            "2. Sunday worship: putting on armor weekly",
            "Call to worship ↔ stand in the Lord; Scripture &amp; sermon ↔ receive each piece; benediction ↔ go armed into the week. (Follow your church.)",
            "Kêu gọi ↔ đứng trong Chúa; Kinh Thánh &amp; giảng ↔ lãnh từng món; chúc phúc ↔ mang giáp vào tuần. (Theo Hội Thánh bạn.)",
            "Panggilan ↔ berdiri di Tuhan; Alkitab &amp; khotbah ↔ terima tiap bagian; berkat ↔ bawa perlengkapan ke minggu. (Ikuti gereja Anda.)",
        )
        + sec(
            "3. Scripture context: four layers · five defend &amp; one attack",
            f"Battle is not against flesh (Eph 6:12). Armor is God's gift — put on Christ. Five defend; the sword of the Spirit is God's Word. Body order vs. Bible order both help.",
            "Không chống xác thịt (Eph 6:12). Giáp là quà của Chúa — mặc Christ. Năm phòng, một gươm là Lời Chúa.",
            "Bukan melawan darah dan daging (Ef 6:12). Perlengkapan anugerah Allah — kenakan Kristus. Lima lindung, satu pedang Firman.",
        )
        + sec(
            "4. First steps",
            "When friction starts, pause three seconds: 'Lord, this person is not my enemy; help me stand firm.'",
            "Khi căng thẳng, dừng ba giây: 'Chúa ơi, người này không phải kẻ thù; giúp con đứng vững.'",
            "Saat gesekan, hentikan tiga detik: 'Tuhan, orang ini bukan musuh; tolong aku berdiri teguh.'",
        )
        + sec(
            "5. Source highlights: 5+1 soldier &amp; armor prayer",
            "Action motto: small gestures, great truths. Walk all seven steps once today — no memorization test.",
            "Khẩu hiệu: động tác nhỏ, lẽ thật lớn. Cùng đi trọn 7 bước một lần — không thi thuộc lòng.",
            "Motto: gerakan kecil, kebenaran besar. Jalani 7 langkah sekali — tanpa ujian hafalan.",
        )
        + sec(
            "6. Pastoral care",
            "Do not label family as the enemy; no exorcism drills in class. Receive heavy stories gently and refer afterward.",
            "Không gán nhãn người thân là kẻ thù; không thực hành trừ quỷ trên lớp. Đón nhận chia sẻ nặng dịu dàng và chuyển tuyến sau.",
            "Jangan label keluarga sebagai musuh; tanpa latihan usir setan di kelas. Terima cerita berat dengan lembut dan rujuk setelahnya.",
        )
        + f'<blockquote class="b100r-verse">"{vt("49:6:10", "kjv")}" (Eph 6:10)</blockquote>'
    )

    vi_html = en_html.replace("Lesson 1 of 10", "Bài 1 / 10").replace(
        "1. Opening:", "1. Mở đầu:"
    )
    id_html = en_html.replace("Lesson 1 of 10", "Pelajaran 1 dari 10").replace(
        "1. Opening:", "1. Pembuka:"
    )

    # VI/ID bodies reuse EN paragraphs in thin draft (CJK=0); swap section titles only.
    vi_html = (
        "<h2>Bản chất cuộc chiến &amp; toàn giáp / L1 Đứng vững &middot; Bài 1 / 10</h2>"
        + sec(
            "1. Mở đầu: Không đánh người — đứng như lính cứu hỏa",
            "Spiritual struggle is not wrestling people. God's full armor is firefighter gear: stand firm in the Lord, then put on six pieces.",
            "",
            "",
        )
        + sec(
            "2. Chúa Nhật: mặc giáp mỗi tuần",
            "Call to worship ↔ stand in the Lord; sermon ↔ receive pieces; benediction ↔ go into the week armed.",
            "",
            "",
        )
        + sec(
            "3. Kinh Thánh: bốn tầng · năm phòng một tấn công",
            f"Not against flesh (Eph 6:12). Gift of God — put on Christ. Five defend; sword = Word.",
            "",
            "",
        )
        + sec(
            "4. Bước đầu tiên",
            "Pause three seconds when friction starts; ask the Lord for steadfast love.",
            "",
            "",
        )
        + sec(
            "5. Điểm nổi bật nguồn: 5+1",
            "Walk seven steps once; gestures help memory, not a grade.",
            "",
            "",
        )
        + sec(
            "6. Chăm sóc mục vụ",
            "Never make family the enemy; refer crisis lines per church policy.",
            "",
            "",
        )
        + f'<blockquote class="b100r-verse">"{vt("49:6:10", "vi1934")}" (Eph 6:10)</blockquote>'
    )

    id_html = (
        "<h2>Sifat Pertempuran &amp; Perlengkapan Lengkap / L1 Berdiri Teguh &middot; Pelajaran 1 dari 10</h2>"
        + sec(
            "1. Pembuka: Bukan melawan manusia",
            "Spiritual battle targets lies and powers, not people. Armor like firefighter gear.",
            "",
            "",
        )
        + sec(
            "2. Ibadah Minggu",
            "Worship call, sermon, and sending map to standing and putting on Christ.",
            "",
            "",
        )
        + sec(
            "3. Konteks kitab suci",
            "Five pieces defend; God's Word attacks deception (Eph 6).",
            "",
            "",
        )
        + sec(
            "4. Langkah pertama",
            "Three-second pause with prayer when conflict rises.",
            "",
            "",
        )
        + sec(
            "5. Sorotan sumber",
            "Seven-step walk-through once together.",
            "",
            "",
        )
        + sec(
            "6. Pendampingan pastoral",
            "Receive trauma gently; crisis does not wait for after class.",
            "",
            "",
        )
        + f'<blockquote class="b100r-verse">"{vt("49:6:10", "id_ayt")}" (Ef 6:10)</blockquote>'
    )

    return {
        "en": {
            "summary": "Full reading (quiet time)",
            "meta": "~900 words · ~5 min",
            "html": en_html,
        },
        "vi": {"summary": "Bài đọc đầy đủ", "meta": "~850 từ · ~5 phút", "html": vi_html},
        "id": {"summary": "Bacaan lengkap", "meta": "~850 kata · ~5 menit", "html": id_html},
    }


def main() -> None:
    verses = load_canon_verses()
    for k in KEYS:
        if k not in verses:
            raise KeyError(k)

    d = _DRAFT[1]
    quick = d["quick"]

    pack = base_pack_shell(
        unit_id=UNIT_ID,
        title=q(
            "爭戰本質與穿戴總覽",
            "The Nature of the Battle & Whole Armor Overview",
            "Bản Chất Cuộc Chiến & Tổng Quan Giáp",
            "Sifat Pertempuran & Ikhtisar Perlengkapan",
        ),
        hero=HERO,
        child=HERO,
        gallery=GALLERY[:3],
        scripture_primary=scripture_from_key(verses, "49:6:10"),
        memory_keys=list(KEYS),
        can_do=q(
            d["goal"],
            "See the full map, walk all 7 armor steps once, and say 'five guard, one attack — attack lies, not people.'",
            "Nhìn toàn cảnh, cùng làm trọn 7 bước giáp một lần, và nói 'năm phòng một tấn công — tấn công nói dối, không phải người.'",
            "Melihat gambaran utuh, melangkah 7 langkah perlengkapan sekali, dan mengucapkan 'lima lindung satu serang — serang kebohongan, bukan manusia.'",
        ),
        hymn_refs=[
            q("《主是我倚靠》", "A Mighty Fortress Is Our God", "Là Chúa Nương Nhờ", "Benteng Allah"),
            q("《靠主站立得穩》", "Stand Firm in the Lord", "Đứng Vững Trong Chúa", "Berdiri Teguh di Tuhan"),
        ],
        rag_boundary=q(
            "爭戰對象不是人；不猜誰被魔鬼利用；L1 不談趕鬼捆綁；不把家人當仇敵。",
            "Battle is not against people; do not guess who is 'used by the devil'; no deliverance drills in L1; never treat family as the enemy.",
            "Không chiến với người; không đoán ai bị ma sử dụng; L1 không luyện trừ quỷ; không coi người thân là kẻ thù.",
            "Bukan melawan manusia; jangan tebak siapa 'dipakai setan'; L1 tanpa latihan usir setan; jangan jadikan keluarga musuh.",
        ),
    )

    pack["slides"] = [
        {
            "slide_no": 1,
            "layout": "hero",
            "title": q("站穩＋六件總覽", "Stand Firm + Six Pieces", "Đứng vững + Sáu món", "Berdiri + Enam Bagian"),
            "bullets": {
                "zh-Hant": ["靠主，不靠己", "五防一攻"],
                "en": ["Strength from the Lord", "5 guard · 1 attack"],
                "vi": ["Sức từ Chúa", "5 phòng · 1 tấn công"],
                "id": ["Kuasa dari Tuhan", "5 lindung · 1 serang"],
            },
            "speaker_note": q("先看全貌，不考背誦。", "Map first, no memory test.", "Nhìn bản đồ trước.", "Peta dulu, tanpa ujian hafal."),
        },
        {
            "slide_no": 2,
            "layout": "content",
            "title": q("主日穿戴橋", "Sunday Armor Bridge", "Cầu nối Chúa Nhật", "Jembatan Ibadah"),
            "bullets": {
                "zh-Hant": ["宣召↔站穩", "差遣↔走出去"],
                "en": ["Call ↔ stand", "Sending ↔ go"],
                "vi": ["Kêu gọi ↔ đứng", "Sai phái ↔ đi"],
                "id": ["Panggilan ↔ berdiri", "Pengutusan ↔ pergi"],
            },
            "speaker_note": q("依教會程序。", "Follow your church.", "Theo Hội Thánh.", "Ikuti gereja."),
        },
    ]

    climb_qs = [
        {
            "q": q(
                "軍裝是神所賜的，不是自己做的。",
                "The armor is God's gift, not something we manufacture.",
                "Giáp là quà Chúa ban, không phải tự làm.",
                "Perlengkapan adalah anugerah Allah, bukan buatan sendiri.",
            ),
            "ans": True,
        },
        {
            "q": q(
                "屬靈爭戰就是跟意見不同的人吵到贏。",
                "Spiritual warfare means arguing until I win against people.",
                "Chiến đấu thuộc linh là tranh cãi cho đến khi thắng người.",
                "Perjuangan rohani berarti debat sampai mengalahkan orang.",
            ),
            "ans": False,
        },
        {
            "q": q(
                "消防員穿好裝備，是為了走進火場救人。",
                "Firefighters dress fully to enter the blaze and rescue people.",
                "Lính cứu hỏa mặc đồ để vào đám cháy cứu người.",
                "Pemadam memakai perlengkapan untuk masuk dan menyelamatkan.",
            ),
            "ans": True,
        },
        {
            "q": q(
                "做不到滿分，就代表沒有穿上軍裝。",
                "Missing a perfect score means I am not wearing the armor.",
                "Không làm trọn nghĩa là không mặc giáp.",
                "Tidak sempurna berarti tidak mengenakan perlengkapan.",
            ),
            "ans": False,
        },
    ]

    match_pairs = [
        {
            "left": q("頭", "Head", "Đầu", "Kepala"),
            "right": q("救恩頭盔", "Helmet of salvation", "Mão cứu rỗi", "Ketopong keselamatan"),
        },
        {
            "left": q("胸", "Chest", "Ngực", "Dada"),
            "right": q("公義護心鏡", "Breastplate of righteousness", "Giáp công bình", "Pelindung kebenaran"),
        },
        {
            "left": q("腰", "Waist", "Eo", "Pinggang"),
            "right": q("真理帶子", "Belt of truth", "Đai lẽ thật", "Sabuk kebenaran"),
        },
        {
            "left": q("右手", "Right hand", "Tay phải", "Tangan kanan"),
            "right": q("聖靈寶劍", "Sword of the Spirit", "Gươm Thánh Linh", "Pedang Roh"),
        },
    ]

    pack["proto_content"] = {
        "hero_lead": q(
            quick[1],
            "Spiritual battle is not fighting people. Stand in the Lord, then put on six pieces head to hand—five guard, one attacks lies.",
            "Chiến đấu thuộc linh không phải đánh người. Hãy đứng trong Chúa, rồi mặc sáu món từ đầu đến tay—năm phòng, một tấn công vào nói dối.",
            "Perjuangan rohani bukan melawan manusia. Berdiri di Tuhan, lalu kenakan enam bagian dari kepala ke tangan—lima melindungi, satu menyerang kebohongan.",
        ),
        "worship_bridge": q(
            "⛪ 主日：宣召↔靠主站穩；讀經證道↔領受各件裝備；祝福差遣↔穿好走出去。（依所屬教會程序）",
            "⛪ Sunday: call ↔ stand in the Lord; sermon ↔ receive each piece; sending ↔ go armored. (Your church's order.)",
            "⛪ Chúa Nhật: kêu gọi ↔ đứng trong Chúa; giảng ↔ lãnh giáp; chúc phúc ↔ mang giáp đi. (Theo Hội Thánh bạn.)",
            "⛪ Minggu: panggilan ↔ berdiri di Tuhan; khotbah ↔ terima bagian; berkat ↔ pergi berperlengkapan. (Tata gereja Anda.)",
        ),
        "take_home": q(
            quick[2],
            "Stand in the Lord; put on Christ.",
            "Đứng trong Chúa; mặc Christ.",
            "Berdiri di Tuhan; kenakan Kristus.",
        ),
        "micro_theater": q(
            d["cue"],
            "Stand firm—helmet—breastplate—belt—shoes—shield—sword—prayer.",
            "Đứng vững—mão—giáp ngực—đai—giày—khiên—gươm—cầu nguyện.",
            "Berdiri teguh—ketopong—pelindung dada—sabuk—sepatu—perisai—pedang—doa.",
        ),
        "one_action": q(
            "這週起摩擦時停三秒：「主啊，他不是我的敵人，求你幫我靠你站穩。」",
            "This week when friction rises, pause three seconds: 'Lord, they are not my enemy; help me stand firm.'",
            "Tuần này khi căng thẳng, dừng ba giây và cầu nguyện đứng vững trong Chúa.",
            "Minggu ini saat gesekan, hentikan tiga detik dan berdoa berdiri teguh di Tuhan.",
        ),
        "prayer_std": q(
            d["prayer_std"],
            "Lord Jesus, thank You for the full armor; You are my protection. Help me not treat people as enemies, to stand firm in You, and to carry peace like a firefighter. In Jesus' name, Amen.",
            "Chúa Giê-xu, cảm tạ Ngài vì bộ giáp đầy đủ; chính Ngài là sự che chở. Xin giúp con không coi ai là kẻ thù, đứng vững trong Ngài và mang bình an như người cứu hỏa. Nhân danh Jesus, A-men.",
            "Tuhan Yesus, terima kasih atas perlengkapan lengkap; Engkau perlindunganku. Tolong aku tidak menjadikan orang musuh, berdiri teguh di-Mu dan membawa damai seperti pemadam kebakaran. Dalam nama Yesus, Amin.",
        ),
        "prayer_short": q(
            "主啊，我靠你站穩；求你幫我穿上基督。阿們。",
            "Lord, I stand in You; clothe me with Christ. Amen.",
            "Chúa ơi, con đứng vững nơi Ngài; cho con mặc Christ. A-men.",
            "Tuhan, aku berdiri di-Mu; kenakanlah aku dengan Kristus. Amin.",
        ),
        "armor_steps": {
            "intro": q(
                "點選八個步驟（0 站穩→7 禱告），看經文重點、手勢與主日怎麼接：",
                "Tap steps 0–7 (stand firm → prayer) for Scripture, gestures, and Sunday worship links:",
                "Chạm các bước 0–7 để xem Kinh Thánh, động tác và Chúa Nhật:",
                "Ketuk langkah 0–7 untuk ayat, gerakan, dan ibadah Minggu:",
            ),
            "care_note": q(
                "人形像照鏡子：你的左手在畫面左邊。手勢為本課建議・待校對。",
                "Mirror body map: your left hand is on the left of the screen. Gestures are lesson drafts.",
                "Như soi gương: tay trái của bạn ở bên trái màn hình. Động tác là bản nháp.",
                "Seperti cermin: tangan kiri Anda di kiri layar. Gerakan masih draf pelajaran.",
            ),
            "positions": _armor_positions(),
        },
        "armor_truths": {
            "intro": q(
                "點卡片翻面：五防一攻、不是鬥人、兩種次序都對。",
                "Tap to flip: five defend/one attack, not fighting people, two orders both help.",
                "Chạm lật thẻ: năm phòng một tấn công, không đánh người.",
                "Ketuk untuk membalik: lima lindung satu serang, bukan melawan manusia.",
            ),
            "items": [
                {
                    "id": "f1",
                    "front": q("五防一攻是什麼？", "What is 5 guard · 1 attack?", "Năm phòng một tấn công?", "Lima lindung satu serang?"),
                    "back": q(
                        "五件保護、一件用神的話攻擊謊言，不是攻擊人。",
                        "Five protect; the Word attacks lies, never people.",
                        "Năm món bảo vệ; Lời Chúa đánh nói dối, không đánh người.",
                        "Lima melindungi; Firman menyerang kebohongan, bukan manusia.",
                    ),
                },
                {
                    "id": "f2",
                    "front": q("爭戰的對象是誰？", "Who is the battle against?", "Đối tượng chiến đấu?", "Lawan siapa?"),
                    "back": q(
                        "不是屬血氣的人，乃是謊言與幽暗權勢；不要把親人當仇敵。",
                        "Not flesh and blood; lies and powers of darkness — never treat family as the enemy.",
                        "Không phải xác thịt; nói dối và quyền tối — đừng coi người thân là kẻ thù.",
                        "Bukan darah dan daging; kebohongan dan kuasa kegelapan — jangan jadikan keluarga musuh.",
                    ),
                },
                {
                    "id": "f3",
                    "front": q("兩種次序衝突嗎？", "Do the two orders clash?", "Hai thứ tự mâu thuẫn?", "Dua urutan bentrok?"),
                    "back": q(
                        "經文次序幫助讀懂；身體次序幫助記住、穿得上。",
                        "Bible order helps reading; body order helps memory and putting on.",
                        "Thứ tự Kinh Thánh giúp đọc; thứ tự cơ thể giúp nhớ và mặc.",
                        "Urutan Alkitab untuk membaca; urutan tubuh untuk mengingat dan memakai.",
                    ),
                },
                {
                    "id": "f4",
                    "front": q("做不到滿分怎麼辦？", "What if I cannot do it perfectly?", "Không làm trọn?", "Tidak sempurna?"),
                    "back": q(
                        "軍裝是神所賜的；回到基督重新穿上就好。",
                        "Armor is God's gift; return to Christ and put on again.",
                        "Giáp là quà Chúa; quay về Christ và mặc lại.",
                        "Perlengkapan anugerah Allah; kembali kepada Kristus dan kenakan lagi.",
                    ),
                },
            ],
        },
        "highlight_cards": [
            {
                "title": q("力量從主來", "Strength from the Lord", "Sức từ Chúa", "Kuasa dari Tuhan"),
                "body": q(
                    "先「靠著主」，再「穿戴」；宣召與禱告都是支點。",
                    "Be strong in the Lord before buckling pieces; worship anchors both.",
                    "Mạnh trong Chúa trước khi mặc giáp; thờ phượng là điểm tựa.",
                    "Kuat di Tuhan sebelum mengenakan bagian; ibadah adalah penopang.",
                ),
            },
            {
                "title": q("五防一攻", "Five Defend · One Attack", "Năm phòng · Một tấn công", "Lima Lindung · Satu Serang"),
                "body": q(
                    "多數時候是站穩守住；寶劍只對付謊言。",
                    "Mostly standing guard; the sword answers deception.",
                    "Chủ yếu là đứng giữ; gươm chỉ chống nói dối.",
                    "Sebagian besar berdiri menjaga; pedang untuk kebohongan.",
                ),
            },
            {
                "title": q("穿上基督", "Put On Christ", "Mặc Christ", "Kenakan Kristus"),
                "body": q(
                    "軍裝本體是基督；羅 13:14 與弗 6 同一動詞。",
                    "The armor is Christ himself (Rom 13:14; Eph 6).",
                    "Giáp là chính Christ (Rô 13:14; Eph 6).",
                    "Perlengkapan adalah Kristus (Rm 13:14; Ef 6).",
                ),
            },
        ],
        "gestures": _gestures(),
        "confess_card": {
            "title": q("🙏 本周站立禱告卡", "🙏 This Week's Stand-Firm Card", "🙏 Thẻ cầu nguyện tuần này", "🙏 Kartu doa minggu ini"),
            "prompt": q("寫下你想靠主站穩的一個場景：", "Name one place you need to stand firm in the Lord:", "Ghi một hoàn cảnh bạn muốn đứng vững:", "Sebut satu situasi untuk berdiri teguh:"),
            "placeholder": q("例：辦公室壓力、家裡摩擦…", "e.g., work stress, home tension…", "VD: áp lực công việc…", "Mis. tekanan kerja…"),
            "save_hint": q("只存本機，不上傳。", "Saved locally only.", "Chỉ lưu cục bộ.", "Hanya tersimpan lokal."),
            "storage_key": "b100_t4_l1_note",
        },
        "action48": {
            "storage_key": "b100_t4_l1_action48",
            "label": q("48 小時打卡", "48-hour check-in", "Đánh dấu 48 giờ", "Centang 48 jam"),
            "done": q("已完成：起摩擦時停三秒＋全套 7 步跟做一遍！", "Done: paused 3 seconds + walked all 7 steps!", "Đã xong: dừng 3 giây + làm trọn 7 bước!", "Selesai: jeda 3 detik + 7 langkah!"),
            "todo": q("尚未打卡——找一位同伴一起站起來跟做 7 步", "Not yet — stand and walk 7 steps with someone", "Chưa — cùng ai đó đứng và làm 7 bước", "Belum — berdiri dan 7 langkah bersama seseorang"),
        },
        "child": {
            "story": q(
                d["child_story"],
                "Before firefighters rescue anyone, they dress piece by piece. God gives us invisible armor from head to toe!",
                "Trước khi cứu người, lính cứu hỏa mặc từng món. Chúa ban cho chúng ta bộ giáp vô hình từ đầu đến chân!",
                "Sebelum menyelamatkan, pemadam memakai perlengkapan satu per satu. Allah memberi perlengkapan rohani dari kepala ke kaki!",
            ),
            "parent_tip": q(
                "跟小朋友從頭穿到手，做錯也歡笑鼓掌。",
                "Dress from head to hands with kids; cheer every try.",
                "Cùng bé mặc từ đầu đến tay, vỗ tay mỗi lần thử.",
                "Kenakan dari kepala ke tangan bersama anak; tepuk tangan setiap usaha.",
            ),
            "replay_hint": q("再玩一次：星星會重設。", "Play again: stars reset.", "Chơi lại: sao được đặt lại.", "Main lagi: bintang direset."),
            "climb_qs": climb_qs,
            "match_pairs": match_pairs,
        },
        "advance": {
            "context": q(
                "「全副軍裝」panoplia 指整套裝備；「穿戴」與羅 13:14 同字根。",
                "Panoplia means full kit; 'put on' shares the verb with Rom 13:14.",
                "(AI 暫譯) Panoplia = bộ giáp trọn.",
                "(AI 暫譯) Panoplia = perlengkapan lengkap.",
            ),
            "reflection_qs": [
                q("你最容易忘掉哪一件裝備？", "Which piece do you forget first?", "Bạn hay quên món nào?", "Bagian mana yang paling mudah terlupa?"),
            ],
        },
        "appendix": {
            "schedule": [
                q("① 全班站起來全套 7 步（10 分）", "1) All stand — full 7 steps (10 min)", "1) Cả lớp đứng — 7 bước (10 phút)", "1) Semua berdiri — 7 langkah (10 mnt)"),
                q("② 五防一攻快問快答（5 分）", "2) 5+1 rapid quiz (5 min)", "2) Đố vui 5+1 (5 phút)", "2) Kuis cepat 5+1 (5 mnt)"),
            ],
            "worship_guide": q(
                d["worship"],
                "Call to worship and sending: admit strength is from the Lord at the start; go into the week's 'fireground' fully dressed at the end. (Your church's order.)",
                "Kêu gọi thờ phượng và chúc phúc: lúc bắt đầu nhận sức từ Chúa; lúc kết thúc mang giáp bước vào 'đám cháy' tuần mới. (Theo Hội Thánh bạn.)",
                "Panggilan ibadah dan berkat: di awal mengakui kuasa dari Tuhan; di akhir berperlengkapan memasuki 'kebakaran' minggu ini. (Tata gereja Anda.)",
            ),
            "do_not_use_redbox": q(
                "🛡️ 刻意不採用：不把人當魔鬼、不現場趕鬼捆綁、不用家人當假想敵、不以背誦速度評信心。",
                "🛡️ Do not: label people as devils, run deliverance drills, scapegoat family, or grade faith by memory speed.",
                "🛡️ Không: gán ma cho người, luyện trừ quỷ, lấy gia đình làm kẻ thù, chấm điểm bằng tốc độ thuộc lòng.",
                "🛡️ Jangan: label setan pada orang, latihan usiran, menjadikan keluarga musuh, menilai iman dengan hafalan.",
            ),
            **safety_appendix_common(),
        },
    }

    pack["quiz"] = _quiz_pack()

    write_pack(UNIT_ID, pack)
    write_reading_i18n(UNIT_ID, _reading_i18n(verses), expected_sections=6)


if __name__ == "__main__":
    main()