# -*- coding: utf-8 -*-
"""Directly emit correct T4-T3-L4 study pack + reading_i18n (runtime fill)."""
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

UNIT_ID = "T4-T3-L4"
HERO = "assets/t3/T4-T3-L4_hero_notext.webp"
CHILD = "assets/t3/kids/T4-T3-L4_child_story.webp"
KEYS = ("46:15:20", "44:1:11", "58:7:25")
SCRIPTS = Path(__file__).resolve().parent


def _reading(verses: dict) -> dict:
    def vt(k, f):
        return _html.escape(verses[k][f], quote=False)

    def vr(k, lg):
        return _html.escape(verses[k]["ref"][lg], quote=False)

    en = f"""<h2>Risen, Ascended, Coming Again to Judge / L4 Son &middot; Lesson 4 of 10</h2>
<section class="b100r-sec tone-plain"><h3>1. Opening: Rising from the Lowest Point</h3>
<p>Still at <strong>Position 2</strong>, we practice <strong>Steps 10 to 15</strong>: buried; descended; rose the third day; ascended; seated at the right hand; coming again to judge.</p>
<blockquote class="b100r-verse">Buried; He descended to the dead; the third day He rose again from the dead; He ascended into heaven and sits at the right hand of God the Father Almighty; from there He will come to judge the living and the dead.</blockquote>
<p>The gestures draw a curve: squat to the lowest point, rise, lift to the eyes, lean right, descend again, then point above and below for judgment. Jesus walked death's lowest place and did not stay there.</p>
<ul>
<li><strong>Step 10</strong>: hands down, body bends/squats.</li>
<li><strong>Step 11</strong>: three fingers, then slowly stand with open hands.</li>
<li><strong>Step 12</strong>: index fingers rise from abdomen to eyes.</li>
<li><strong>Step 13</strong>: hands together lean to the right.</li>
<li><strong>Step 14</strong>: fingers descend from overhead to the chest.</li>
<li><strong>Step 15</strong>: point above then below the open left palm.</li>
</ul>
<figure class="b100r-fig"><img src="../../images/t4/t3/v3/v3_s010_gestures_2.jpg" alt="Source curriculum gestures steps 8 to 15" loading="lazy"><figcaption>Source curriculum: gestures (v3 slide 10)</figcaption></figure>
</section>
<section class="b100r-sec tone-worship"><h3>2. To Confess Is to Worship: Every Sunday Is Resurrection Day</h3>
<p>The church gathers on the first day of the week because Jesus rose. Every Sunday is a little Easter. Communion looks back to the Cross and forward: "until He comes" (1 Cor 11:26). (<strong>Follow your church's order.</strong>)</p>
<ul>
<li>On the way to church: "Lord Jesus, You are risen."</li>
<li>At Communion: remember "until He comes."</li>
<li>At the blessing: live this week as people who expect His return.</li>
</ul>
</section>
<section class="b100r-sec tone-word"><h3>3. Scripture &amp; Faith Context: Died, Rose, Reigns, Returns</h3>
<p><strong>Buried; descended</strong>: burial shows He truly died. "Hades/Sheol" means the place of the dead, not automatically "hell"; interpretations vary by church.</p>
<p><strong>Rose the third day</strong>: {vr("46:15:20","en")} — "{vt("46:15:20","kjv")}"</p>
<p><strong>Ascended; right hand</strong>: {vr("44:1:11","en")} — "{vt("44:1:11","kjv")}" and {vr("58:7:25","en")} — "{vt("58:7:25","kjv")}"</p>
<p><strong>Coming to judge</strong>: the Judge is the same One who died for us — seriousness with hope, never panic.</p>
<ol>
<li><strong>Already and not yet</strong>: He reigns; we still wait.</li>
<li><strong>Judgment's seriousness and hope's comfort</strong>: no date predictions; no terror tactics.</li>
</ol>
</section>
<section class="b100r-sec tone-walk"><h3>4. First Steps: One Picture &amp; One Action</h3>
<ul>
<li><strong>One picture</strong>: the empty tomb — "He is risen."</li>
<li><strong>One daily action</strong>: do Step 11 when you get up: "Lord Jesus, You are risen; I rise with hope."</li>
<li><strong>One Sunday action</strong>: notice one hymn or line about resurrection or His return.</li>
</ul>
</section>
<section class="b100r-sec tone-plain"><h3>5. Source Highlights: Hades, Third Day, Right Hand &amp; Return</h3>
<ul>
<li>Burial shows full humanity and prepares for resurrection.</li>
<li>Hades/Sheol is not the same word as Gehenna.</li>
<li>Ascension opens the age of the Spirit's presence (John 16:7) — continued in L5.</li>
<li>The right hand is acceptance, victory, and intercession.</li>
</ul>
<h4>Memory Verses (KJV)</h4>
<blockquote class="b100r-verse">"{vt("46:15:20","kjv")}" ({vr("46:15:20","en")})</blockquote>
<blockquote class="b100r-verse">"{vt("44:1:11","kjv")}" ({vr("44:1:11","en")})</blockquote>
<blockquote class="b100r-verse">"{vt("58:7:25","kjv")}" ({vr("58:7:25","en")})</blockquote>
</section>
<section class="b100r-sec tone-care"><h3>6. Pastoral Care: Hope, Not Panic; Judgment, Not Threats</h3>
<ul>
<li>Do not predict dates or create end-time panic.</li>
<li>Rapture/tribulation/millennium details follow your church; new believers keep "He will come again."</li>
<li>Do not use judgment to frighten people into decisions.</li>
<li>When burial/death themes touch fresh grief, pause and accompany first.</li>
<li>Heavy disclosures: receive, do not probe, refer; crisis does not wait.</li>
</ul>
</section>"""

    vi = f"""<h2>Sống Lại, Lên Trời, Tái Lâm và Phán Xét / L4 Con &middot; Bài 4 / 10</h2>
<section class="b100r-sec tone-plain"><h3>1. Mở đầu: Từ điểm thấp nhất đứng dậy</h3>
<p>Vẫn tại <strong>Vị trí 2</strong>, tập <strong>Bước 10 đến 15</strong>: chôn; xuống âm phủ; ngày thứ ba sống lại; lên trời; ngồi bên hữu; sẽ trở lại phán xét.</p>
<blockquote class="b100r-verse">Chôn; xuống âm phủ; ngày thứ ba từ kẻ chết sống lại; lên trời, ngồi bên hữu Đức Chúa Trời Toàn Năng; từ đó sẽ trở lại phán xét kẻ sống và kẻ chết.</blockquote>
<p>Động tác vẽ đường cong từ thấp đến cao: Giê-xu đi qua chỗ thấp nhất của sự chết và không dừng lại đó.</p>
<figure class="b100r-fig"><img src="../../images/t4/t3/v3/v3_s010_gestures_2.jpg" alt="Dong tac tin dieu" loading="lazy"><figcaption>Giao trinh goc: dong tac (slide v3 so 10)</figcaption></figure>
</section>
<section class="b100r-sec tone-worship"><h3>2. Xưng tín là thờ phượng: Mỗi Chúa Nhật là ngày phục sinh</h3>
<p>Hội Thánh nhóm vào ngày thứ nhất trong tuần vì Chúa sống lại. Tiệc Thánh nhìn về thập tự và hướng tới "cho đến khi Ngài đến" (1 Cô 11:26). (<strong>Theo Hội Thánh bạn.</strong>)</p>
</section>
<section class="b100r-sec tone-word"><h3>3. Kinh Thánh &amp; Bối cảnh đức tin</h3>
<p><strong>Sống lại</strong>: {vr("46:15:20","vi")} — "{vt("46:15:20","vi1934")}"</p>
<p><strong>Lên trời</strong>: {vr("44:1:11","vi")} — "{vt("44:1:11","vi1934")}"</p>
<p><strong>Bên hữu cầu thay</strong>: {vr("58:7:25","vi")} — "{vt("58:7:25","vi1934")}"</p>
<ol>
<li>Đã thắng, chưa trọn.</li>
<li>Phán xét nghiêm trang và hy vọng an ủi — không dự đoán ngày, không dọa.</li>
</ol>
</section>
<section class="b100r-sec tone-walk"><h3>4. Tân tín hữu bước đi thế nào?</h3>
<ul>
<li>1 hình ảnh: ngôi mộ trống.</li>
<li>1 hành động: buổi sáng làm Bước 11.</li>
<li>1 Chúa Nhật: để ý một câu về phục sinh hoặc tái lâm.</li>
</ul>
</section>
<section class="b100r-sec tone-plain"><h3>5. Trọng tâm giáo trình gốc</h3>
<ul>
<li>Âm phủ không đồng nghĩa địa ngục.</li>
<li>Bên hữu: được nhận, chiến thắng, cầu thay.</li>
<li>Lên trời mở thời Thánh Linh (Giăng 16:7) — L5 tiếp.</li>
</ul>
<h4>Câu gốc (VI 1934)</h4>
<blockquote class="b100r-verse">"{vt("46:15:20","vi1934")}" ({vr("46:15:20","vi")})</blockquote>
<blockquote class="b100r-verse">"{vt("44:1:11","vi1934")}" ({vr("44:1:11","vi")})</blockquote>
<blockquote class="b100r-verse">"{vt("58:7:25","vi1934")}" ({vr("58:7:25","vi")})</blockquote>
</section>
<section class="b100r-sec tone-care"><h3>6. Nhắc nhở chăn bầy</h3>
<ul>
<li>Không dự đoán ngày, không tạo hoảng loạn tận thế.</li>
<li>Không dùng phán xét để dọa người quyết định.</li>
<li>Khi đụng tang chế: dừng lại đồng hành trước.</li>
<li>Chia sẻ nặng: đón nhận, không gặng hỏi, chuyển tuyến; khủng hoảng không chờ.</li>
</ul>
</section>"""

    id_ = f"""<h2>Bangkit, Naik ke Surga, Datang Lagi untuk Menghakimi / L4 Anak &middot; Pelajaran 4 dari 10</h2>
<section class="b100r-sec tone-plain"><h3>1. Pembuka: Bangkit dari Titik Terendah</h3>
<p>Masih di <strong>Posisi 2</strong>, kita melatih <strong>Langkah 10 sampai 15</strong>: dikuburkan; turun ke tempat orang mati; hari ketiga bangkit; naik ke surga; duduk di sebelah kanan; akan datang menghakimi.</p>
<blockquote class="b100r-verse">Dikuburkan; turun ke tempat orang mati; pada hari yang ketiga bangkit pula dari antara orang mati; naik ke surga, duduk di sebelah kanan Allah Bapa yang Mahakuasa; dari sana Ia akan datang untuk menghakimi orang yang hidup dan yang mati.</blockquote>
<p>Gestur menggambar kurva dari terendah ke tertinggi: Yesus melewati tempat paling rendah dari kematian dan tidak tinggal di sana.</p>
<figure class="b100r-fig"><img src="../../images/t4/t3/v3/v3_s010_gestures_2.jpg" alt="Gestures source curriculum" loading="lazy"><figcaption>Materi sumber: gerakan (slide v3 nomor 10)</figcaption></figure>
</section>
<section class="b100r-sec tone-worship"><h3>2. Mengaku Iman adalah Menyembah: Setiap Minggu adalah Hari Kebangkitan</h3>
<p>Gereja berkumpul pada hari pertama minggu karena Yesus bangkit. Perjamuan menoleh ke salib dan maju: "sampai Ia datang" (1 Kor 11:26). (<strong>Ikuti tata gereja Anda.</strong>)</p>
</section>
<section class="b100r-sec tone-word"><h3>3. Alkitab &amp; Konteks Iman</h3>
<p><strong>Bangkit</strong>: {vr("46:15:20","id")} — "{vt("46:15:20","id_ayt")}"</p>
<p><strong>Naik ke surga</strong>: {vr("44:1:11","id")} — "{vt("44:1:11","id_ayt")}"</p>
<p><strong>Di sebelah kanan berdoa syafaat</strong>: {vr("58:7:25","id")} — "{vt("58:7:25","id_ayt")}"</p>
<ol>
<li>Sudah menang, belum sempurna.</li>
<li>Keseriusan penghakiman dan penghiburan pengharapan — tanpa prediksi tanggal, tanpa teror.</li>
</ol>
</section>
<section class="b100r-sec tone-walk"><h3>4. Langkah Awal</h3>
<ul>
<li>1 gambaran: kubur kosong.</li>
<li>1 aksi harian: lakukan Langkah 11 saat bangun.</li>
<li>1 aksi Minggu: perhatikan satu baris tentang kebangkitan atau kedatangan-Nya.</li>
</ul>
</section>
<section class="b100r-sec tone-plain"><h3>5. Sorotan Materi Sumber</h3>
<ul>
<li>Hades/Sheol tidak sama dengan Gehenna.</li>
<li>Sebelah kanan: penerimaan, kemenangan, syafaat.</li>
<li>Kenaikan membuka zaman kehadiran Roh (Yoh 16:7) — dilanjutkan L5.</li>
</ul>
<h4>Ayat Hafalan (ID AYT)</h4>
<blockquote class="b100r-verse">"{vt("46:15:20","id_ayt")}" ({vr("46:15:20","id")})</blockquote>
<blockquote class="b100r-verse">"{vt("44:1:11","id_ayt")}" ({vr("44:1:11","id")})</blockquote>
<blockquote class="b100r-verse">"{vt("58:7:25","id_ayt")}" ({vr("58:7:25","id")})</blockquote>
</section>
<section class="b100r-sec tone-care"><h3>6. Penggembalaan</h3>
<ul>
<li>Jangan memprediksi tanggal atau menciptakan panik akhir zaman.</li>
<li>Jangan memakai penghakiman untuk menakut-nakuti keputusan.</li>
<li>Saat tema penguburan menyentuh duka segar: berhenti dan dampingi dulu.</li>
<li>Cerita berat: terima, jangan mengorek, rujuk; krisis tidak menunggu.</li>
</ul>
</section>"""

    return {
        "en": {"summary": "Full lesson text (quiet reading)", "meta": "~1500 words · ~8 min", "html": en},
        "vi": {"summary": "Bai doc day du (doc tinh tam)", "meta": "~1400 tu · ~8 phut", "html": vi},
        "id": {"summary": "Bacaan lengkap pelajaran (baca tenang)", "meta": "~1400 kata · ~8 menit", "html": id_},
    }


