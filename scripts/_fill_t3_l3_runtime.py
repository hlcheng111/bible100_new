# -*- coding: utf-8 -*-
"""Directly emit correct T4-T3-L3 study pack + reading_i18n (runtime fill)."""
from __future__ import annotations

import html as _html
import re
from pathlib import Path

from _t3_creed_common import (
    base_pack_shell,
    load_canon_verses,
    q,
    safety_appendix_common,
    scripture_from_key,
    write_pack,
    write_reading_i18n,
)

UNIT_ID = "T4-T3-L3"
HERO = "assets/t3/T4-T3-L3_hero_notext.webp"
CHILD = "assets/t3/kids/T4-T3-L3_child_story.webp"
KEYS = ("40:1:21", "43:1:14", "50:2:8", "23:53:5")
SCRIPTS = Path(__file__).resolve().parent


def _reading(verses: dict) -> dict:
    def vt(k, f):
        return _html.escape(verses[k][f], quote=False)

    def vr(k, lg):
        return _html.escape(verses[k]["ref"][lg], quote=False)

    en = f"""<h2>I Believe in Jesus Christ: From the Virgin Birth to the Cross / L3 Son &middot; Lesson 3 of 10</h2>
<section class="b100r-sec tone-plain"><h3>1. Opening: Position 2 — Meeting Our Lord</h3>
<p>Today we stand at <strong>Position 2</strong> and practice <strong>Steps 4 to 9</strong>.</p>
<blockquote class="b100r-verse">I believe in Jesus Christ, His only Son, our Lord; conceived by the Holy Spirit, born of the Virgin Mary; suffered under Pontius Pilate, was crucified, died.</blockquote>
<p>These lines tell <strong>who He is</strong>, <strong>how He came</strong>, and <strong>what He did for us</strong>. The Creed keeps one center: God's Son truly became human and truly died for us.</p>
<ul>
<li><strong>Step 4</strong>: hand on heart + finger up.</li>
<li><strong>Step 5</strong>: finger before the eyes — only Son.</li>
<li><strong>Step 6</strong>: dove descending to the abdomen.</li>
<li><strong>Step 7</strong>: stacked palms gently rock a newborn.</li>
<li><strong>Step 8</strong>: clasped hands stretched forward as if bound.</li>
<li><strong>Step 9</strong>: arms outstretched like a cross.</li>
</ul>
<figure class="b100r-fig"><img src="../../images/t4/t3/v3/v3_s009_gestures_1.jpg" alt="Source curriculum gestures" loading="lazy"><figcaption>Source curriculum: gestures (v3 slide 9)</figcaption></figure>
</section>
<section class="b100r-sec tone-worship"><h3>2. To Confess Is to Worship: The Lord's Supper</h3>
<p><strong>Holy Communion</strong> remembers Steps 4–9 most directly (Matt 26:28). Receiving bread and cup confesses: "I believe Jesus Christ… was crucified and died." (<strong>Follow your church's order.</strong>)</p>
<ul>
<li>Before receiving: "Lord Jesus, thank You for dying for me."</li>
<li>In the sermon: jot one line about who Jesus is.</li>
<li>At Christmas and Good Friday: invite a friend.</li>
</ul>
</section>
<section class="b100r-sec tone-word"><h3>3. Scripture &amp; Faith Context: Lord, Christ, Only Son &amp; Incarnation</h3>
<p><strong>Jesus</strong>: {vr("40:1:21","en")} — "{vt("40:1:21","kjv")}"</p>
<p><strong>Christ</strong> means Anointed One. <strong>Lord</strong> names ownership, priority, and direction — trust, not domination.</p>
<p><strong>Only Son &amp; Incarnation</strong>: {vr("43:1:14","en")} — "{vt("43:1:14","kjv")}"</p>
<p><strong>The Cross</strong>: {vr("23:53:5","en")} — "{vt("23:53:5","kjv")}" and {vr("50:2:8","en")} — "{vt("50:2:8","kjv")}"</p>
<ol>
<li><strong>Fully God and fully human</strong>.</li>
<li><strong>Historical fact and saving "I believe"</strong> — for me.</li>
</ol>
</section>
<section class="b100r-sec tone-walk"><h3>4. First Steps: One Picture &amp; One Action</h3>
<ul>
<li><strong>One picture</strong>: manger hands later open on the cross for you.</li>
<li><strong>One daily action</strong>: do Step 4 and ask where Jesus will be Lord today.</li>
<li><strong>One Sunday action</strong>: at Communion pray Step 9 quietly in thanks.</li>
</ul>
</section>
<section class="b100r-sec tone-plain"><h3>5. Source Highlights: Names, Three Rights &amp; Steps 4–9</h3>
<ul>
<li><strong>Only Son</strong>: unique, not created, same essence with the Father.</li>
<li><strong>Virgin birth</strong>: God prepared the Lamb and opened the saving way.</li>
<li><strong>Cross meanings</strong>: atonement, victory, and love (John 3:16).</li>
</ul>
<h4>Memory Verses (KJV)</h4>
<blockquote class="b100r-verse">"{vt("40:1:21","kjv")}" ({vr("40:1:21","en")})</blockquote>
<blockquote class="b100r-verse">"{vt("43:1:14","kjv")}" ({vr("43:1:14","en")})</blockquote>
<blockquote class="b100r-verse">"{vt("50:2:8","kjv")}" ({vr("50:2:8","en")})</blockquote>
<blockquote class="b100r-verse">"{vt("23:53:5","kjv")}" ({vr("23:53:5","en")})</blockquote>
</section>
<section class="b100r-sec tone-care"><h3>6. Pastoral Care: Miracles Take Time; the Cross Is Not a Threat</h3>
<ul>
<li>Doubts about the virgin birth are normal — study together without shame.</li>
<li>Do not graphicize the Cross; focus on "for me" love.</li>
<li>"Lord" is trust, not domination; humility never justifies abuse.</li>
<li>Never ethnic-blame; He died for all people's sin.</li>
<li>Heavy disclosures: receive, do not probe, refer; crisis does not wait.</li>
</ul>
</section>"""

    vi = f"""<h2>Tôi Tin Chúa Giê-xu Christ: Từ Giáng Sinh Đến Thập Tự / L3 Con &middot; Bài 3 / 10</h2>
<section class="b100r-sec tone-plain"><h3>1. Mở đầu: Vị trí 2 — Gặp Chúa chúng ta</h3>
<p>Hôm nay đứng tại <strong>Vị trí 2</strong>, tập <strong>Bước 4 đến 9</strong>.</p>
<blockquote class="b100r-verse">Tôi tin Chúa Giê-xu Christ, Con một Đức Chúa Trời; bởi Đức Thánh Linh thai dựng, sanh bởi nữ đồng trinh Ma-ri; chịu thương khó dưới tay Bôn-xơ Phi-lát, bị đóng đinh, chịu chết.</blockquote>
<p>Trọng tâm: Con Đức Chúa Trời thật trở nên người và thật chết vì chúng ta.</p>
<ul>
<li><strong>Bước 4–5</strong>: ngực + chỉ lên; ngón trước mắt.</li>
<li><strong>Bước 6–7</strong>: bồ câu hạ xuống; bồng nôi.</li>
<li><strong>Bước 8–9</strong>: tay bị trói; dang như thập tự.</li>
</ul>
<figure class="b100r-fig"><img src="../../images/t4/t3/v3/v3_s009_gestures_1.jpg" alt="Dong tac tin dieu" loading="lazy"><figcaption>Giao trinh goc: dong tac (slide v3 so 9)</figcaption></figure>
</section>
<section class="b100r-sec tone-worship"><h3>2. Xưng tín là thờ phượng: Tiệc Thánh</h3>
<p><strong>Tiệc Thánh</strong> nhắc Bước 4–9 (Mat 26:28). (<strong>Theo Hội Thánh bạn.</strong>)</p>
<ul>
<li>Trước khi lãnh: "Chúa Giê-xu, cảm ơn Ngài đã chết vì con."</li>
<li>Khi nghe giảng: ghi một câu về Giê-xu.</li>
<li>Giáng Sinh và Ngày Thương Khó: mời một người bạn.</li>
</ul>
</section>
<section class="b100r-sec tone-word"><h3>3. Kinh Thánh &amp; Bối cảnh đức tin</h3>
<p><strong>Giê-xu</strong>: {vr("40:1:21","vi")} — "{vt("40:1:21","vi1934")}"</p>
<p><strong>Nhập thể</strong>: {vr("43:1:14","vi")} — "{vt("43:1:14","vi1934")}"</p>
<p><strong>Thập tự</strong>: {vr("23:53:5","vi")} — "{vt("23:53:5","vi1934")}" và {vr("50:2:8","vi")} — "{vt("50:2:8","vi1934")}"</p>
<ol>
<li>Trọn vẹn là Đức Chúa Trời và cũng là người.</li>
<li>Lịch sử thật và lời xưng "tôi tin" — vì tôi.</li>
</ol>
</section>
<section class="b100r-sec tone-walk"><h3>4. Tân tín hữu bước đi thế nào?</h3>
<ul>
<li>1 hình ảnh: máng cỏ đến thập tự.</li>
<li>1 hành động: mỗi ngày làm Bước 4.</li>
<li>1 Chúa Nhật: nơi Tiệc Thánh thầm cảm tạ.</li>
</ul>
</section>
<section class="b100r-sec tone-plain"><h3>5. Trọng tâm giáo trình gốc</h3>
<ul>
<li>Con Một: không phải thọ tạo.</li>
<li>Thập tự: chuộc tội, chiến thắng, tình yêu.</li>
</ul>
<h4>Câu gốc (VI 1934)</h4>
<blockquote class="b100r-verse">"{vt("40:1:21","vi1934")}" ({vr("40:1:21","vi")})</blockquote>
<blockquote class="b100r-verse">"{vt("43:1:14","vi1934")}" ({vr("43:1:14","vi")})</blockquote>
<blockquote class="b100r-verse">"{vt("50:2:8","vi1934")}" ({vr("50:2:8","vi")})</blockquote>
<blockquote class="b100r-verse">"{vt("23:53:5","vi1934")}" ({vr("23:53:5","vi")})</blockquote>
</section>
<section class="b100r-sec tone-care"><h3>6. Nhắc nhở chăn bầy</h3>
<ul>
<li>Nghi vấn về giáng sinh đồng trinh là bình thường.</li>
<li>Không mô tả máu me; trọng tâm là tình yêu "vì tôi".</li>
<li>"Chúa" là tin cậy, không phải áp bức.</li>
<li>Không gắn nhãn dân tộc.</li>
<li>Chia sẻ nặng: đón nhận, không gặng hỏi, chuyển tuyến; khủng hoảng không chờ.</li>
</ul>
</section>"""

    # Ensure VI has no CJK leftovers from comments - already ASCII captions above for figcaption safety
    id_ = f"""<h2>Aku Percaya kepada Yesus Kristus: Dari Kelahiran sampai Salib / L3 Anak &middot; Pelajaran 3 dari 10</h2>
<section class="b100r-sec tone-plain"><h3>1. Pembuka: Posisi 2 — Mengenal Tuhan Kita</h3>
<p>Hari ini berdiri di <strong>Posisi 2</strong>, melatih <strong>Langkah 4 sampai 9</strong>.</p>
<blockquote class="b100r-verse">Aku percaya kepada Yesus Kristus, Anak-Nya yang tunggal, Tuhan kita; dikandung dari Roh Kudus, lahir dari anak dara Maria; menderita di bawah Pontius Pilatus, disalibkan, mati.</blockquote>
<p>Intinya: Anak Allah benar-benar menjadi manusia dan benar-benar mati bagi kita.</p>
<ul>
<li><strong>Langkah 4–5</strong>: dada + telunjuk; telunjuk di depan mata.</li>
<li><strong>Langkah 6–7</strong>: merpati turun; menggendong bayi.</li>
<li><strong>Langkah 8–9</strong>: tangan terikat; lengan terentang seperti salib.</li>
</ul>
<figure class="b100r-fig"><img src="../../images/t4/t3/v3/v3_s009_gestures_1.jpg" alt="Gestures source curriculum" loading="lazy"><figcaption>Materi sumber: gerakan (slide v3 nomor 9)</figcaption></figure>
</section>
<section class="b100r-sec tone-worship"><h3>2. Mengaku Iman adalah Menyembah: Perjamuan Kudus</h3>
<p><strong>Perjamuan Kudus</strong> mengingat Langkah 4–9 (Mat 26:28). (<strong>Ikuti tata gereja Anda.</strong>)</p>
<ul>
<li>Sebelum menerima: "Tuhan Yesus, terima kasih Engkau mati bagiku."</li>
<li>Dalam khotbah: catat satu kalimat tentang Yesus.</li>
<li>Natal dan Jumat Agung: undang seorang sahabat.</li>
</ul>
</section>
<section class="b100r-sec tone-word"><h3>3. Alkitab &amp; Konteks Iman</h3>
<p><strong>Yesus</strong>: {vr("40:1:21","id")} — "{vt("40:1:21","id_ayt")}"</p>
<p><strong>Inkarnasi</strong>: {vr("43:1:14","id")} — "{vt("43:1:14","id_ayt")}"</p>
<p><strong>Salib</strong>: {vr("23:53:5","id")} — "{vt("23:53:5","id_ayt")}" dan {vr("50:2:8","id")} — "{vt("50:2:8","id_ayt")}"</p>
<ol>
<li>Sepenuhnya Allah dan sepenuhnya manusia.</li>
<li>Fakta sejarah dan "aku percaya" — bagi saya.</li>
</ol>
</section>
<section class="b100r-sec tone-walk"><h3>4. Langkah Awal</h3>
<ul>
<li>1 gambaran: palungan sampai salib.</li>
<li>1 aksi harian: lakukan Langkah 4.</li>
<li>1 aksi Minggu: di Perjamuan ucap syukur.</li>
</ul>
</section>
<section class="b100r-sec tone-plain"><h3>5. Sorotan Materi Sumber</h3>
<ul>
<li>Anak Tunggal: bukan ciptaan.</li>
<li>Salib: penebusan, kemenangan, kasih.</li>
</ul>
<h4>Ayat Hafalan (ID AYT)</h4>
<blockquote class="b100r-verse">"{vt("40:1:21","id_ayt")}" ({vr("40:1:21","id")})</blockquote>
<blockquote class="b100r-verse">"{vt("43:1:14","id_ayt")}" ({vr("43:1:14","id")})</blockquote>
<blockquote class="b100r-verse">"{vt("50:2:8","id_ayt")}" ({vr("50:2:8","id")})</blockquote>
<blockquote class="b100r-verse">"{vt("23:53:5","id_ayt")}" ({vr("23:53:5","id")})</blockquote>
</section>
<section class="b100r-sec tone-care"><h3>6. Penggembalaan</h3>
<ul>
<li>Keraguan soal kelahiran dari anak dara wajar.</li>
<li>Jangan menggambarkan kekerasan; fokuskan kasih "bagiku".</li>
<li>"Tuhan" adalah kepercayaan, bukan dominasi.</li>
<li>Jangan melabel etnis.</li>
<li>Cerita berat: terima, jangan mengorek, rujuk; krisis tidak menunggu.</li>
</ul>
</section>"""

    return {
        "en": {"summary": "Full lesson text (quiet reading)", "meta": "~1600 words · ~8 min", "html": en},
        "vi": {"summary": "Bai doc day du (doc tinh tam)", "meta": "~1500 tu · ~8 phut", "html": vi},
        "id": {"summary": "Bacaan lengkap pelajaran (baca tenang)", "meta": "~1500 kata · ~8 menit", "html": id_},
    }