def main() -> None:
    verses = load_canon_verses()
    for k in KEYS:
        if k not in verses:
            raise KeyError(k)

    pack = base_pack_shell(
        unit_id=UNIT_ID,
        title=q(
            "復活、升天、再來與審判",
            "Risen, Ascended, Coming Again to Judge",
            "Sống Lại, Lên Trời, Tái Lâm và Phán Xét",
            "Bangkit, Naik ke Surga, Datang Lagi untuk Menghakimi",
        ),
        hero=HERO,
        child=CHILD,
        gallery=["../../images/t4/t3/v3/v3_s010_gestures_2.jpg"],
        scripture_primary=scripture_from_key(verses, "46:15:20"),
        memory_keys=list(KEYS),
        can_do=q(
            "能站在位置 2 做出第 10–15 步，說出復活・升天・再來與審判的核心，並以盼望而非恐慌回應。",
            "Stand at Position 2 for Steps 10–15, explain risen·ascended·return·judgment, and respond with hope not panic.",
            "Đứng Vị trí 2 làm Bước 10–15, nêu sống lại·lên trời·tái lâm·phán xét, đáp bằng hy vọng chứ không hoảng loạn.",
            "Berdiri di Posisi 2 untuk Langkah 10–15, menjelaskan bangkit·naik·datang lagi·penghakiman, merespons dengan pengharapan bukan panik.",
        ),
        hymn_refs=[
            q("《基督已經復活了》", "Christ Is Risen", "Đấng Christ Đã Sống Lại", "Kristus Sudah Bangkit"),
            q("《主必要再來》", "The Lord Will Come Again", "Chúa Ắt Sẽ Trở Lại", "Tuhan Pasti Datang Lagi"),
        ],
        rag_boundary=q(
            "不預測日期、不製造末日恐慌；不用審判嚇人；陰間細節依所屬教會；陪伴哀傷先於講解。",
            "No date predictions or end-time panic; no judgment threats; Hades details follow your church; accompany grief before teaching.",
            "Không dự đoán ngày, không hoảng loạn tận thế; không dùng phán xét dọa; chi tiết âm phủ theo Hội Thánh; đồng hành tang chế trước.",
            "Tanpa prediksi tanggal atau panik akhir zaman; tanpa ancaman penghakiman; detail Hades ikuti gereja; dampingi duka sebelum mengajar.",
        ),
    )

    pack["slides"] = [
        {"slide_no": 1, "layout": "hero", "title": q("最低到至高", "Lowest to Highest", "Từ thấp đến cao", "Dari Terendah ke Tertinggi"),
         "bullets": {"zh-Hant": ["第 10–15 步曲線", "祂沒有停在最低處"], "en": ["Steps 10–15 curve", "He did not stay at the lowest"], "vi": ["Đường cong Bước 10–15", "Ngài không dừng ở chỗ thấp nhất"], "id": ["Kurva Langkah 10–15", "Ia tidak tinggal di titik terendah"]},
         "speaker_note": q("位置 2，深練第 10–15 步。", "Position 2; Steps 10–15.", "Vị trí 2; Bước 10–15.", "Posisi 2; Langkah 10–15.")},
        {"slide_no": 2, "layout": "content", "title": q("空墳墓", "Empty Tomb", "Ngôi mộ trống", "Kubur Kosong"),
         "bullets": {"zh-Hant": ["初熟的果子", "我們的保證"], "en": ["Firstfruits", "Our guarantee"], "vi": ["Trái đầu mùa", "Bảo đảm của chúng ta"], "id": ["Buah sulung", "Jaminan kita"]},
         "speaker_note": q("林前 15:20。", "1 Cor 15:20.", "1 Cô 15:20.", "1 Kor 15:20.")},
        {"slide_no": 3, "layout": "content", "title": q("升天與右邊", "Ascension & Right Hand", "Lên trời & bên hữu", "Kenaikan & Sebelah Kanan"),
         "bullets": {"zh-Hant": ["祂怎樣去還要怎樣來", "長遠活著替我們祈求"], "en": ["As He went, so He will come", "He ever lives to intercede"], "vi": ["Ngài đi thế nào sẽ trở lại thế ấy", "Ngài hằng sống cầu thay"], "id": ["Seperti Ia pergi, Ia akan datang", "Ia senantiasa hidup untuk bersyafaat"]},
         "speaker_note": q("徒 1:11；來 7:25。", "Acts 1:11; Heb 7:25.", "Công 1:11; Hê 7:25.", "Kis 1:11; Ibr 7:25.")},
        {"slide_no": 4, "layout": "content", "title": q("主日＝復活日", "Sunday = Resurrection Day", "Chúa Nhật = ngày phục sinh", "Minggu = Hari Kebangkitan"),
         "bullets": {"zh-Hant": ["直等到他來", "依所屬教會程序"], "en": ["Until He comes", "Follow your church"], "vi": ["Cho đến khi Ngài đến", "Theo Hội Thánh bạn"], "id": ["Sampai Ia datang", "Ikuti tata gereja"]},
         "speaker_note": q("林前 11:26。", "1 Cor 11:26.", "1 Cô 11:26.", "1 Kor 11:26.")},
        {"slide_no": 5, "layout": "content", "title": q("盼望不是恐慌", "Hope Not Panic", "Hy vọng không hoảng loạn", "Pengharapan Bukan Panik"),
         "bullets": {"zh-Hant": ["不預測日期", "審判者就是救主"], "en": ["No date predictions", "The Judge is the Savior"], "vi": ["Không dự đoán ngày", "Đấng phán xét chính là Đấng Cứu Rỗi"], "id": ["Tanpa prediksi tanggal", "Hakim adalah Juruselamat"]},
         "speaker_note": q("太 24:36。", "Matt 24:36.", "Mat 24:36.", "Mat 24:36.")},
    ]

    pack["flashcards"] = [
        {"id": "t3l4-fc-1", "verse_key": "46:15:20",
         "front": q("「初熟的果子」指什麼？", "What are 'firstfruits'?", "'Trái đầu mùa' nghĩa gì?", "Apa arti 'buah sulung'?"),
         "back": q("基督已復活，是我們將來復活的保證（林前 15:20）。", "Christ is risen as the guarantee of our future resurrection (1 Cor 15:20).", "Đấng Christ đã sống lại, bảo đảm sự sống lại của chúng ta (1 Cô 15:20).", "Kristus sudah bangkit sebagai jaminan kebangkitan kita (1 Kor 15:20).")},
        {"id": "t3l4-fc-2", "verse_key": "44:1:11",
         "front": q("天使在升天時宣告什麼？", "What did the angels announce at the Ascension?", "Thiên sứ loan báo gì lúc Ngài lên trời?", "Apa yang diberitakan malaikat saat kenaikan?"),
         "back": q("祂怎樣往天上去，還要怎樣來（徒 1:11）。", "As you saw Him go into heaven, so He will come (Acts 1:11).", "Ngài đi thế nào sẽ trở lại thế ấy (Công 1:11).", "Seperti kamu melihat Dia naik ke surga, demikian Ia akan datang (Kis 1:11).")},
        {"id": "t3l4-fc-3", "verse_key": "58:7:25",
         "front": q("坐在右邊做什麼？", "What does He do at the right hand?", "Ngồi bên hữu Ngài làm gì?", "Apa yang Ia lakukan di sebelah kanan?"),
         "back": q("長遠活著，替我們祈求；能拯救到底（來 7:25）。", "He ever lives to make intercession; able to save to the uttermost (Heb 7:25).", "Ngài hằng sống cầu thay; cứu được trọn vẹn (Hê 7:25).", "Ia senantiasa hidup untuk bersyafaat; sanggup menyelamatkan sepenuhnya (Ibr 7:25).")},
    ]

    pack["quiz"] = [
        {"id": "t3l4-q1", "verse_key": "46:15:20",
         "question": q("「已經得勝、尚未完全」正確理解？", "Right understanding of already / not yet?", "Hiểu đúng 'đã thắng / chưa trọn'?", "Pemahaman benar sudah menang / belum sempurna?"),
         "options": {"zh-Hant": ["耶穌已復活掌權，但我們仍等候祂再來，苦難仍可能存在", "信了就永遠不會再有任何苦難", "復活還沒發生所以沒有盼望", "可以預測再來的年月"], "en": ["Jesus already reigns risen, yet we await His return; suffering may remain", "Faith guarantees zero hardship forever", "Resurrection has not happened so there is no hope", "We may predict the year and month of His return"], "vi": ["Giê-xu đã sống lại cầm quyền, nhưng chúng ta vẫn chờ Ngài trở lại; hoạn nạn vẫn có thể có", "Tin rồi thì không còn khổ nữa", "Chưa phục sinh nên không có hy vọng", "Có thể đoán năm tháng Ngài trở lại"], "id": ["Yesus sudah bangkit berkuasa, namun kita menanti kedatangan-Nya; penderitaan masih mungkin ada", "Iman menjamin nol penderitaan selamanya", "Kebangkitan belum terjadi jadi tak ada pengharapan", "Kita boleh memprediksi tahun dan bulan kedatangan-Nya"]},
         "answer_index": 0, "explanation": q("已經與尚未要一起守住。", "Hold already and not yet together.", "Giữ cả đã thắng và chưa trọn.", "Pegang sudah dan belum bersama.")},
        {"id": "t3l4-q2", "verse_key": "44:1:11",
         "question": q("談主再來時最該避免什麼？", "What should we most avoid when teaching His return?", "Khi nói về tái lâm nên tránh gì nhất?", "Apa yang paling harus dihindari saat mengajar kedatangan-Nya?"),
         "options": {"zh-Hant": ["預測日期、製造末日恐慌", "提醒主必再來", "在聖餐記得「直等到他來」", "用盼望鼓勵哀傷者"], "en": ["Predicting dates and creating end-time panic", "Remembering He will come again", "Recalling 'until He comes' at Communion", "Encouraging the grieving with hope"], "vi": ["Dự đoán ngày và tạo hoảng loạn tận thế", "Nhắc Ngài ắt trở lại", "Nhớ 'cho đến khi Ngài đến' nơi Tiệc Thánh", "Dùng hy vọng khích lệ người tang chế"], "id": ["Memprediksi tanggal dan menciptakan panik akhir zaman", "Mengingatkan Ia pasti datang lagi", "Mengingat 'sampai Ia datang' di Perjamuan", "Menguatkan yang berduka dengan pengharapan"]},
         "answer_index": 0, "explanation": q("太 24:36：那日子那時辰沒有人知道。", "Matt 24:36: of that day and hour knows no one.", "Mat 24:36: không ai biết ngày và giờ ấy.", "Mat 24:36: tentang hari dan saat itu tidak seorang pun yang tahu.")},
        {"id": "t3l4-q3", "verse_key": "58:7:25",
         "question": q("「審判活人死人」對信徒最正確的態度？", "Best posture toward 'judge the living and the dead' for believers?", "Thái độ đúng nhất với 'phán xét kẻ sống kẻ chết'?", "Sikap terbaik terhadap 'menghakimi orang hidup dan mati'?"),
         "options": {"zh-Hant": ["審判者就是為我們死而復活的救主——嚴肅且有盼望", "用地獄細節逼人決志", "覺得審判與我無關可以忽視", "只對別人講審判，從不省察自己"], "en": ["The Judge is the Savior who died and rose for us—serious and hopeful", "Use hell details to force decisions", "Judgment is irrelevant so ignore it", "Preach judgment only at others, never self-examine"], "vi": ["Đấng phán xét chính là Đấng Cứu Rỗi đã chết và sống lại vì chúng ta—nghiêm trang và có hy vọng", "Dùng chi tiết địa ngục ép quyết định", "Phán xét chẳng liên quan nên bỏ qua", "Chỉ nói phán xét cho người khác, không tự xét"], "id": ["Hakim adalah Juruselamat yang mati dan bangkit bagi kita—serius dan penuh pengharapan", "Pakai detail neraka memaksa keputusan", "Penghakiman tak relevan jadi diabaikan", "Hanya mengkhotbahkan penghakiman bagi orang lain"]},
         "answer_index": 0, "explanation": q("審判的主就是代求的主（來 7:25）。", "The Judge is also the Intercessor (Heb 7:25).", "Đấng phán xét cũng là Đấng cầu thay (Hê 7:25).", "Hakim juga adalah Pengantara yang bersyafaat (Ibr 7:25).")},
    ]

    pack["proto_content"] = {
        "curve_desk": {
            "intro": q("點選四站曲線台：最低 → 復活 → 升天右邊 → 再來審判。", "Tap four stations: lowest → risen → ascended/right hand → return/judge.", "Chạm bốn trạm: thấp nhất → sống lại → lên trời/bên hữu → tái lâm/phán xét.", "Ketuk empat stasiun: terendah → bangkit → naik/sebelah kanan → datang/hakim."),
            "positions": [
                {"id": "lowest", "icon": "⬇️", "badge": q("第 1 站", "Station 1", "Trạm 1", "Stasiun 1"),
                 "label": q("埋葬；降在陰間", "Buried; Descended", "Chôn; xuống âm phủ", "Dikuburkan; Turun"),
                 "creed": q("真的死了；陰間＝死人之處（細節依所屬教會）。", "Truly died; Hades = place of the dead (details follow your church).", "Thật sự chết; âm phủ = chỗ người chết (chi tiết theo Hội Thánh).", "Benar-benar mati; Hades = tempat orang mati (detail ikuti gereja)."),
                 "steps": q("第 10 步：兩手垂下，身體蹲到最低（可坐著低頭代替）。", "Step 10: hands down, squat lowest (or sit and bow).", "Bước 10: tay buông, cúi thấp nhất (có thể ngồi cúi).", "Langkah 10: tangan turun, jongkok terendah (atau duduk menunduk)."),
                 "worship": q("陪伴哀傷者時先停下來，再談盼望。", "With the grieving, pause first, then speak hope.", "Với người tang chế, dừng lại trước, rồi nói hy vọng.", "Dengan yang berduka, berhenti dulu, lalu bicara pengharapan."),
                 "join": q("祂走過最低處，沒有停在那裡。", "He walked the lowest place and did not stay there.", "Ngài đi qua chỗ thấp nhất và không dừng lại đó.", "Ia melewati titik terendah dan tidak tinggal di sana.")},
                {"id": "rise", "icon": "🌅", "badge": q("第 2 站", "Station 2", "Trạm 2", "Stasiun 2"),
                 "label": q("第三天復活", "Rose the Third Day", "Ngày thứ ba sống lại", "Bangkit pada Hari Ketiga"),
                 "creed": q("空墳墓是最好的消息；祂是初熟的果子。", "The empty tomb is the best news; He is the firstfruits.", "Ngôi mộ trống là tin tốt nhất; Ngài là trái đầu mùa.", "Kubur kosong adalah kabar terbaik; Ia buah sulung."),
                 "steps": q("第 11 步：三指 → 慢慢站起，兩手開到胸前。", "Step 11: three fingers → slowly stand, hands open to chest.", "Bước 11: ba ngón → đứng dậy chậm, tay mở trước ngực.", "Langkah 11: tiga jari → berdiri perlahan, tangan terbuka ke dada."),
                 "worship": q("每個主日都是小小的復活節。", "Every Sunday is a little Easter.", "Mỗi Chúa Nhật là một lễ Phục Sinh nhỏ.", "Setiap Minggu adalah Paskah kecil."),
                 "join": q("起床時說：主耶穌，你復活了。", "On rising: Lord Jesus, You are risen.", "Khi thức dậy: Chúa Giê-xu, Ngài đã sống lại.", "Saat bangun: Tuhan Yesus, Engkau bangkit.")},
                {"id": "ascend", "icon": "⬆️", "badge": q("第 3 站", "Station 3", "Trạm 3", "Stasiun 3"),
                 "label": q("升天，坐在右邊", "Ascended; Seated at the Right Hand", "Lên trời; ngồi bên hữu", "Naik; Duduk di Sebelah Kanan"),
                 "creed": q("蒙悅納、得勝、掌權；長遠活著替我們祈求。", "Accepted, victorious, reigning; He ever lives to intercede.", "Được nhận, chiến thắng, cầm quyền; hằng sống cầu thay.", "Diterima, menang, berkuasa; senantiasa hidup bersyafaat."),
                 "steps": q("第 12–13 步：食指升到眼前 → 合十傾向右邊。", "Steps 12–13: fingers rise to eyes → hands lean right.", "Bước 12–13: ngón lên đến mắt → chắp tay nghiêng phải.", "Langkah 12–13: jari naik ke mata → tangan condong kanan."),
                 "worship": q("禱告時記得：有一位在右邊為你代求。", "In prayer: Someone at the right hand intercedes for you.", "Khi cầu nguyện: Có Đấng bên hữu cầu thay cho bạn.", "Dalam doa: Ada Yang di sebelah kanan bersyafaat bagimu."),
                 "join": q("祂怎樣去，還要怎樣來。", "As He went, so He will come.", "Ngài đi thế nào sẽ trở lại thế ấy.", "Seperti Ia pergi, Ia akan datang.")},
                {"id": "return", "icon": "⚖️", "badge": q("第 4 站", "Station 4", "Trạm 4", "Stasiun 4"),
                 "label": q("再來審判", "Coming to Judge", "Tái lâm phán xét", "Datang untuk Menghakimi"),
                 "creed": q("審判活人死人——審判者就是救主。", "Judge the living and the dead—the Judge is the Savior.", "Phán xét kẻ sống kẻ chết—Đấng phán xét chính là Đấng Cứu Rỗi.", "Menghakimi orang hidup dan mati—Hakim adalah Juruselamat."),
                 "steps": q("第 14–15 步：從頭頂降下 → 點掌上、掌下。", "Steps 14–15: descend from overhead → point above and below the palm.", "Bước 14–15: từ đỉnh đầu hạ xuống → chỉ trên và dưới lòng bàn tay.", "Langkah 14–15: turun dari atas kepala → tunjuk atas dan bawah telapak."),
                 "worship": q("聖餐記得「直等到他來」。", "At Communion remember 'until He comes'.", "Nơi Tiệc Thánh nhớ 'cho đến khi Ngài đến'.", "Di Perjamuan ingat 'sampai Ia datang'."),
                 "join": q("嚴肅且有盼望；不預測日期、不用恐嚇。", "Serious and hopeful; no date predictions, no threats.", "Nghiêm trang và có hy vọng; không đoán ngày, không dọa.", "Serius dan penuh pengharapan; tanpa prediksi tanggal, tanpa ancaman.")},
            ],
            "care_note": q(
                "💛 盼望不是恐慌；審判不是嚇人；不預測日期；講到埋葬／死人時先陪伴哀傷。",
                "💛 Hope not panic; judgment not threats; no date predictions; accompany grief when burial/death themes arise.",
                "💛 Hy vọng không hoảng loạn; phán xét không để dọa; không đoán ngày; khi đụng tang chế hãy đồng hành trước.",
                "💛 Pengharapan bukan panik; penghakiman bukan ancaman; tanpa prediksi tanggal; dampingi duka saat tema penguburan muncul.",
            ),
        },
        "hero_lead": q(
            "站在位置 2，深練第 10–15 步：從最低處起來——復活、升天、再來與審判。",
            "Stand at Position 2; Steps 10–15: rising from the lowest—risen, ascended, coming to judge.",
            "Đứng Vị trí 2; Bước 10–15: từ thấp nhất đứng dậy—sống lại, lên trời, tái lâm phán xét.",
            "Berdiri di Posisi 2; Langkah 10–15: bangkit dari terendah—bangkit, naik, datang menghakimi.",
        ),
        "worship_bridge": q(
            "⛪ 主日對應：每個主日都是復活日；聖餐「直等到他來」。（依所屬教會程序）",
            "⛪ Sunday link: every Sunday is Resurrection Day; Communion 'until He comes.' (Follow your church.)",
            "⛪ Chúa Nhật: mỗi Chúa Nhật là ngày phục sinh; Tiệc Thánh 'cho đến khi Ngài đến.' (Theo Hội Thánh bạn.)",
            "⛪ Ibadah Minggu: setiap Minggu adalah hari kebangkitan; Perjamuan 'sampai Ia datang.' (Ikuti tata gereja.)",
        ),
        "take_home": q("祂走過最低處，卻沒有停在那裡——空墳墓是最好的消息。", "He walked the lowest place and did not stay—the empty tomb is the best news.", "Ngài đi qua chỗ thấp nhất và không dừng—ngôi mộ trống là tin tốt nhất.", "Ia melewati titik terendah dan tidak tinggal—kubur kosong adalah kabar terbaik."),
        "micro_theater": q("📈 四站：蹲下 → 起來 → 升天右邊 → 再來審判。", "📈 Four stations: squat → rise → ascend/right hand → return/judge.", "📈 Bốn trạm: cúi → đứng → lên trời/bên hữu → tái lâm/phán xét.", "📈 Empat stasiun: jongkok → bangkit → naik/kanan → datang/hakim."),
        "one_action": q("這週每天起床做第 11 步，說：「主耶穌，你復活了；今天我也帶著盼望起來。」", "Each morning do Step 11: 'Lord Jesus, You are risen; I rise with hope today.'", "Mỗi sáng làm Bước 11: 'Chúa Giê-xu, Ngài đã sống lại; hôm nay con cũng đứng dậy với hy vọng.'", "Tiap pagi lakukan Langkah 11: 'Tuhan Yesus, Engkau bangkit; hari ini aku bangkit dengan pengharapan.'"),
        "prayer_std": q(
            "復活的主耶穌，謝謝你沒有停在最低處。教我用盼望而非恐慌等候你再來；在憂傷中記得你在右邊為我祈求。阿們。",
            "Risen Lord Jesus, thank You for not staying at the lowest place. Teach me to await Your return with hope, not panic; in sorrow remember You intercede at the right hand. Amen.",
            "Lạy Chúa Giê-xu đã sống lại, cảm tạ Ngài không dừng ở chỗ thấp nhất. Xin dạy con chờ Ngài trở lại bằng hy vọng chứ không hoảng loạn; trong ưu sầu nhớ Ngài cầu thay bên hữu. A-men.",
            "Tuhan Yesus yang bangkit, terima kasih Engkau tidak tinggal di titik terendah. Ajar aku menanti kedatangan-Mu dengan pengharapan, bukan panik; dalam duka ingat Engkau bersyafaat di sebelah kanan. Amin.",
        ),
        "prayer_short": q("復活的主，謝謝你活著，也必再來。阿們。", "Risen Lord, thank You that You live and will come again. Amen.", "Lạy Chúa đã sống lại, cảm tạ Ngài đang sống và ắt trở lại. A-men.", "Tuhan yang bangkit, terima kasih Engkau hidup dan akan datang lagi. Amin."),
        "hope_cards": {
            "intro": q("點卡翻面：已經得勝 × 尚未完全；空墳墓；右邊代求；審判與盼望：", "Tap to flip: already×not yet; empty tomb; right-hand intercession; judgment and hope:", "Chạm lật thẻ: đã thắng×chưa trọn; mộ trống; cầu thay bên hữu; phán xét và hy vọng:", "Ketuk balik: sudah×belum; kubur kosong; syafaat sebelah kanan; penghakiman dan pengharapan:"),
            "items": [
                {"id": "already", "front": q("🌅 已經得勝 × 尚未完全", "🌅 Already × Not Yet", "🌅 Đã thắng × Chưa trọn", "🌅 Sudah Menang × Belum Sempurna"),
                 "back": q("祂已復活掌權；世界仍有痛苦，我們仍等候再來。", "He already reigns risen; pain remains while we await His return.", "Ngài đã sống lại cầm quyền; đau khổ vẫn còn khi chúng ta chờ tái lâm.", "Ia sudah bangkit berkuasa; penderitaan masih ada sementara kita menanti kedatangan-Nya.")},
                {"id": "tomb", "front": q("🪦 空墳墓", "🪦 Empty Tomb", "🪦 Ngôi mộ trống", "🪦 Kubur Kosong"),
                 "back": q("林前 15:20：祂是睡了之人初熟的果子。", "1 Cor 15:20: He is the firstfruits of those who slept.", "1 Cô 15:20: Ngài là trái đầu mùa của kẻ ngủ.", "1 Kor 15:20: Ia adalah buah sulung dari orang-orang yang tidur.")},
                {"id": "right", "front": q("🙏 右邊代求", "🙏 Right-hand Intercession", "🙏 Cầu thay bên hữu", "🙏 Syafaat Sebelah Kanan"),
                 "back": q("來 7:25：祂長遠活著，替他們祈求。", "Heb 7:25: He ever lives to make intercession for them.", "Hê 7:25: Ngài hằng sống để cầu thay cho họ.", "Ibr 7:25: Ia senantiasa hidup untuk bersyafaat bagi mereka.")},
                {"id": "judge", "front": q("⚖️ 審判者＝救主", "⚖️ Judge = Savior", "⚖️ Đấng phán xét = Đấng Cứu Rỗi", "⚖️ Hakim = Juruselamat"),
                 "back": q("嚴肅且有盼望；不用恐嚇，不預測日期。", "Serious and hopeful; no threats, no date predictions.", "Nghiêm trang và có hy vọng; không dọa, không đoán ngày.", "Serius dan penuh pengharapan; tanpa ancaman, tanpa prediksi tanggal.")},
            ],
            "care_note": q("💛 講到埋葬／死人時，若有人剛失去親友，先停下來陪伴。", "💛 When burial/death themes arise, if someone is freshly bereaved, pause and accompany first.", "💛 Khi đụng chôn/cái chết, nếu ai vừa mất người thân, dừng lại đồng hành trước.", "💛 Saat tema penguburan/kematian muncul, bila ada yang baru berkabung, berhenti dan dampingi dulu."),
        },
        "confess_card": {
            "storage_key": "b100_t3_l4_note",
            "title": q("🌿 我的復活盼望小卡", "🌿 My Resurrection Hope Card", "🌿 Thẻ Hy Vọng Phục Sinh", "🌿 Kartu Pengharapan Kebangkitan"),
            "prompt": q("寫下一句早晨的復活宣告，或一件你願用盼望而非恐慌面對的事：", "Write a morning resurrection confession, or one matter to face with hope not panic:", "Ghi một lời xưng phục sinh buổi sáng, hoặc một việc bạn muốn đối diện bằng hy vọng chứ không hoảng loạn:", "Tuliskan pengakuan kebangkitan pagi, atau satu perkara dihadapi dengan pengharapan bukan panik:"),
            "placeholder": q("主耶穌，你復活了；在＿＿上，我選擇盼望，不選擇恐慌。", "Lord Jesus, You are risen; in ___, I choose hope, not panic.", "Chúa Giê-xu, Ngài đã sống lại; trong ___, con chọn hy vọng, không chọn hoảng loạn.", "Tuhan Yesus, Engkau bangkit; dalam ___, aku memilih pengharapan, bukan panik."),
            "save_hint": q("只保存在你的本機瀏覽器，不會上傳。", "Saved only locally; never uploaded.", "Chỉ lưu cục bộ; không tải lên.", "Hanya tersimpan lokal; tidak diunggah."),
            "care_note": q("空墳墓是全世界最好的消息。", "The empty tomb is the world's best news.", "Ngôi mộ trống là tin tốt nhất thế gian.", "Kubur kosong adalah kabar terbaik di dunia."),
        },
        "action48": {
            "storage_key": "b100_t3_l4_action48",
            "label": q("48 小時行動打卡", "48-hour action check-in", "Đánh dấu hành động 48 giờ", "Centang aksi 48 jam"),
            "done": q("已完成：起床做第 11 步宣告復活盼望！", "Done: morning Step 11 resurrection hope!", "Đã xong: buổi sáng Bước 11 xưng hy vọng phục sinh!", "Selesai: pagi Langkah 11 pengharapan kebangkitan!"),
            "todo": q("尚未打卡——起床做一次第 11 步即可", "Not yet—do Step 11 once when you rise", "Chưa—khi thức dậy làm Bước 11 một lần", "Belum—saat bangun lakukan Langkah 11 sekali"),
        },
        "highlight_cards": [
            {"title": q("初熟的果子", "Firstfruits", "Trái đầu mùa", "Buah Sulung"),
             "body": q("祂的復活是我們將來復活的保證。", "His resurrection guarantees ours.", "Sự sống lại của Ngài bảo đảm sự sống lại của chúng ta.", "Kebangkitan-Nya menjamin kebangkitan kita.")},
            {"title": q("已經 × 尚未", "Already × Not Yet", "Đã × Chưa", "Sudah × Belum"),
             "body": q("祂已得勝；我們仍帶著盼望等候。", "He already won; we still wait with hope.", "Ngài đã thắng; chúng ta vẫn chờ với hy vọng.", "Ia sudah menang; kita masih menanti dengan pengharapan.")},
            {"title": q("審判者＝救主", "Judge = Savior", "Đấng phán xét = Đấng Cứu Rỗi", "Hakim = Juruselamat"),
             "body": q("嚴肅且有安慰；不用恐嚇。", "Serious yet comforting; no threats.", "Nghiêm trang mà an ủi; không dọa.", "Serius namun menghibur; tanpa ancaman.")},
        ],
        "gestures": [
            {"step": 10, "title": q("第 10 步｜埋葬；降在陰間", "Step 10 · Buried; Descended", "Bước 10 · Chôn; xuống âm phủ", "Langkah 10 · Dikuburkan; Turun"),
             "cue": q("兩手垂下，身體蹲到最低", "Hands down, squat lowest", "Tay buông, cúi thấp nhất", "Tangan turun, jongkok terendah"), "verse_ref": "Acts 2:27",
             "desc": q("真的死了；細節依所屬教會。", "Truly died; details follow your church.", "Thật sự chết; chi tiết theo Hội Thánh.", "Benar-benar mati; detail ikuti gereja.")},
            {"step": 11, "title": q("第 11 步｜第三天復活", "Step 11 · Rose the Third Day", "Bước 11 · Ngày thứ ba sống lại", "Langkah 11 · Bangkit Hari Ketiga"),
             "cue": q("三指 → 慢慢站起", "Three fingers → slowly stand", "Ba ngón → đứng dậy chậm", "Tiga jari → berdiri perlahan"), "verse_ref": "1 Cor 15:20",
             "desc": q("空墳墓；初熟的果子。", "Empty tomb; firstfruits.", "Ngôi mộ trống; trái đầu mùa.", "Kubur kosong; buah sulung.")},
            {"step": 12, "title": q("第 12 步｜升天", "Step 12 · Ascended", "Bước 12 · Lên trời", "Langkah 12 · Naik ke Surga"),
             "cue": q("食指從腹前升到眼前", "Index fingers rise abdomen to eyes", "Ngón từ bụng lên đến mắt", "Telunjuk naik dari perut ke mata"), "verse_ref": "Acts 1:11",
             "desc": q("祂怎樣去，還要怎樣來。", "As He went, so He will come.", "Ngài đi thế nào sẽ trở lại thế ấy.", "Seperti Ia pergi, Ia akan datang.")},
            {"step": 13, "title": q("第 13 步｜坐在右邊", "Step 13 · Seated at the Right Hand", "Bước 13 · Ngồi bên hữu", "Langkah 13 · Duduk di Sebelah Kanan"),
             "cue": q("兩手合十傾向右邊", "Hands together lean right", "Chắp tay nghiêng phải", "Tangan terkatup condong kanan"), "verse_ref": "Heb 7:25",
             "desc": q("蒙悅納、得勝、代求。", "Accepted, victorious, interceding.", "Được nhận, chiến thắng, cầu thay.", "Diterima, menang, bersyafaat.")},
            {"step": 14, "title": q("第 14 步｜將來降臨", "Step 14 · He Will Come Again", "Bước 14 · Sẽ trở lại", "Langkah 14 · Akan Datang Lagi"),
             "cue": q("食指從頭頂降到胸前", "Fingers descend overhead to chest", "Ngón từ đỉnh đầu hạ đến ngực", "Jari turun dari atas kepala ke dada"), "verse_ref": "Acts 1:11",
             "desc": q("不預測日期；帶著盼望等候。", "No date predictions; wait with hope.", "Không đoán ngày; chờ với hy vọng.", "Tanpa prediksi tanggal; menanti dengan pengharapan.")},
            {"step": 15, "title": q("第 15 步｜審判活人死人", "Step 15 · Judge Living and Dead", "Bước 15 · Phán xét kẻ sống kẻ chết", "Langkah 15 · Menghakimi Orang Hidup dan Mati"),
             "cue": q("點掌上、掌下", "Point above and below the palm", "Chỉ trên và dưới lòng bàn tay", "Tunjuk atas dan bawah telapak"), "verse_ref": "Heb 7:25",
             "desc": q("審判者就是救主。", "The Judge is the Savior.", "Đấng phán xét chính là Đấng Cứu Rỗi.", "Hakim adalah Juruselamat.")},
        ],
        "child": {
            "parent_tip": q("👨‍👩‍👧 焦點「耶穌活了」；不用審判嚇人。", "👨‍👩‍👧 Focus 'Jesus is alive'; never scare with judgment.", "👨‍👩‍👧 Trọng tâm 'Giê-xu sống'; không dùng phán xét dọa.", "👨‍👩‍👧 Fokus 'Yesus hidup'; jangan menakut-nakuti dengan penghakiman."),
            "replay_hint": q("想再玩一次嗎？", "Play again?", "Chơi lại nhé?", "Main lagi?"),
            "goals": {
                "story": q("🎯 聽空墳墓的好消息！", "🎯 Hear the empty-tomb good news!", "🎯 Nghe tin vui ngôi mộ trống!", "🎯 Dengar kabar baik kubur kosong!"),
                "climb": q("🎯 知道耶穌活了，還會再來。", "🎯 Know Jesus is alive and will come again.", "🎯 Biết Giê-xu sống và sẽ trở lại.", "🎯 Tahu Yesus hidup dan akan datang lagi."),
                "match": q("🎯 把第 10–15 步和盼望連起來！", "🎯 Match Steps 10–15 with hope!", "🎯 Ghép Bước 10–15 với hy vọng!", "🎯 Cocokkan Langkah 10–15 dengan pengharapan!"),
            },
            "story_frames": [
                q("1. 耶穌真的死了，被放進墳墓。", "1. Jesus truly died and was placed in a tomb.", "1. Giê-xu thật sự chết và được đặt vào ngôi mộ.", "1. Yesus benar-benar mati dan diletakkan di kubur."),
                q("2. 第三天，墳墓空了——祂復活了！", "2. On the third day the tomb was empty—He is risen!", "2. Ngày thứ ba ngôi mộ trống—Ngài đã sống lại!", "2. Pada hari ketiga kubur kosong—Ia bangkit!"),
                q("3. 祂升到天上，在那邊為我們禱告。", "3. He went up to heaven and prays for us there.", "3. Ngài lên trời và cầu nguyện cho chúng mình.", "3. Ia naik ke surga dan berdoa bagi kita di sana."),
                q("4. 有一天祂還要再來——我們用盼望等候！", "4. One day He will come again—we wait with hope!", "4. Một ngày Ngài sẽ trở lại—chúng mình chờ với hy vọng!", "4. Suatu hari Ia akan datang lagi—kita menanti dengan pengharapan!"),
            ],
            "activities": [
                q("✋ 口訣：蹲下起來升上天，右邊代求再降臨！", "✋ Rhyme: down, up, to the sky; right hand, then He comes!", "✋ Khẩu quyết: cúi dậy lên trời, bên hữu cầu thay rồi trở lại!", "✋ Slogan: jongkok bangkit naik, kanan bersyafaat lalu datang!"),
                q("🌅 早上起床說：耶穌復活了！", "🌅 On waking say: Jesus is risen!", "🌅 Buổi sáng nói: Giê-xu đã sống lại!", "🌅 Saat bangun bilang: Yesus bangkit!"),
                q("🎨 畫一個空墳墓和太陽。", "🎨 Draw an empty tomb and a sunrise.", "🎨 Vẽ ngôi mộ trống và mặt trời.", "🎨 Gambar kubur kosong dan matahari terbit."),
            ],
            "climb_qs": [
                {"q": q("1. 耶穌第三天從死裡復活了嗎？", "1. Did Jesus rise on the third day?", "1. Giê-xu sống lại ngày thứ ba?", "1. Apakah Yesus bangkit pada hari ketiga?"), "ans": True},
                {"q": q("2. 墳墓還關著，耶穌沒有活過來嗎？", "2. Is the tomb still closed and Jesus not alive?", "2. Ngôi mộ vẫn đóng và Giê-xu không sống?", "2. Apakah kubur masih tertutup dan Yesus tidak hidup?"), "ans": False},
                {"q": q("3. 耶穌還會再來嗎？", "3. Will Jesus come again?", "3. Giê-xu sẽ trở lại chứ?", "3. Apakah Yesus akan datang lagi?"), "ans": True},
                {"q": q("4. 我們應該用嚇人和猜日期的方式講再來嗎？", "4. Should we teach His return with scare tactics and date guesses?", "4. Có nên dùng dọa và đoán ngày để nói về tái lâm không?", "4. Haruskah kita mengajar kedatangan-Nya dengan menakut-nakuti dan menebak tanggal?"), "ans": False},
            ],
            "match_pairs": [
                {"id": "c1", "left": q("蹲到最低", "Squat lowest", "Cúi thấp nhất", "Jongkok terendah"), "right": q("埋葬", "Buried", "Chôn", "Dikuburkan")},
                {"id": "c2", "left": q("慢慢站起", "Slowly stand", "Đứng dậy chậm", "Berdiri perlahan"), "right": q("復活", "Risen", "Sống lại", "Bangkit")},
                {"id": "c3", "left": q("手指升天", "Fingers rise", "Ngón lên trời", "Jari naik"), "right": q("升天", "Ascended", "Lên trời", "Naik ke surga")},
                {"id": "c4", "left": q("從頭頂降下", "Descend from above", "Từ trên hạ xuống", "Turun dari atas"), "right": q("再來", "Coming again", "Tái lâm", "Datang lagi")},
            ],
            "action": q("今天起床做第 11 步，說：「主耶穌，你復活了！」", "Do Step 11 today: 'Lord Jesus, You are risen!'", "Hôm nay làm Bước 11: 'Chúa Giê-xu, Ngài đã sống lại!'", "Hari ini Langkah 11: 'Tuhan Yesus, Engkau bangkit!'"),
            "reassurance": q("💛 耶穌活了——這是最好的好消息。", "💛 Jesus is alive—the best good news.", "💛 Giê-xu sống—tin vui tốt nhất.", "💛 Yesus hidup—kabar baik terbaik."),
        },
        "advance": {
            "context": q("sheol/hades 與 gehenna 用字不同；初熟的果子（aparche）與來 7:25 代求祭司職分，把復活盼望與現在的代求連在一起。", "sheol/hades differs from gehenna; firstfruits (aparche) and Heb 7:25 priestly intercession join resurrection hope with present prayer.", "sheol/hades khác gehenna; trái đầu mùa (aparche) và Hê 7:25 chức tế lễ cầu thay nối hy vọng phục sinh với lời cầu thay hôm nay.", "sheol/hades berbeda dari gehenna; buah sulung (aparche) dan Ibr 7:25 syafaat imam menghubungkan pengharapan kebangkitan dengan doa masa kini."),
            "ext_guard": q("再臨次序細節依所屬教會；初信課堂只守「主必再來」。", "Return-sequence details follow your church; new believers keep 'He will come again.'", "Chi tiết thứ tự tái lâm theo Hội Thánh; lớp tân tín hữu chỉ giữ 'Chúa ắt trở lại.'", "Detail urutan kedatangan ikuti gereja; kelas pemula hanya pegang 'Ia pasti datang lagi.'"),
            "word_study": [
                {"term": q("ἀπαρχή｜初熟的果子", "ἀπαρχή · firstfruits", "ἀπαρχή · trái đầu mùa", "ἀπαρχή · buah sulung"),
                 "gloss": q("林前 15:20：後面還有更多", "1 Cor 15:20: more to follow", "1 Cô 15:20: còn nhiều phía sau", "1 Kor 15:20: masih banyak yang menyusul"),
                 "note": q("祂的復活是我們復活的保證。", "His resurrection guarantees ours.", "Sự sống lại của Ngài bảo đảm sự sống lại của chúng ta.", "Kebangkitan-Nya menjamin kebangkitan kita."),
                 "links": [{"href": "https://www.blueletterbible.org/lexicon/g536/kjv/tr/0-1/", "title": q("BLB｜G536", "BLB | G536", "BLB | G536", "BLB | G536")}]},
            ],
            "tensions": [
                {"title": q("① 已經得勝 vs 尚未完全", "1. Already vs Not Yet", "1. Đã thắng vs Chưa trọn", "1. Sudah vs Belum"),
                 "body": q("不要因苦難否認得勝，也不要因得勝否認苦難仍在。", "Do not deny victory because of pain, nor deny pain because of victory.", "Đừng vì khổ phủ nhận chiến thắng, cũng đừng vì chiến thắng phủ nhận khổ còn đó.", "Jangan menyangkal kemenangan karena sakit, atau menyangkal sakit karena kemenangan.")},
                {"title": q("② 審判嚴肅 vs 盼望安慰", "2. Judgment Seriousness vs Hope", "2. Nghiêm trang phán xét vs Hy vọng", "2. Keseriusan Penghakiman vs Pengharapan"),
                 "body": q("審判者就是救主——嚴肅且有安慰。", "The Judge is the Savior—serious and comforting.", "Đấng phán xét chính là Đấng Cứu Rỗi—nghiêm trang mà an ủi.", "Hakim adalah Juruselamat—serius dan menghibur.")},
            ],
            "god_views": [
                {"w": q("誤解：再來＝猜日期、製造恐慌。", "Misconception: His return = date guessing and panic.", "Hiểu lầm: tái lâm = đoán ngày và hoảng loạn.", "Salah paham: kedatangan-Nya = menebak tanggal dan panik."),
                 "t": q("醫治：沒有人知道那日子；我們用盼望等候。", "Healing: no one knows the day; we wait with hope.", "Chữa lành: không ai biết ngày ấy; chúng ta chờ với hy vọng.", "Pemulihan: tidak seorang pun tahu harinya; kita menanti dengan pengharapan.")},
            ],
            "reflection_qs": [
                q("「已經得勝、尚未完全」怎樣幫助你面對眼前的苦難？", "How does already/not yet help you face present suffering?", "'Đã thắng / chưa trọn' giúp bạn đối diện hoạn nạn thế nào?", "Bagaimana sudah/belum membantumu menghadapi penderitaan hari ini?"),
                q("想到審判者就是救主，你的心情有什麼不同？", "How does knowing the Judge is the Savior change your heart?", "Biết Đấng phán xét chính là Đấng Cứu Rỗi, lòng bạn khác gì?", "Bagaimana mengetahui Hakim adalah Juruselamat mengubah hatimu?"),
            ],
            "c_radiant_links": [
                {"href": "https://www.crcna.org/welcome/beliefs/confessions/heidelberg-catechism", "title": q("海德堡要理｜復活與再來", "Heidelberg · Resurrection & Return", "Heidelberg · Phục sinh & Tái lâm", "Heidelberg · Kebangkitan & Kedatangan")},
            ],
        },
        "appendix": {
            "child_facilitation": q("兒童焦點「耶穌活了」；不用審判嚇人；膝蓋不便者可坐著做第 10–11 步。", "Kids focus 'Jesus is alive'; no judgment scare; those with knee limits may sit for Steps 10–11.", "Thiếu nhi: 'Giê-xu sống'; không dọa phán xét; người khó quỳ có thể ngồi làm Bước 10–11.", "Anak: fokus 'Yesus hidup'; tanpa ancaman penghakiman; yang lutut terbatas boleh duduk untuk Langkah 10–11."),
            "schedule": [
                q("① 位置 2＋第 10–15 步曲線（10 分）", "1) Position 2 + Steps 10–15 curve (10 min)", "1) Vị trí 2 + đường cong Bước 10–15 (10 phút)", "1) Posisi 2 + kurva Langkah 10–15 (10 mnt)"),
                q("② 四站台＋盼望翻卡（10 分）", "2) Four stations + hope flip cards (10 min)", "2) Bốn trạm + thẻ hy vọng (10 phút)", "2) Empat stasiun + kartu pengharapan (10 mnt)"),
                q("③ 共讀＋主日復活對照（8 分）", "3) Reading + Sunday resurrection link (8 min)", "3) Đọc + đối chiếu Chúa Nhật phục sinh (8 phút)", "3) Baca + tautan kebangkitan Minggu (8 mnt)"),
                q("④ 分享＋第 11 步行動（7 分）", "4) Share + Step 11 action (7 min)", "4) Chia sẻ + hành động Bước 11 (7 phút)", "4) Berbagi + aksi Langkah 11 (7 mnt)"),
            ],
            "worship_guide": q("主日對應：復活日聚集＋聖餐「直等到他來」。依所屬教會程序。", "Sunday: Resurrection-day gathering + Communion 'until He comes'. Follow your church.", "Chúa Nhật: nhóm ngày phục sinh + Tiệc Thánh 'cho đến khi Ngài đến'. Theo Hội Thánh.", "Minggu: persekutuan hari kebangkitan + Perjamuan 'sampai Ia datang'. Ikuti tata gereja."),
            "props": [q("位置 2 標記＋第 10–15 步曲線圖", "Position 2 marker + Steps 10–15 curve chart", "Biển Vị trí 2 + đường cong Bước 10–15", "Penanda Posisi 2 + bagan kurva Langkah 10–15")],
            "sticking_points": [
                {"q": q("卡點：有人預測某年主再來。", "Point: Someone predicts the year of His return.", "Điểm: Có người đoán năm Ngài trở lại.", "Kendala: Ada yang memprediksi tahun kedatangan-Nya."),
                 "a": q("溫柔提醒：聖經說沒有人知道那日子（太 24:36）。", "Gently remind: Scripture says no one knows that day (Matt 24:36).", "Nhắc dịu dàng: Kinh Thánh nói không ai biết ngày ấy (Mat 24:36).", "Ingatkan lembut: Alkitab berkata tidak seorang pun tahu hari itu (Mat 24:36).")},
            ],
            "excuses": [
                {"q": q("「講審判好可怕，我不想聽。」", "'Judgment sounds scary; I do not want to hear it.'", "'Phán xét đáng sợ, tôi không muốn nghe.'", "'Penghakiman terdengar menakutkan; aku tidak mau mendengar.'"),
                 "a": q("我們可以先談：審判者就是為你死而復活的救主。", "We can begin here: the Judge is the Savior who died and rose for you.", "Chúng ta có thể bắt đầu: Đấng phán xét chính là Đấng Cứu Rỗi đã chết và sống lại vì bạn.", "Kita bisa mulai di sini: Hakim adalah Juruselamat yang mati dan bangkit bagimu.")},
            ],
            "do_not_use_redbox": q(
                "🛡️ 不預測日期；不製造末日恐慌；不用審判／地獄細節嚇人；不把陰間細節當成唯一正確答案逼人接受。",
                "🛡️ No date predictions; no end-time panic; no judgment/hell scare tactics; do not force one Hades theory as the only answer.",
                "🛡️ Không đoán ngày; không hoảng loạn tận thế; không dùng phán xét/địa ngục dọa; không ép một lý thuyết âm phủ làm đáp án duy nhất.",
                "🛡️ Tanpa prediksi tanggal; tanpa panik akhir zaman; tanpa taktik ancaman penghakiman/neraka; jangan memaksa satu teori Hades sebagai satu-satunya jawaban.",
            ),
            **safety_appendix_common(),
        },
    }

    write_pack(UNIT_ID, pack)
    write_reading_i18n(UNIT_ID, _reading(verses), expected_sections=6)

    builder = SCRIPTS / "build_t3_l4_study_pack.py"
    text = builder.read_text(encoding="utf-8")
    if "from _fill_t3_l4_runtime import main as _runtime_main" not in text:
        text = re.sub(
            r"\nif __name__ == \"__main__\":\n    main\(\)\n?\Z",
            "\n\ndef _delegated_main() -> None:\n"
            "    from _fill_t3_l4_runtime import main as _runtime_main\n"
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