def main() -> None:
    verses = load_canon_verses()
    for k in KEYS:
        if k not in verses:
            raise KeyError(k)

    pack = base_pack_shell(
        unit_id=UNIT_ID,
        title=q(
            "我信我主耶穌基督：從降生到十架",
            "I Believe in Jesus Christ: From the Virgin Birth to the Cross",
            "Tôi Tin Chúa Giê-xu Christ: Từ Giáng Sinh Đến Thập Tự",
            "Aku Percaya kepada Yesus Kristus: Dari Kelahiran sampai Salib",
        ),
        hero=HERO,
        child=CHILD,
        gallery=[
            "../../images/t4/t3/v3/v3_s009_gestures_1.jpg",
            "../../images/t4/t3/v3/v3_s010_gestures_2.jpg",
        ],
        scripture_primary=scripture_from_key(verses, "40:1:21"),
        memory_keys=list(KEYS),
        can_do=q(
            "能站在位置 2 做出第 4–9 步，說出主・基督・獨生子與降生到十架的核心，並在聖餐中感謝「祂為我死」。",
            "Stand at Position 2 for Steps 4–9, explain Lord·Christ·Only Son and manger-to-cross, and thank Him at Communion.",
            "Đứng Vị trí 2 làm Bước 4–9, nêu Chúa·Christ·Con Một và máng cỏ đến thập tự, cảm tạ nơi Tiệc Thánh.",
            "Berdiri di Posisi 2 untuk Langkah 4–9, menjelaskan Tuhan·Kristus·Anak Tunggal dan palungan sampai salib, bersyukur di Perjamuan.",
        ),
        hymn_refs=[
            q("《奇妙的愛》", "Wonderful Love", "Tình Yêu Diệu Kỳ", "Kasih yang Ajaib"),
            q("《十字架永是我的榮耀》", "The Cross Is My Glory Forever", "Thập Tự Mãi Là Vinh Hiển", "Salib Selamanya Kemuliaanku"),
        ],
        rag_boundary=q(
            "不渲染十架血腥；權柄≠轄制；降卑≠受虐合理化；不把「猶太人殺了耶穌」當民族標籤。",
            "No Cross gore; authority≠domination; humility≠justifying abuse; never ethnic-blame.",
            "Không máu me thập tự; quyền≠áp bức; khiêm nhường≠hợp thức hóa xâm hại; không gắn nhãn dân tộc.",
            "Tanpa gore salib; otoritas≠dominasi; kerendahan≠merasionalisasi kekerasan; tanpa label etnis.",
        ),
    )

    pack["slides"] = [
        {"slide_no": 1, "layout": "hero", "title": q("位置 2：降生到十架", "Position 2: Birth to Cross", "Vị trí 2: Giáng sinh đến thập tự", "Posisi 2: Kelahiran sampai Salib"),
         "bullets": {"zh-Hant": ["祂是誰・怎樣來・為我做什麼"], "en": ["Who · how He came · for me"], "vi": ["Ngài là ai · đến thế nào · vì tôi"], "id": ["Siapa · bagaimana datang · bagiku"]},
         "speaker_note": q("站位置 2，深練第 4–9 步。", "Stand at Position 2; Steps 4–9.", "Đứng Vị trí 2; Bước 4–9.", "Berdiri di Posisi 2; Langkah 4–9.")},
        {"slide_no": 2, "layout": "content", "title": q("主・基督・獨生子", "Lord · Christ · Only Son", "Chúa · Christ · Con Một", "Tuhan · Kristus · Anak Tunggal"),
         "bullets": {"zh-Hant": ["耶穌＝耶和華拯救", "主＝信任不是轄制"], "en": ["Jesus = the LORD saves", "Lord = trust not domination"], "vi": ["Giê-xu = Giê-hô-va cứu", "Chúa = tin cậy không áp bức"], "id": ["Yesus = TUHAN menyelamatkan", "Tuhan = kepercayaan bukan dominasi"]},
         "speaker_note": q("太 1:21；約 1:14。", "Matt 1:21; John 1:14.", "Mat 1:21; Giăng 1:14.", "Mat 1:21; Yoh 1:14.")},
        {"slide_no": 3, "layout": "content", "title": q("馬槽→十架三幕", "Manger → Cross", "Máng cỏ → thập tự", "Palungan → salib"),
         "bullets": {"zh-Hant": ["感孕誕生", "受難釘死為我"], "en": ["Conceived and born", "Suffered and died for me"], "vi": ["Thai dựng và giáng sinh", "Chịu khổ và chết vì tôi"], "id": ["Dikandung dan lahir", "Menderita dan mati bagiku"]},
         "speaker_note": q("腓 2:8；賽 53:5。", "Phil 2:8; Isa 53:5.", "Phi 2:8; Ê-sai 53:5.", "Flp 2:8; Yes 53:5.")},
        {"slide_no": 4, "layout": "content", "title": q("聖餐記念", "Communion", "Tiệc Thánh", "Perjamuan"),
         "bullets": {"zh-Hant": ["餅杯宣告祂為我死"], "en": ["Bread and cup: He died for me"], "vi": ["Bánh chén: Ngài chết vì tôi"], "id": ["Roti dan cawan: Ia mati bagiku"]},
         "speaker_note": q("太 26:28。", "Matt 26:28.", "Mat 26:28.", "Mat 26:28.")},
        {"slide_no": 5, "layout": "content", "title": q("牧養界線", "Pastoral Boundaries", "Ranh giới chăn bầy", "Batas Pastoral"),
         "bullets": {"zh-Hant": ["十架不是恐嚇", "降卑≠受虐合理化"], "en": ["Cross is not a threat", "Humility ≠ justifying abuse"], "vi": ["Thập tự không để dọa", "Khiêm nhường ≠ hợp thức hóa xâm hại"], "id": ["Salib bukan ancaman", "Kerendahan ≠ merasionalisasi kekerasan"]},
         "speaker_note": q("先接住，再指路。", "Receive first, then guide.", "Đón nhận trước, rồi hướng dẫn.", "Terima dulu, lalu menuntun.")},
    ]

    pack["flashcards"] = [
        {"id": "t3l3-fc-1", "verse_key": "40:1:21",
         "front": q("「耶穌」名字的意思？", "Meaning of the name Jesus?", "Tên Giê-xu nghĩa là gì?", "Arti nama Yesus?"),
         "back": q("耶和華拯救（太 1:21）。", "The LORD saves (Matt 1:21).", "Giê-hô-va cứu (Mat 1:21).", "TUHAN menyelamatkan (Mat 1:21).")},
        {"id": "t3l3-fc-2", "verse_key": "43:1:14",
         "front": q("「道成了肉身」宣告什麼？", "What does 'Word became flesh' confess?", "'Ngôi Lời thành xác thịt' xưng nhận gì?", "Apa yang diakui 'Firman menjadi manusia'?"),
         "back": q("神的兒子真成為人（約 1:14）。", "God's Son truly became human (John 1:14).", "Con Đức Chúa Trời thật trở nên người (Giăng 1:14).", "Anak Allah benar-benar menjadi manusia (Yoh 1:14).")},
        {"id": "t3l3-fc-3", "verse_key": "50:2:8",
         "front": q("腓 2:8 怎樣描述降卑？", "How does Phil 2:8 describe humility?", "Phi 2:8 mô tả sự hạ mình thế nào?", "Bagaimana Flp 2:8 menggambarkan kerendahan?"),
         "back": q("自己卑微，順服至死，且死在十字架上。", "He humbled Himself unto death, even the cross.", "Tự hạ mình, vâng phục đến chết trên thập tự.", "Merendahkan diri sampai mati di kayu salib.")},
        {"id": "t3l3-fc-4", "verse_key": "23:53:5",
         "front": q("賽 53:5 與第 9 步？", "Isa 53:5 and Step 9?", "Ê-sai 53:5 và Bước 9?", "Yes 53:5 dan Langkah 9?"),
         "back": q("為我們的過犯受害；因祂受的鞭傷，我們得醫治。", "Wounded for our transgressions; by His stripes we are healed.", "Vì tội chúng ta chịu thương khó; nhờ lằn roi Ngài chúng ta được lành.", "Tertikam karena pelanggaran kita; oleh bilur-Nya kita sembuh.")},
    ]

    pack["quiz"] = [
        {"id": "t3l3-q1", "verse_key": "40:1:21",
         "question": q("說「我主」最該守住什麼？", "What must we keep when saying 'my Lord'?", "Khi nói 'Chúa tôi' cần giữ gì?", "Apa yang harus dijaga saat berkata 'Tuhanku'?"),
         "options": {"zh-Hant": ["信任交託，不是被轄制", "被宗教隨意控制", "喊主就不用負責", "耶穌只是好老師"], "en": ["Trusting surrender, not domination", "Religious control at will", "No responsibility after saying Lord", "Jesus is only a good teacher"], "vi": ["Tin cậy phó thác, không bị áp bức", "Bị tôn giáo tùy tiện kiểm soát", "Gọi Chúa thì hết trách nhiệm", "Giê-xu chỉ là thầy tốt"], "id": ["Penyerahan percaya, bukan dominasi", "Kontrol agama sewenang-wenang", "Tak ada tanggung jawab setelah menyebut Tuhan", "Yesus hanya guru baik"]},
         "answer_index": 0, "explanation": q("主＝所有權、優先權、指揮權歸祂——出於愛。", "Lord = ownership, priority, direction in love.", "Chúa = quyền sở hữu, ưu tiên, hướng dẫn trong tình yêu.", "Tuhan = kepemilikan, prioritas, arah dalam kasih.")},
        {"id": "t3l3-q2", "verse_key": "43:1:14",
         "question": q("道成肉身正確理解？", "Right understanding of Incarnation?", "Hiểu đúng nhập thể?", "Pemahaman benar tentang Inkarnasi?"),
         "options": {"zh-Hant": ["完全的神也是完全的人", "只是披人皮", "只是人後來變神", "只是象徵故事"], "en": ["Fully God and fully human", "Only a human costume", "Only human who later became God", "Only a symbolic story"], "vi": ["Trọn vẹn Đức Chúa Trời và người", "Chỉ khoác hình người", "Chỉ là người rồi thành Đức Chúa Trời", "Chỉ là chuyện biểu tượng"], "id": ["Sepenuhnya Allah dan manusia", "Hanya kostum manusia", "Hanya manusia lalu menjadi Allah", "Hanya kisah simbolis"]},
         "answer_index": 0, "explanation": q("約 1:14；腓 2:6–8。", "John 1:14; Phil 2:6–8.", "Giăng 1:14; Phi 2:6–8.", "Yoh 1:14; Flp 2:6–8.")},
        {"id": "t3l3-q3", "verse_key": "23:53:5",
         "question": q("講十架最該守住的牧養界線？", "Key pastoral boundary when teaching the Cross?", "Ranh giới chăn bầy khi dạy thập tự?", "Batas pastoral saat mengajar salib?"),
         "options": {"zh-Hant": ["「為我」的愛，不渲染血腥、不用恐嚇", "細講酷刑逼人決志", "降卑可合理化受虐", "怪罪某一民族"], "en": ["'For me' love; no gore, no threats", "Torture details to force decisions", "Humility justifies abuse", "Blame one ethnicity"], "vi": ["Tình yêu 'vì tôi'; không máu me, không dọa", "Chi tiết cực hình ép quyết định", "Khiêm nhường hợp thức hóa xâm hại", "Đổ lỗi một dân tộc"], "id": ["Kasih 'bagiku'; tanpa gore, tanpa ancaman", "Detail siksaan memaksa keputusan", "Kerendahan membenarkan kekerasan", "Menyalahkan satu etnis"]},
         "answer_index": 0, "explanation": q("賽 53:5：平安與醫治來自代贖的愛。", "Isa 53:5: peace and healing from atoning love.", "Ê-sai 53:5: bình an và chữa lành từ tình yêu chuộc tội.", "Yes 53:5: damai dan kesembuhan dari kasih penebusan.")},
        {"id": "t3l3-q4", "verse_key": "50:2:8",
         "question": q("聖餐與第 4–9 步的關聯？", "How does Communion connect to Steps 4–9?", "Tiệc Thánh gắn Bước 4–9 thế nào?", "Bagaimana Perjamuan terhubung Langkah 4–9?"),
         "options": {"zh-Hant": ["用身體記念祂降生、受難、為我死", "只是社交聚餐", "未受洗者不能進堂", "比較哪間教會儀式正確"], "en": ["Bodily remember birth, suffering, death for me", "Only a social meal", "Unbaptized must never enter", "Contest of church rites"], "vi": ["Tưởng nhớ giáng sinh, chịu khổ, chết vì tôi", "Chỉ là bữa ăn giao tế", "Chưa báp têm không được vào", "So tài nghi thức"], "id": ["Mengingat kelahiran, penderitaan, kematian bagiku", "Hanya makan sosial", "Belum dibaptis tak boleh masuk", "Lomba ritus gereja"]},
         "answer_index": 0, "explanation": q("聖餐宣告「我信……受死」；依所屬教會程序。", "Communion confesses 'I believe… He died'; follow your church.", "Tiệc Thánh xưng 'Tôi tin… Ngài chịu chết'; theo Hội Thánh.", "Perjamuan mengaku 'Aku percaya… Ia mati'; ikuti tata gereja.")},
    ]

    pack["proto_content"] = {
        "nativity_cross": {
            "intro": q("點選三幕台：馬槽 → 主・基督・獨生子 → 十架。", "Tap three scenes: manger → Lord·Christ·Son → Cross.", "Chạm ba màn: máng cỏ → Chúa·Christ·Con → thập tự.", "Ketuk tiga babak: palungan → Tuhan·Kristus·Anak → salib."),
            "positions": [
                {"id": "manger", "icon": "🍼", "badge": q("第 1 幕", "Scene 1", "Màn 1", "Babak 1"),
                 "label": q("馬槽：道成肉身", "Manger: Word made flesh", "Máng cỏ: Ngôi Lời thành xác thịt", "Palungan: Firman menjadi manusia"),
                 "creed": q("聖靈感孕，馬利亞所生——創造主成了嬰孩。", "Conceived by the Spirit, born of Mary—the Maker became an infant.", "Bởi Thánh Linh thai dựng, sanh bởi Ma-ri—Đấng Tạo Hóa thành hài nhi.", "Dikandung Roh Kudus, lahir dari Maria—Pencipta menjadi bayi."),
                 "steps": q("第 6–7 步：鴿降 → 搖籃。", "Steps 6–7: dove → cradle.", "Bước 6–7: bồ câu → nôi.", "Langkah 6–7: merpati → palungan."),
                 "worship": q("聖誕詩歌時做第 7 步。", "At Christmas hymns, do Step 7.", "Khi hát Giáng Sinh, làm Bước 7.", "Saat kidung Natal, lakukan Langkah 7."),
                 "join": q("同一雙手後來為你張開。", "The same hands later opened for you.", "Cùng đôi tay sau này dang vì bạn.", "Tangan yang sama kemudian terentang bagimu.")},
                {"id": "names", "icon": "👑", "badge": q("第 2 幕", "Scene 2", "Màn 2", "Babak 2"),
                 "label": q("主・基督・獨生子", "Lord · Christ · Only Son", "Chúa · Christ · Con Một", "Tuhan · Kristus · Anak Tunggal"),
                 "creed": q("我信我主耶穌基督，上帝的獨生子。", "I believe in Jesus Christ His only Son our Lord.", "Tôi tin Chúa Giê-xu Christ, Con một Đức Chúa Trời.", "Aku percaya kepada Yesus Kristus, Anak Tunggal Tuhan kita."),
                 "steps": q("第 4–5 步：拍胸指天 → 眼前一指。", "Steps 4–5: heart+finger → finger before eyes.", "Bước 4–5: ngực+chỉ lên → ngón trước mắt.", "Langkah 4–5: dada+telunjuk → di depan mata."),
                 "worship": q("證道記下「耶穌是怎樣的一位」。", "In the sermon, jot what Jesus is like.", "Khi giảng, ghi Giê-xu là Đấng thế nào.", "Saat khotbah, catat seperti apakah Yesus."),
                 "join": q("「主」是信任，不是被控制。", "'Lord' is trust, not control.", "'Chúa' là tin cậy, không bị kiểm soát.", "'Tuhan' adalah kepercayaan, bukan dikuasai.")},
                {"id": "cross", "icon": "✝️", "badge": q("第 3 幕", "Scene 3", "Màn 3", "Babak 3"),
                 "label": q("十架：為我受死", "Cross: died for me", "Thập tự: chết vì tôi", "Salib: mati bagiku"),
                 "creed": q("在彼拉多手下受難，被釘十字架，受死。", "Suffered under Pilate, crucified, died.", "Chịu khổ dưới tay Phi-lát, bị đóng đinh, chịu chết.", "Menderita di bawah Pilatus, disalib, mati."),
                 "steps": q("第 8–9 步：被綁 → 十架。", "Steps 8–9: bound → cross.", "Bước 8–9: bị trói → thập tự.", "Langkah 8–9: terikat → salib."),
                 "worship": q("聖餐前：「主耶穌，謝謝你為我死。」", "Before Communion: 'Lord Jesus, thank You for dying for me.'", "Trước Tiệc Thánh: 'Chúa Giê-xu, cảm ơn Ngài đã chết vì con.'", "Sebelum Perjamuan: 'Tuhan Yesus, terima kasih Engkau mati bagiku.'"),
                 "join": q("重點是愛，不是血腥。", "Focus is love, not gore.", "Trọng tâm là tình yêu, không máu me.", "Fokusnya kasih, bukan gore.")},
            ],
            "care_note": q(
                "💛 降卑≠受虐合理化；權柄≠轄制；講十架不渲染血腥；不把「猶太人殺了耶穌」當民族標籤。",
                "💛 Humility ≠ justifying abuse; authority ≠ domination; no Cross gore; never ethnic-blame.",
                "💛 Khiêm nhường ≠ hợp thức hóa xâm hại; quyền ≠ áp bức; không máu me; không gắn nhãn dân tộc.",
                "💛 Kerendahan ≠ merasionalisasi kekerasan; otoritas ≠ dominasi; tanpa gore; tanpa label etnis.",
            ),
        },
        "hero_lead": q(
            "站在位置 2，深練第 4–9 步：從馬槽到十架——神的兒子真成為人，真為你死。",
            "Stand at Position 2; Steps 4–9: manger to cross—God's Son truly became human and died for you.",
            "Đứng Vị trí 2; Bước 4–9: máng cỏ đến thập tự—Con Đức Chúa Trời thật trở nên người và chết vì bạn.",
            "Berdiri di Posisi 2; Langkah 4–9: palungan sampai salib—Anak Allah benar-benar menjadi manusia dan mati bagimu.",
        ),
        "worship_bridge": q(
            "⛪ 主日對應：聖餐——記念「祂為我死」。（依所屬教會程序）",
            "⛪ Sunday link: Communion—remember 'He died for me.' (Follow your church.)",
            "⛪ Chúa Nhật: Tiệc Thánh—tưởng nhớ 'Ngài chết vì tôi.' (Theo Hội Thánh bạn.)",
            "⛪ Ibadah Minggu: Perjamuan—ingat 'Ia mati bagiku.' (Ikuti tata gereja.)",
        ),
        "take_home": q("同一雙手：抱過嬰孩，也為你張開在十字架上。", "The same hands cradled a child and opened for you on the cross.", "Cùng đôi tay bồng hài nhi và dang vì bạn trên thập tự.", "Tangan yang sama menggendong bayi dan terentang bagimu di salib."),
        "micro_theater": q("🎬 三幕：馬槽 → 主・基督・獨生子 → 十架。", "🎬 Three scenes: manger → Lord·Christ·Son → Cross.", "🎬 Ba màn: máng cỏ → Chúa·Christ·Con → thập tự.", "🎬 Tiga babak: palungan → Tuhan·Kristus·Anak → salib."),
        "one_action": q("這週每天做一次第 4 步，問：今天哪件事讓耶穌作主？", "Do Step 4 daily: Where will Jesus be Lord today?", "Mỗi ngày làm Bước 4: hôm nay việc nào để Giê-xu làm Chúa?", "Lakukan Langkah 4 setiap hari: di mana Yesus jadi Tuhan hari ini?"),
        "prayer_std": q(
            "主耶穌基督，上帝的獨生子，謝謝你道成肉身，走到十架為我死。教我用信任回應「我主」。阿們。",
            "Lord Jesus Christ, only Son of God, thank You for becoming flesh and dying for me. Teach me to answer 'my Lord' with trust. Amen.",
            "Lạy Chúa Giê-xu Christ, Con Một, cảm tạ Ngài đã thành xác thịt và chết vì con. Xin dạy con đáp 'Chúa tôi' bằng tin cậy. A-men.",
            "Tuhan Yesus Kristus, Anak Tunggal, terima kasih Engkau menjadi manusia dan mati bagiku. Ajar aku menjawab 'Tuhanku' dengan percaya. Amin.",
        ),
        "prayer_short": q("主耶穌，謝謝你為我降生、為我死。阿們。", "Lord Jesus, thank You for being born and dying for me. Amen.", "Chúa Giê-xu, cảm ơn Ngài đã giáng sinh và chết vì con. A-men.", "Tuhan Yesus, terima kasih Engkau lahir dan mati bagiku. Amin."),
        "name_cards": {
            "intro": q("點卡翻面：主・基督・獨生子與道成肉身：", "Tap to flip: Lord · Christ · Only Son and incarnation:", "Chạm lật thẻ: Chúa · Christ · Con Một và nhập thể:", "Ketuk balik: Tuhan · Kristus · Anak Tunggal dan inkarnasi:"),
            "items": [
                {"id": "jesus", "front": q("🕊️ 耶穌｜耶和華拯救", "🕊️ Jesus · the LORD saves", "🕊️ Giê-xu · Giê-hô-va cứu", "🕊️ Yesus · TUHAN menyelamatkan"),
                 "back": q("太 1:21：祂要將百姓從罪惡裡救出來。", "Matt 1:21: He shall save His people from their sins.", "Mat 1:21: Ngài sẽ cứu dân khỏi tội.", "Mat 1:21: Ia akan menyelamatkan umat dari dosa.")},
                {"id": "christ", "front": q("👑 基督｜受膏者", "👑 Christ · Anointed", "👑 Christ · Đấng được xức dầu", "👑 Kristus · Yang Diurapi"),
                 "back": q("先知、祭司、君王三職分集於一身。", "Prophet, priest, and king in one Person.", "Tiên tri, tế lễ và vua nơi một Đấng.", "Nabi, imam, dan raja dalam satu Pribadi.")},
                {"id": "lord", "front": q("🧭 我主｜方向盤", "🧭 Lord · Steering Wheel", "🧭 Chúa · Tay lái", "🧭 Tuhan · Kemudi"),
                 "back": q("所有權、優先權、指揮權歸祂——是信任，不是轄制。", "Ownership, priority, direction—trust, not domination.", "Quyền sở hữu, ưu tiên, hướng dẫn—tin cậy, không áp bức.", "Kepemilikan, prioritas, arah—kepercayaan, bukan dominasi.")},
                {"id": "son", "front": q("✨ 獨生子｜非受造", "✨ Only Son · not created", "✨ Con Một · không thọ tạo", "✨ Anak Tunggal · bukan ciptaan"),
                 "back": q("約 1:14：道成肉身，有恩典有真理。", "John 1:14: The Word became flesh, full of grace and truth.", "Giăng 1:14: Ngôi Lời thành xác thịt, đầy ơn và lẽ thật.", "Yoh 1:14: Firman menjadi manusia, penuh kasih karunia dan kebenaran.")},
            ],
            "care_note": q("💛 對童貞女生子有疑問很正常——可以帶著問題一起查經。", "💛 Doubts about the virgin birth are normal—bring questions to Scripture together.", "💛 Nghi vấn về giáng sinh đồng trinh là bình thường—cùng tra Kinh Thánh.", "💛 Keraguan soal kelahiran dari anak dara wajar—bawa pertanyaan ke Alkitab bersama."),
        },
        "confess_card": {
            "storage_key": "b100_t3_l3_note",
            "title": q("🌿 我的「祂為我」小卡", "🌿 My 'For Me' Card", "🌿 Thẻ 'Vì Tôi'", "🌿 Kartu 'Bagiku'"),
            "prompt": q("寫下一件今天要讓耶穌作主的事：", "Name one area to let Jesus be Lord today:", "Ghi một việc hôm nay để Giê-xu làm Chúa:", "Tuliskan satu area agar Yesus jadi Tuhan hari ini:"),
            "placeholder": q("主耶穌，今天在＿＿上，我願你作主。", "Lord Jesus, today in ___, be my Lord.", "Chúa Giê-xu, hôm nay trong ___, xin làm Chúa.", "Tuhan Yesus, hari ini dalam ___, jadilah Tuhanku."),
            "save_hint": q("只保存在你的本機瀏覽器，不會上傳。", "Saved only locally; never uploaded.", "Chỉ lưu cục bộ; không tải lên.", "Hanya tersimpan lokal; tidak diunggah."),
            "care_note": q("同一雙手為你張開在十字架上。", "The same hands opened for you on the cross.", "Cùng đôi tay dang vì bạn trên thập tự.", "Tangan yang sama terentang bagimu di salib."),
        },
        "action48": {
            "storage_key": "b100_t3_l3_action48",
            "label": q("48 小時行動打卡", "48-hour action check-in", "Đánh dấu hành động 48 giờ", "Centang aksi 48 jam"),
            "done": q("已完成：做第 4 步並把一件事交給主！", "Done: Step 4 + handed one matter to the Lord!", "Đã xong: Bước 4 + giao một việc cho Chúa!", "Selesai: Langkah 4 + serahkan satu perkara!"),
            "todo": q("尚未打卡——做一次第 4 步即可", "Not yet—do Step 4 once", "Chưa—làm Bước 4 một lần", "Belum—lakukan Langkah 4 sekali"),
        },
        "highlight_cards": [
            {"title": q("耶穌＝拯救", "Jesus = Salvation", "Giê-xu = Cứu Rỗi", "Yesus = Keselamatan"),
             "body": q("名字宣告：耶和華拯救。", "The name proclaims: the LORD saves.", "Danh tuyên bố: Giê-hô-va cứu.", "Nama menyatakan: TUHAN menyelamatkan.")},
            {"title": q("道成肉身", "Word Made Flesh", "Ngôi Lời thành xác thịt", "Firman menjadi manusia"),
             "body": q("真成為人——能體恤，也能拯救。", "Truly human—able to sympathize and save.", "Thật là người—cảm thương được và cứu được.", "Benar-benar manusia—dapat berbelas kasih dan menyelamatkan.")},
            {"title": q("為我死", "Died for Me", "Chết vì tôi", "Mati bagiku"),
             "body": q("歷史上的彼拉多，信仰上的「我信」。", "Pilate in history; 'I believe' in faith.", "Phi-lát trong lịch sử; 'tôi tin' trong đức tin.", "Pilatus dalam sejarah; 'aku percaya' dalam iman.")},
        ],
        "gestures": [
            {"step": 4, "title": q("第 4 步｜我信我主耶穌基督", "Step 4 · Jesus Christ our Lord", "Bước 4 · Chúa Giê-xu Christ", "Langkah 4 · Yesus Kristus Tuhan kita"),
             "cue": q("拍胸＋食指向上", "Heart + finger up", "Ngực + chỉ lên", "Dada + telunjuk"), "verse_ref": "Matt 1:21",
             "desc": q("生命方向盤交給這位救主。", "Life's steering wheel belongs to this Savior.", "Tay lái đời sống giao cho Đấng Cứu Rỗi.", "Kemudi hidup bagi Juruselamat ini.")},
            {"step": 5, "title": q("第 5 步｜獨生子", "Step 5 · Only Son", "Bước 5 · Con Một", "Langkah 5 · Anak Tunggal"),
             "cue": q("食指轉到眼前", "Finger before eyes", "Ngón trước mắt", "Telunjuk di depan mata"), "verse_ref": "John 1:14",
             "desc": q("非受造，與父同質。", "Not created; same essence with the Father.", "Không thọ tạo; đồng bản thể với Cha.", "Bukan ciptaan; sehakikat dengan Bapa.")},
            {"step": 6, "title": q("第 6 步｜聖靈感孕", "Step 6 · Conceived by the Spirit", "Bước 6 · Bởi Thánh Linh", "Langkah 6 · Dikandung Roh Kudus"),
             "cue": q("掌心外舉再降至腹前", "Palms rise then descend to abdomen", "Bàn tay giơ cao rồi hạ trước bụng", "Telapak naik lalu turun ke perut"), "verse_ref": "Luke 1:35",
             "desc": q("像鴿子降下。", "Like a dove descending.", "Như chim bồ câu hạ xuống.", "Seperti merpati turun.")},
            {"step": 7, "title": q("第 7 步｜馬利亞所生", "Step 7 · Born of Mary", "Bước 7 · Sanh bởi Ma-ri", "Langkah 7 · Lahir dari Maria"),
             "cue": q("兩掌相疊輕搖", "Stacked palms gently rock", "Hai bàn tay chồng nhẹ đưa", "Telapak bertumpuk mengayun"), "verse_ref": "John 1:14",
             "desc": q("創造主成了嬰孩。", "The Maker became an infant.", "Đấng Tạo Hóa thành hài nhi.", "Pencipta menjadi bayi.")},
            {"step": 8, "title": q("第 8 步｜彼拉多手下受難", "Step 8 · Suffered under Pilate", "Bước 8 · Chịu khổ dưới Phi-lát", "Langkah 8 · Menderita di bawah Pilatus"),
             "cue": q("雙手被綁前伸", "Bound hands forward", "Tay bị trói đưa trước", "Tangan terikat maju"), "verse_ref": "Phil 2:8",
             "desc": q("釘在真實歷史裡。", "Nailed into real history.", "Đóng vào lịch sử thật.", "Tertanam dalam sejarah nyata.")},
            {"step": 9, "title": q("第 9 步｜釘十字架受死", "Step 9 · Crucified and Died", "Bước 9 · Đóng đinh và chịu chết", "Langkah 9 · Disalib dan Mati"),
             "cue": q("兩臂平伸如十架", "Arms outstretched as a cross", "Hai tay dang như thập tự", "Lengan terentang seperti salib"), "verse_ref": "Isa 53:5",
             "desc": q("為我的過犯受害——重點是愛。", "Wounded for my transgressions—the focus is love.", "Vì tội tôi chịu thương khó—trọng tâm là tình yêu.", "Tertikam karena pelanggaranku—fokusnya kasih.")},
        ],
        "child": {
            "parent_tip": q("👨‍👩‍👧 用「謝謝耶穌為我來」；不細講酷刑。", "👨‍👩‍👧 Keep 'thank You Jesus for coming'; skip graphic details.", "👨‍👩‍👧 Giữ 'cảm ơn Giê-xu đã đến'; không kể bạo lực.", "👨‍👩‍👧 Fokuskan 'terima kasih Yesus datang'; lewati detail kekerasan."),
            "replay_hint": q("想再玩一次嗎？", "Play again?", "Chơi lại nhé?", "Main lagi?"),
            "goals": {
                "story": q("🎯 聽耶穌為我們來、為我們愛！", "🎯 Hear Jesus came and loves us!", "🎯 Nghe Giê-xu đến và yêu chúng mình!", "🎯 Dengar Yesus datang dan mengasihi kita!"),
                "climb": q("🎯 知道耶穌是救主。", "🎯 Know Jesus is Savior.", "🎯 Biết Giê-xu là Đấng Cứu Rỗi.", "🎯 Tahu Yesus adalah Juruselamat."),
                "match": q("🎯 把手勢和耶穌的路連起來！", "🎯 Match gestures to Jesus' path!", "🎯 Ghép động tác với đường đi của Giê-xu!", "🎯 Cocokkan gestur dengan jalan Yesus!"),
            },
            "story_frames": [
                q("1. 天使說要起名耶穌，因為祂要救人！", "1. An angel said to name Him Jesus—He will save!", "1. Thiên sứ bảo đặt tên Giê-xu—Ngài sẽ cứu!", "1. Malaikat berkata namai Dia Yesus—Ia akan menyelamatkan!"),
                q("2. 耶穌生在馬槽裡。", "2. Jesus was born in a manger.", "2. Giê-xu sinh trong máng cỏ.", "2. Yesus lahir di palungan."),
                q("3. 祂用愛摸病人、抱小孩。", "3. He touched the sick and held children.", "3. Ngài yêu người bệnh và bồng trẻ nhỏ.", "3. Ia menyentuh orang sakit dan menggendong anak-anak."),
                q("4. 祂為我們死在十字架上——好愛我們。", "4. He died on the cross for us—He loves us so much.", "4. Ngài chết trên thập tự vì chúng mình—rất yêu chúng mình.", "4. Ia mati di salib bagi kita—sangat mengasihi kita."),
            ],
            "activities": [
                q("✋ 口訣：拍胸認主，眼前獨子，馬槽到十架！", "✋ Rhyme: heart for Lord, finger for Son, manger to cross!", "✋ Khẩu quyết: ngực nhận Chúa, trước mắt Con, máng cỏ đến thập tự!", "✋ Slogan: dada untuk Tuhan, telunjuk Anak, palungan sampai salib!"),
                q("🎬 三幕小劇。", "🎬 Three mini-scenes.", "🎬 Ba phân cảnh.", "🎬 Tiga adegan."),
                q("🎨 畫一雙「為我張開」的手。", "🎨 Draw hands opened 'for me'.", "🎨 Vẽ đôi tay dang 'vì tôi'.", "🎨 Gambar tangan terbuka 'bagiku'."),
            ],
            "climb_qs": [
                {"q": q("1. 耶穌的名字意思是「耶和華拯救」嗎？", "1. Does Jesus mean 'the LORD saves'?", "1. Giê-xu nghĩa là 'Giê-hô-va cứu'?", "1. Apakah Yesus berarti 'TUHAN menyelamatkan'?"), "ans": True},
                {"q": q("2. 耶穌沒有真的來到世上嗎？", "2. Did Jesus never really come?", "2. Giê-xu không thật đến thế gian?", "2. Apakah Yesus tidak pernah benar-benar datang?"), "ans": False},
                {"q": q("3. 耶穌為我們死是因為愛我們嗎？", "3. Did Jesus die for us because He loves us?", "3. Giê-xu chết vì chúng mình vì yêu chúng mình?", "3. Apakah Yesus mati bagi kita karena mengasihi kita?"), "ans": True},
                {"q": q("4. 「我主」的意思是被欺負嗎？", "4. Does 'my Lord' mean being bullied?", "4. 'Chúa tôi' nghĩa là bị bắt nạt?", "4. Apakah 'Tuhanku' berarti digertak?"), "ans": False},
            ],
            "match_pairs": [
                {"id": "c1", "left": q("拍胸指天", "Heart + finger", "Ngực + chỉ lên", "Dada + telunjuk"), "right": q("我信我主", "I believe in my Lord", "Tôi tin Chúa tôi", "Aku percaya Tuhanku")},
                {"id": "c2", "left": q("眼前一指", "Finger before eyes", "Ngón trước mắt", "Telunjuk di depan mata"), "right": q("獨生子", "Only Son", "Con Một", "Anak Tunggal")},
                {"id": "c3", "left": q("搖籃手勢", "Cradle gesture", "Động tác bồng nôi", "Gestur menggendong"), "right": q("馬利亞所生", "Born of Mary", "Sanh bởi Ma-ri", "Lahir dari Maria")},
                {"id": "c4", "left": q("兩臂平伸", "Arms outstretched", "Hai tay dang", "Lengan terentang"), "right": q("釘十字架", "Crucified", "Bị đóng đinh", "Disalibkan")},
            ],
            "action": q("今天做第 4 步，說：「主耶穌，謝謝你愛我。」", "Do Step 4 today: 'Lord Jesus, thank You for loving me.'", "Hôm nay làm Bước 4: 'Chúa Giê-xu, cảm ơn Ngài yêu con.'", "Hari ini Langkah 4: 'Tuhan Yesus, terima kasih Engkau mengasihiku.'"),
            "reassurance": q("💛 十架不是來嚇你，是告訴你：你被愛。", "💛 The Cross is not to scare you—it says you are loved.", "💛 Thập tự không để dọa—nó bảo bạn được yêu.", "💛 Salib bukan untuk menakutimu—ia berkata kamu dikasihi."),
        },
        "advance": {
            "context": q("Kyrios / Christos / monogenēs 與約 1:14 守護「完全的神、完全的人」；彼拉多名字釘住歷史。", "Kyrios / Christos / monogenēs and John 1:14 guard fully God and fully human; Pilate nails history.", "Kyrios / Christos / monogenēs và Giăng 1:14 giữ trọn vẹn Đức Chúa Trời và người; Phi-lát neo lịch sử.", "Kyrios / Christos / monogenēs dan Yoh 1:14 menjaga sepenuhnya Allah dan manusia; Pilatus menambat sejarah."),
            "ext_guard": q("高階詞彙僅助理解；不把教義當棍子。", "Advanced terms only aid understanding; never weaponize doctrine.", "Thuật ngữ nâng cao chỉ hỗ trợ; không lấy giáo lý làm gậy.", "Istilah lanjutan hanya membantu; jangan senjata-doktrin."),
            "word_study": [
                {"term": q("Κύριος｜主", "Κύριος · Lord", "Κύριος · Chúa", "Κύριος · Tuhan"),
                 "gloss": q("所有權、優先權、指揮權", "Ownership, priority, direction", "Quyền sở hữu, ưu tiên, hướng dẫn", "Kepemilikan, prioritas, arah"),
                 "note": q("說「我主」是信任交託。", "Saying 'my Lord' is trusting surrender.", "Nói 'Chúa tôi' là tin cậy phó thác.", "Mengatakan 'Tuhanku' adalah penyerahan percaya."),
                 "links": [{"href": "https://www.blueletterbible.org/lexicon/g2962/kjv/tr/0-1/", "title": q("BLB｜G2962", "BLB | G2962", "BLB | G2962", "BLB | G2962")}]},
            ],
            "tensions": [
                {"title": q("① 完全的神 vs 完全的人", "1. Fully God vs Fully Human", "1. Trọn vẹn Đức Chúa Trời vs người", "1. Sepenuhnya Allah vs Manusia"),
                 "body": q("聖經兩者都守。", "Scripture holds both.", "Kinh Thánh giữ cả hai.", "Alkitab menjaga keduanya.")},
                {"title": q("② 歷史事實 vs 「我信」", "2. History vs 'I Believe'", "2. Lịch sử vs 'Tôi tin'", "2. Sejarah vs 'Aku Percaya'"),
                 "body": q("彼拉多釘住歷史；「我信」說為我。", "Pilate anchors history; 'I believe' says for me.", "Phi-lát neo lịch sử; 'tôi tin' nói vì tôi.", "Pilatus menambat sejarah; 'aku percaya' berkata bagiku.")},
            ],
            "god_views": [
                {"w": q("誤解：讓耶穌作主＝被控制。", "Misconception: Jesus as Lord = control.", "Hiểu lầm: Giê-xu làm Chúa = bị kiểm soát.", "Salah paham: Yesus jadi Tuhan = dikontrol."),
                 "t": q("醫治：把方向盤交給最愛你的救主。", "Healing: hand the wheel to the Savior who loves you most.", "Chữa lành: giao tay lái cho Đấng Cứu Rỗi yêu bạn nhất.", "Pemulihan: serahkan kemudi kepada Juruselamat yang paling mengasihimu.")},
            ],
            "reflection_qs": [
                q("今天哪件事要把方向盤交給主？", "What will you hand to the Lord today?", "Hôm nay việc nào giao tay lái cho Chúa?", "Perkara apa diserahkan kepada Tuhan hari ini?"),
                q("「完全的神／完全的人」哪一面比較安慰你？", "Which comforts you more: fully God or fully human?", "Mặt nào an ủi hơn: Đức Chúa Trời hay người?", "Sisi mana lebih menghibur: sepenuhnya Allah atau manusia?"),
            ],
            "c_radiant_links": [
                {"href": "https://www.crcna.org/welcome/beliefs/confessions/heidelberg-catechism", "title": q("海德堡要理｜基督", "Heidelberg · Christ", "Heidelberg · Christ", "Heidelberg · Kristus")},
            ],
        },
        "appendix": {
            "child_facilitation": q("兒童：溫暖三幕；不細述酷刑。", "Kids: warm three scenes; no torture detail.", "Thiếu nhi: ba màn ấm; không cực hình.", "Anak: tiga adegan hangat; tanpa siksaan."),
            "schedule": [
                q("① 位置 2＋第 4–9 步（8 分）", "1) Position 2 + Steps 4–9 (8 min)", "1) Vị trí 2 + Bước 4–9 (8 phút)", "1) Posisi 2 + Langkah 4–9 (8 mnt)"),
                q("② 三幕台＋翻卡（10 分）", "2) Three scenes + flip cards (10 min)", "2) Ba màn + thẻ (10 phút)", "2) Tiga babak + kartu (10 mnt)"),
                q("③ 共讀＋聖餐對照（10 分）", "3) Reading + Communion (10 min)", "3) Đọc + Tiệc Thánh (10 phút)", "3) Baca + Perjamuan (10 mnt)"),
                q("④ 分享＋第 4 步行動（7 分）", "4) Share + Step 4 action (7 min)", "4) Chia sẻ + Bước 4 (7 phút)", "4) Berbagi + Langkah 4 (7 mnt)"),
            ],
            "worship_guide": q("主日對應：聖餐／十架詩歌。依所屬教會程序。", "Sunday: Communion / cross hymn. Follow your church.", "Chúa Nhật: Tiệc Thánh / thánh ca thập tự. Theo Hội Thánh.", "Minggu: Perjamuan / kidung salib. Ikuti tata gereja."),
            "props": [q("位置 2 標記＋第 4–9 步圖", "Position 2 marker + Steps 4–9 chart", "Biển Vị trí 2 + Bước 4–9", "Penanda Posisi 2 + Langkah 4–9")],
            "sticking_points": [
                {"q": q("卡點：童貞女生子難信。", "Point: Virgin birth is hard.", "Điểm: Giáng sinh đồng trinh khó tin.", "Kendala: Kelahiran dari anak dara sulit."),
                 "a": q("疑問可以帶著；一起查經，不羞辱。", "Bring the question; study together without shame.", "Mang theo câu hỏi; cùng tra Kinh Thánh, không xấu hổ.", "Bawa pertanyaan; belajar bersama tanpa malu.")},
            ],
            "excuses": [
                {"q": q("「十架太血腥。」", "'The Cross is too bloody.'", "'Thập tự quá máu me.'", "'Salib terlalu berdarah.'"),
                 "a": q("我們可以只談「祂為我愛到底」。", "We can keep only 'He loved me to the end'.", "Chúng ta chỉ nói 'Ngài yêu tôi đến cùng'.", "Kita hanya berkata 'Ia mengasihiku sampai akhir'.")},
            ],
            "do_not_use_redbox": q(
                "🛡️ 不渲染酷刑；不用「不順服就不愛主」施壓；不把降卑合理化成受虐；不把「猶太人殺了耶穌」當民族標籤。",
                "🛡️ No torture gore; no 'disobey = do not love Jesus'; never justify abuse as humility; never ethnic-blame.",
                "🛡️ Không máu me; không ép 'không vâng = không yêu Chúa'; không hợp thức hóa xâm hại; không gắn nhãn dân tộc.",
                "🛡️ Tanpa gore; tanpa 'tidak taat = tidak mengasihi'; jangan merasionalisasi kekerasan; tanpa label etnis.",
            ),
            **safety_appendix_common(),
        },
    }

    write_pack(UNIT_ID, pack)
    write_reading_i18n(UNIT_ID, _reading(verses), expected_sections=6)

    # Sync scaffold builder main() to call this runtime for correctness
    builder = SCRIPTS / "build_t3_l3_study_pack.py"
    text = builder.read_text(encoding="utf-8")
    if "from _fill_t3_l3_runtime import main as _runtime_main" not in text:
        text = re.sub(
            r"\nif __name__ == \"__main__\":\n    main\(\)\n?\Z",
            "\n\ndef _delegated_main() -> None:\n"
            "    from _fill_t3_l3_runtime import main as _runtime_main\n"
            "    _runtime_main()\n\n"
            'if __name__ == "__main__":\n'
            "    _delegated_main()\n",
            text,
            count=1,
        )
        builder.write_text(text, encoding="utf-8")
        print("builder now delegates to runtime fill")


if __name__ == "__main__":
    main()
