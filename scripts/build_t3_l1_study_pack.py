# -*- coding: utf-8 -*-
"""Build T4-T3-L1 study pack + 4-lang full reading i18n.

Run:
  python scripts/build_t3_l1_study_pack.py
"""
from __future__ import annotations

import html as _html

from _t3_creed_common import (
    base_pack_shell,
    load_canon_verses,
    q,
    safety_appendix_common,
    scripture_from_key,
    write_pack,
    write_reading_i18n,
)

UNIT_ID = "T4-T3-L1"
HERO = "assets/t3/T4-T3-L1_hero_notext.webp"
CHILD = "assets/t3/kids/T4-T3-L1_child_story.webp"
KEYS = ("45:10:10", "55:1:13", "43:20:31")


def _build_reading_i18n(verses: dict) -> dict[str, dict[str, str]]:
    def v_txt(key: str, field: str) -> str:
        return _html.escape(verses[key][field], quote=False)

    def v_ref(key: str, lg: str) -> str:
        return _html.escape(verses[key]["ref"][lg], quote=False)

    en_html = f"""<h2>Overview of the Apostles&rsquo; Creed &amp; the Action Version / L1 I Believe &middot; Lesson 1 of 10</h2>
<section class="b100r-sec tone-plain"><h3>1. Opening: From the Prayer House to the Road of Confession</h3>
<p>In T1 we crossed the Gospel Bridge; in T2 we learned inside the Prayer House to call upon our Father in heaven. Yet one day a coworker, family member, or friend will ask: &ldquo;What do Christians actually believe?&rdquo; Many believers pause and can only say, &ldquo;We believe in Jesus.&rdquo;</p>
<p><strong>The Apostles&rsquo; Creed</strong> is the historic answer spoken together by churches around the world. It is short &mdash; reading it aloud takes less than a minute:</p>
<blockquote class="b100r-verse">I believe in God the Father Almighty, Maker of heaven and earth.</blockquote>
<blockquote class="b100r-verse">And in Jesus Christ his only Son our Lord; who was conceived by the Holy Ghost, born of the Virgin Mary, suffered under Pontius Pilate, was crucified, dead, and buried; he descended into hell; the third day he rose again from the dead; he ascended into heaven, and sitteth on the right hand of God the Father Almighty; from thence he shall come to judge the quick and the dead.</blockquote>
<blockquote class="b100r-verse">I believe in the Holy Ghost; the holy catholic Church; the communion of saints; the forgiveness of sins; the resurrection of the body; and the life everlasting. Amen.</blockquote>
<p>Count carefully: across the full text stand <strong>eight &ldquo;I believe&rdquo;</strong> confessions in the Chinese teaching edition &mdash; believing in the Father, in Jesus Christ the Son, in the Holy Spirit, in the holy universal Church, in the communion of saints, in the forgiveness of sins, in the resurrection of the body, and in life everlasting. We walk this confession as a <strong>Road of Confession</strong>, using <strong>22 gestures</strong> across five floor positions. The source curriculum motto is <strong>&ldquo;small gestures, great truths&rdquo;</strong>: today our only goal is to see the whole landscape and walk through it once together &mdash; there is no pressure to memorize it all in one sitting.</p>
<p>(Wording varies slightly across denominations and liturgical translations; always recite according to the version used by your own congregation.)</p>
<figure class="b100r-fig"><img src="../../images/t4/t3/v3/v3_s005_position_map.jpg" alt="Source curriculum: Apostles&rsquo; Creed Action Version position map &mdash; triangle positions 1 to 3, center position 4, outer position 5 (v3 slide 5)" loading="lazy"><figcaption>Source curriculum: Apostles&rsquo; Creed Action Version position map &mdash; triangle 1&ndash;3, center 4, outside 5 (v3 main slide 5)</figcaption></figure>
</section>
<section class="b100r-sec tone-worship"><h3>2. To Confess Is to Worship: Saying &ldquo;I Believe&rdquo; Together on Sunday</h3>
<p>Throughout T3, hold on to one core sentence: <strong>to confess is to worship</strong>. The source curriculum names the first function of the Creed as united confession in public worship: when believers speak the Apostles&rsquo; Creed aloud with one voice, it bears witness that the whole congregation shares one faith and gathers in unity to worship the living God.</p>
<p>Thus the <strong>Affirmation of Faith</strong> in Sunday worship is never mere repetition of an old formula; it is the whole church saying to God together, &ldquo;This is whom we trust.&rdquo; Place the five positions of the Creed beside the Sunday worship order and each movement becomes clear:</p>
<ul>
<li><strong>Position 1 &middot; I believe in God the Father</strong> &harr; <strong>Call to Worship &amp; Praise</strong>: coming before the Creator who made heaven and earth.
<ul><li>I can: notice while singing whom the lyrics praise and adore.</li></ul></li>
<li><strong>Position 2 &middot; I believe in Jesus Christ</strong> &harr; <strong>Scripture Reading, Sermon &amp; Lord&rsquo;s Supper</strong>: hearing and remembering all that Jesus accomplished to save us.
<ul><li>I can: write down one sentence about Jesus during the sermon.</li></ul></li>
<li><strong>Position 3 &middot; I believe in the Holy Spirit</strong> &harr; <strong>Prayer for Illumination before the Sermon</strong>: asking the Holy Spirit to open our hearts to God&rsquo;s Word.
<ul><li>I can: pray silently, &ldquo;Holy Spirit, help me understand and obey.&rdquo;</li></ul></li>
<li><strong>Position 4 &middot; Church, Communion of Saints &amp; Forgiveness of Sins</strong> &harr; <strong>Prayer of Confession, Passing the Peace, Baptism &amp; Intercession</strong>: living as one forgiven, interconnected household of God.
<ul><li>I can: warmly greet a brother or sister sitting nearby.</li></ul></li>
<li><strong>Position 5 &middot; Resurrection of the Body, Life Everlasting &amp; Amen</strong> &harr; <strong>Benediction &amp; Sending</strong>: stepping back into daily life with resurrection hope.
<ul><li>I can: carry one sentence of hope from worship into the week ahead.</li></ul></li>
</ul>
<div class="b100r-asset b100r-illus" role="note"><p class="b100r-asset-k">Illustration placeholder &middot; Textbook diagram</p><p><strong>Suggested diagram:</strong> Eight &ldquo;I Believe&rdquo; confessions &times; Sunday Worship Participation Map &mdash; left column shows the five floor positions, right column shows matching service elements and one practical way to participate.</p><p><strong>Placement:</strong> right below the comparison list above.</p></div>
<p>Not every congregation recites the Creed every Sunday: some speak it at baptisms, the Lord&rsquo;s Supper, or feast days; some sing it in hymns; others do not recite creeds aloud in liturgy. <strong>Follow your own church&rsquo;s order of service.</strong> Even where the Creed is not read aloud, every clause of it lives inside Sunday hymns, preaching, prayers, and sacraments.</p>
</section>
<section class="b100r-sec tone-word"><h3>3. Scripture &amp; Faith Context: Where Did the Creed Come From?</h3>
<p>The English word <strong>creed</strong> comes from the Latin <em>Credo</em>, meaning <strong>&ldquo;I believe&rdquo;</strong> &mdash; which is why its sections open with &ldquo;I believe.&rdquo; Calling it the <em>Apostles&rsquo;</em> Creed means it hands on the authentic faith taught by the apostles. As the source material emphasizes, <strong>the Creed stands beneath Scripture and never replaces Scripture</strong>. Early baptismal confessions grew over several centuries and reached the familiar form used by many churches today around the eighth century.</p>
<p>The roots of the Creed lie directly in the New Testament, where the earliest church already confessed concise summaries of the gospel:</p>
<ul>
<li>Paul wrote in {v_ref("45:10:9", "en")}: &ldquo;{v_txt("45:10:9", "kjv")}&rdquo; Believing in the heart and confessing with the mouth are the two sides of saying &ldquo;I believe.&rdquo;</li>
<li>He handed on the gospel of first importance in {v_ref("46:15:3-4", "en")}: &ldquo;{v_txt("46:15:3-4", "kjv")}&rdquo; The second article of the Creed unfolds this exact apostolic core.</li>
<li>He also urged Timothy in {v_ref("55:1:13", "en")}: &ldquo;{v_txt("55:1:13", "kjv")}&rdquo; The Creed serves as a clear pattern &mdash; a framework that helps us hold fast the backbone of biblical truth.</li>
</ul>
<p>The source curriculum highlights three practical functions of the Creed:</p>
<ul>
<li><strong>United confession in worship</strong>: gathering the whole congregation in one heart and voice before God.</li>
<li><strong>A clear outline for teaching</strong>: sketching the core of Christian faith in concise, accessible words so every believer can grasp whom we trust.</li>
<li><strong>A touchstone for discerning error</strong>: guarding core gospel truth against counterfeits (explored more fully in Lesson 10).</li>
</ul>
<p>In this lesson we hold two vital theological balances together:</p>
<ol>
<li><strong>Creed &amp; Scripture</strong>: the Creed is precious because it summarizes Scripture faithfully, not because it adds new revelation outside the Bible. Every phrase can and should be tested and studied in Scripture.</li>
<li><strong>Knowing &amp; Trusting</strong>: James 2:19 reminds us that even demons know there is one God and shudder. Memorizing a creed is not the same as living faith. True faith responds to God&rsquo;s outward revelation in Scripture and Christ&rsquo;s redemption, and grows from the inward work of the Holy Spirit &mdash; entrusting our whole life to this God.</li>
</ol>
<div class="b100r-asset" role="note"><p class="b100r-asset-k">Visual card placeholder</p><p><strong>Suggested visual:</strong> Three-part Creed study cards &mdash; Father (Creation), Son (Redemption), Holy Spirit (Renewal &amp; Church Life), each paired with one Scripture verse and one gesture cue.</p></div>
</section>
<section class="b100r-sec tone-walk"><h3>4. First Steps for New Believers: One Picture &amp; One Action</h3>
<ul>
<li><strong>One picture</strong>: Jesus asked his disciples in Matthew 16:15&ndash;16, &ldquo;Whom say ye that I am?&rdquo; Peter answered that he is the Christ, the Son of the living God. That was a living confession. Today, when someone asks what you believe, you too can begin gently with the first line of the Creed: &ldquo;I believe in God the Father Almighty, Maker of heaven and earth.&rdquo;</li>
<li><strong>One daily action</strong>: Each day this week, read the Apostles&rsquo; Creed aloud once (reading from the page is wonderful). Pause briefly at each &ldquo;I believe&rdquo; and ask yourself: &ldquo;Have I truly entrusted this area to God?&rdquo; Write down the one phrase that touches you most &mdash; or the one question you most want to explore.</li>
<li><strong>One Sunday action</strong>: This coming Sunday, if your church recites the Creed, speak it unhurriedly and thoughtfully; if your church does not recite it aloud, read it quietly before worship begins and notice which hymn or sermon point echoes a line of the Creed.</li>
</ul>
</section>
<section class="b100r-sec tone-plain"><h3>5. Source Highlights: Eight &ldquo;I Believe&rdquo; &amp; the 22-Step Action Version</h3>
<p>(Source: <em>Apostles&rsquo; Creed Action Version v3</em> main slides 3&ndash;5, 9&ndash;22; reference notes on purpose, meaning, and functions of the Creed &mdash; covering all 22 steps.)</p>
<ul>
<li><strong>&ldquo;Small gestures, great truths&rdquo;</strong> (slides 3&ndash;4): the Four Treasures action method combines concise cues, body movements, and floor positions so the faith is easy to learn, understand, remember, and pass on.</li>
<li><strong>Purpose of the action version</strong>: helping new believers follow along with confidence in worship, hymns, sermons, and Bible reading, while equipping seasoned believers to review and gently teach others.</li>
<li><strong>Triangle floor layout</strong>: place three markers at three corners of a triangle representing the three Persons of the Trinity; step inside the triangle to picture living in God&rsquo;s presence as the Church; step outside the triangle to picture being sent out in hope and mission.</li>
<li><strong>Basic &ldquo;I believe&rdquo; gesture</strong>: tap one hand firmly over your heart to express heartfelt trust; when confessing God, raise the index finger of the other hand skyward to confess the one true God.</li>
<li><strong>What biblical faith is</strong> (slides 14&ndash;21): faith is neither trusting only what our eyes can measure nor relying on self-powered enlightenment. Faith is the open hand receiving grace ({v_ref("49:2:8-9", "en")}: &ldquo;{v_txt("49:2:8-9", "kjv")}&rdquo;).</li>
</ul>
<figure class="b100r-fig"><img src="../../images/t4/t3/v3/v3_s004_action_method.jpg" alt="Source curriculum: Four Treasures Action Method components &mdash; cues, gestures, and floor positions (v3 slide 4)" loading="lazy"><figcaption>Source curriculum: Action Method components &mdash; cues, gestures, positions: easy to learn, grasp, remember, and share (v3 main slide 4)</figcaption></figure>
<h4>The 22-Step Action Drama Across Five Positions</h4>
<ul>
<li><strong>Position 1 &middot; God the Father (Steps 1&ndash;3)</strong>: Step 1 &ldquo;I believe in God&rdquo; (hand on heart + index finger pointing up) &rarr; Step 2 &ldquo;the Father Almighty&rdquo; (both fists poised strong at the waist, also like a caring father cradling a child) &rarr; Step 3 &ldquo;Maker of heaven and earth&rdquo; (palms together horizontally, then parting upward and downward like separating light and darkness).</li>
<li><strong>Position 2 &middot; Jesus Christ the Son (Steps 4&ndash;15)</strong>: Step 4 &ldquo;I believe in Jesus Christ our Lord&rdquo; (hand on heart + index finger up) &rarr; Step 5 &ldquo;his only Son&rdquo; (bring index finger before your eyes) &rarr; Step 6 &ldquo;conceived by the Holy Spirit&rdquo; (thumbs linked, palms open descending like a dove) &rarr; Step 7 &ldquo;born of the Virgin Mary&rdquo; (cupped palms cradling and gently rocking an infant) &rarr; Step 8 &ldquo;suffered under Pontius Pilate&rdquo; (wrists held together in front as if bound) &rarr; Step 9 &ldquo;crucified, dead&rdquo; (arms stretched wide horizontally) &rarr; Step 10 &ldquo;buried, descended&rdquo; (arms lowered, bending gently downward) &rarr; Step 11 &ldquo;the third day rose again&rdquo; (three fingers raised while rising upright, arms opening at chest) &rarr; Step 12 &ldquo;ascended into heaven&rdquo; (two index fingers rising side by side from waist to eye level) &rarr; Step 13 &ldquo;seated at the right hand of the Father&rdquo; (palms together leaning slightly to the right) &rarr; Step 14 &ldquo;from thence he shall come&rdquo; (two index fingers descending from above head to chest) &rarr; Step 15 &ldquo;to judge the living and the dead&rdquo; (left palm flat facing up; right index finger touches above the palm, then below).</li>
<li><strong>Position 3 &middot; The Holy Spirit (Step 16)</strong>: Step 16 &ldquo;I believe in the Holy Spirit&rdquo; (hand on heart, then thumbs linked in the descending dove gesture).</li>
<li><strong>Position 4 &middot; Inside the Triangle (Steps 17&ndash;19)</strong>: Step 17 &ldquo;the holy universal Church&rdquo; (both hands raised with middle fingertips meeting like a home&rsquo;s roof) &rarr; Step 18 &ldquo;the communion of saints&rdquo; (gently linking or supporting elbows side to side) &rarr; Step 19 &ldquo;the forgiveness of sins&rdquo; (fingers hooked as if bound, then flung open free).</li>
<li><strong>Position 5 &middot; Stepping Outside the Triangle (Steps 20&ndash;22)</strong>: Step 20 &ldquo;the resurrection of the body&rdquo; (bowing forward with relaxed arms, then rising upright with open hands) &rarr; Step 21 &ldquo;and the life everlasting&rdquo; (standing tall, arms raised wide overhead, looking upward in hope) &rarr; Step 22 &ldquo;Amen&rdquo; (palms folded together in prayer, continuing the T2 Amen gesture).</li>
</ul>
<figure class="b100r-fig"><img src="../../images/t4/t3/v3/v3_s009_gestures_1.jpg" alt="Source curriculum: Apostles&rsquo; Creed Action Version gesture chart for clauses 1 to 7 (v3 slide 9)" loading="lazy"><figcaption>Source curriculum: Apostles&rsquo; Creed gesture chart for clauses 1&ndash;7 (v3 main slide 9)</figcaption></figure>
<p>Today we simply walk through the whole drama once to see the big picture; Lessons 2 through 9 will practice a few steps at a time in depth.</p>
<h4>Memory Verses (KJV &middot; Locked Canon)</h4>
<blockquote class="b100r-verse">&ldquo;{v_txt("45:10:10", "kjv")}&rdquo; ({v_ref("45:10:10", "en")})</blockquote>
<blockquote class="b100r-verse">&ldquo;{v_txt("55:1:13", "kjv")}&rdquo; ({v_ref("55:1:13", "en")})</blockquote>
<blockquote class="b100r-verse">&ldquo;{v_txt("43:20:31", "kjv")}&rdquo; ({v_ref("43:20:31", "en")})</blockquote>
</section>
<section class="b100r-sec tone-care"><h3>6. Faith Tensions &amp; Pastoral Care: Confession Is Trust, Not an Exam</h3>
<ul>
<li><strong>Not having it memorized yet is completely fine</strong>: reading from the text and following along on day one is already genuine participation. Never equate memory speed with spiritual maturity.</li>
<li><strong>Honest questions are welcome</strong>: wondering about phrases such as &ldquo;born of the Virgin Mary,&rdquo; &ldquo;descended,&rdquo; or &ldquo;resurrection of the body&rdquo; is natural. Write your questions down today &mdash; upcoming lessons will examine each article with Scripture.</li>
<li><strong>Never compare congregations</strong>: whether a church recites the Creed weekly or teaches its truths through hymns and preaching, participate according to your own church&rsquo;s practice.</li>
<li><strong>Adapt gestures to every body</strong>: for bending, crouching, or reaching overhead, older adults and anyone with mobility limits may remain seated and use comfortable hand movements.</li>
<li><strong>Caring for heavy personal disclosures</strong>: if someone shares trauma, abuse, or addiction, receive gently without probing for details and refer afterward through pastoral care; if danger to a minor or self-harm risk appears, act immediately rather than waiting until after class.</li>
</ul>
</section>
<section class="b100r-sec tone-plain"><h3>7. Apostles&rsquo; Creed Practice Handbook Overview (Theological Rows R1&ndash;R19 &amp; Seven Tables)</h3>
<p>Across the T3 pillar, the 19 clauses of the Creed (R1&ndash;R19) are organized into five theological bands that mirror our five floor positions and seven practical tables (doctrine, prayer response, daily ethics, Sunday worship, pastoral boundaries, small-group prompts, and study links):</p>
<ul>
<li><strong>Father &middot; R1&ndash;R3 (Lesson 2)</strong>: Almighty Father and Creator &mdash; moving from anxiety and orphan fear into reverent adoration and trust in God&rsquo;s providence.</li>
<li><strong>Son &middot; R4&ndash;R12 (Lessons 3&ndash;4)</strong>: Jesus Christ&rsquo;s incarnation, cross, burial, resurrection, ascension, and return &mdash; grounding our salvation in historic gospel events.</li>
<li><strong>Holy Spirit &middot; R13 (Lessons 5&ndash;6)</strong>: The indwelling Spirit and the triune communion of the one true God.</li>
<li><strong>Church &amp; Forgiveness &middot; R14&ndash;R16 (Lessons 7&ndash;8)</strong>: The holy universal Church, communion of saints, and forgiveness of sins lived out in mutual care.</li>
<li><strong>Hope &amp; Amen &middot; R17&ndash;R19 (Lessons 9&ndash;10)</strong>: Bodily resurrection, life everlasting, and a wholehearted Amen that guards core truth in love.</li>
</ul>
<p class="b100r-handbook-note">Bilingual facilitators who wish to consult the complete 16-table Chinese handbook matrix may expand the Chinese source reading reference drawer right below.</p>
</section>"""

    vi_html = f"""<h2>Tổng quan Bài Tín Điều Các Sứ Đồ &amp; Phiên bản Động tác / L1 Tôi Tin &middot; Bài 1 / 10</h2>
<section class="b100r-sec tone-plain"><h3>1. Mở đầu: Từ &ldquo;Nhà Cầu Nguyện&rdquo; bước lên &ldquo;Lộ Trình Xưng Tín&rdquo;</h3>
<p>Ở T1 chúng ta đã bước qua Cầu Phúc Âm; ở T2 chúng ta học trong Nhà Cầu Nguyện để thưa cùng Cha ở trên trời. Nhưng sẽ có ngày đồng nghiệp, người thân hoặc bạn bè hỏi: &ldquo;Người Cơ Đốc các bạn thật sự tin điều gì?&rdquo; Nhiều người lúng túng chỉ đáp ngắn gọn: &ldquo;Tin Chúa Giê-xu.&rdquo;</p>
<p><strong>Bài tín điều các sứ đồ</strong> chính là câu trả lời chung của Hội Thánh khắp thế giới. Bài tuyên xưng ấy rất gọn, đọc chậm chưa đầy một phút:</p>
<blockquote class="b100r-verse">Tôi tin Đức Chúa Trời Toàn Năng là Cha, Đấng dựng nên trời đất.</blockquote>
<blockquote class="b100r-verse">Tôi tin Giê-xu Christ, Con Độc Sanh của Đức Chúa Trời và Chúa chúng ta; Ngài được thai dựng bởi Đức Thánh Linh, sanh bởi nữ đồng trinh Ma-ri, chịu thương khó dưới tay Bôn-xơ Phi-lát, bị đóng đinh trên thập tự giá, chịu chết và chôn; Ngài xuống nơi âm phủ; đến ngày thứ ba Ngài từ kẻ chết sống lại; Ngài thăng thiên, ngồi bên hữu Đức Chúa Trời Toàn Năng là Cha; từ đó Ngài sẽ trở lại để phán xét kẻ sống và kẻ chết.</blockquote>
<blockquote class="b100r-verse">Tôi tin Đức Thánh Linh; tôi tin Hội Thánh phổ thông thánh khiết; tôi tin sự thông công của các thánh đồ; tôi tin sự tha tội; tôi tin sự sống lại của thân thể; tôi tin sự sống đời đời. A-men.</blockquote>
<p>Đếm kỹ theo bản học tập, toàn bài có <strong>tám cụm &ldquo;Tôi tin&rdquo;</strong>: tin Đức Chúa Cha, tin Chúa Con Giê-xu Christ, tin Đức Thánh Linh, tin Hội Thánh, tin sự thông công của các thánh đồ, tin sự tha tội, tin sự sống lại của thân thể, và tin sự sống đời đời. Chúng ta đi trọn lộ trình này bằng <strong>22 động tác</strong> qua năm vị trí. Khẩu hiệu của giáo trình gốc là <strong>&ldquo;làm động tác nhỏ, nhớ lẽ thật lớn&rdquo;</strong>: hôm nay chỉ cần nhìn toàn cảnh và cùng làm thử một lượt, chưa cần thuộc lòng ngay.</p>
<p>(Câu chữ bản dịch tại mỗi Hội Thánh có thể khác đôi chút; xin đọc theo bản Hội Thánh mình đang dùng.)</p>
<figure class="b100r-fig"><img src="../../images/t4/t3/v3/v3_s005_position_map.jpg" alt="Giáo trình gốc: Sơ đồ 5 vị trí Bài Tín Điều Các Sứ Đồ phiên bản động tác &mdash; tam giác 1 đến 3, ở giữa 4, bước ra ngoài 5 (slide chính v3 số 5)" loading="lazy"><figcaption>Giáo trình gốc: Sơ đồ định vị phiên bản động tác &mdash; tam giác 1&ndash;3, giữa 4, ngoài 5 (slide chính v3 số 5)</figcaption></figure>
</section>
<section class="b100r-sec tone-worship"><h3>2. Xưng tín chính là thờ phượng: Chúa Nhật cùng nhau nói &ldquo;Tôi tin&rdquo;</h3>
<p>Trong suốt trụ T3, hãy nhớ một câu cốt lõi: <strong>xưng tín chính là thờ phượng</strong>. Giáo trình gốc nêu công dụng đầu tiên của bài tín điều là lời tuyên xưng hiệp một trong giờ thờ phượng: khi cả Hội chúng đồng thanh đọc Bài tín điều các sứ đồ, đó là chứng cớ đẹp đẽ rằng cộng đồng cùng chung một đức tin, hiệp lòng thờ phượng Đức Chúa Trời chân thật.</p>
<p>Vì thế phần <strong>Tuyên xưng đức tin</strong> trong buổi nhóm Chúa Nhật không phải là đọc lại một văn bản cổ, mà là cả Hội Thánh cùng thưa với Đức Chúa Trời: &ldquo;Đây là Đấng chúng con tin cậy.&rdquo; Đặt năm vị trí của bài tín điều cạnh chương trình thờ phượng Chúa Nhật, bạn sẽ thấy rõ ý nghĩa từng phần:</p>
<ul>
<li><strong>Vị trí 1 &middot; Tôi tin Đức Chúa Trời là Cha</strong> &harr; <strong>Lời kêu gọi thờ phượng &amp; Ca ngợi</strong>: đến trước Đấng Tạo Hóa dựng nên muôn vật.
<ul><li>Tôi có thể: khi hát thánh ca, để ý lời hát đang ngợi khen Đấng nào.</li></ul></li>
<li><strong>Vị trí 2 &middot; Tôi tin Chúa Giê-xu Christ</strong> &harr; <strong>Đọc Kinh Thánh, Giảng luận &amp; Tiệc Thánh</strong>: lắng nghe và ghi nhớ công giá Chúa Giê-xu đã làm vì chúng ta.
<ul><li>Tôi có thể: khi nghe giảng, ghi lại một câu nói về Chúa Giê-xu.</li></ul></li>
<li><strong>Vị trí 3 &middot; Tôi tin Đức Thánh Linh</strong> &harr; <strong>Cầu nguyện trước giờ giảng luận</strong>: xin Đức Thánh Linh soi sáng để hiểu Lời Chúa.
<ul><li>Tôi có thể: thầm nguyện trong lòng, &ldquo;Xin Đức Thánh Linh giúp con hiểu và vâng giữ.&rdquo;</li></ul></li>
<li><strong>Vị trí 4 &middot; Hội Thánh, Thánh đồ thông công &amp; Sự tha tội</strong> &harr; <strong>Cầu nguyện xưng tội, Chào thăm nhau, Báp-têm &amp; Cầu thay</strong>: chúng ta là một gia đình được tha thứ và gắn kết với nhau.
<ul><li>Tôi có thể: chủ động chào hỏi ấm áp một anh chị em ngồi cạnh.</li></ul></li>
<li><strong>Vị trí 5 &middot; Thân thể sống lại, Sự sống đời đời &amp; A-men</strong> &harr; <strong>Lời chúc phước &amp; Sai phái</strong>: mang niềm hy vọng phục sinh trở về đời sống hằng ngày.
<ul><li>Tôi có thể: khi tan nhóm, giữ một câu đem theo vào tuần mới.</li></ul></li>
</ul>
<div class="b100r-asset b100r-illus" role="note"><p class="b100r-asset-k">Khung dự trữ minh họa &middot; Sơ đồ bài học</p><p><strong>Gợi ý sơ đồ:</strong> Tám lời &ldquo;Tôi tin&rdquo; &times; Bản đồ tham dự thờ phượng Chúa Nhật &mdash; cột trái nêu 5 vị trí, cột phải nêu tiết mục tương ứng và một cách tham dự cụ thể.</p><p><strong>Vị trí đặt:</strong> ngay dưới danh sách đối chiếu trên.</p></div>
<p>Không phải Hội Thánh nào cũng đọc bài tín điều mỗi tuần: có nơi đọc trong lễ Báp-têm, Tiệc Thánh hay dịp lễ lớn; có nơi hát qua thánh ca; có nơi không đọc thành tiếng trong giờ nhóm. <strong>Hãy đối chiếu theo chương trình của Hội Thánh bạn.</strong> Dù không đọc thành lời, từng lẽ thật của bài tín điều vẫn hiện diện trong thánh ca, bài giảng và thánh lễ mỗi Chúa Nhật.</p>
</section>
<section class="b100r-sec tone-word"><h3>3. Kinh Thánh &amp; Bối cảnh đức tin: Bài tín điều từ đâu mà có?</h3>
<p>Từ &ldquo;Tín điều&rdquo; bắt nguồn từ chữ La-tinh <em>Credo</em>, nghĩa là <strong>&ldquo;Tôi tin&rdquo;</strong>, nên các đoạn đều mở đầu bằng &ldquo;Tôi tin.&rdquo; Gọi là &ldquo;Các Sứ Đồ&rdquo; vì bài tín điều trung thành truyền lại đạo chánh thống các sứ đồ đã rao giảng. Giáo trình gốc nhấn mạnh: <strong>vị trí của tín điều đứng dưới Kinh Thánh và không bao giờ thay thế Kinh Thánh</strong>. Qua nhiều thế kỷ sử dụng trong lễ Báp-têm, văn bản dần định hình như ngày nay vào khoảng thế kỷ thứ tám.</p>
<p>Gốc rễ của bài tín điều nằm ngay trong Kinh Thánh Tân Ước, nơi Hội Thánh đầu tiên đã có những lời tuyên xưng ngắn gọn:</p>
<ul>
<li>Sứ đồ Phao-lô viết trong {v_ref("45:10:9", "vi")}: &ldquo;{v_txt("45:10:9", "vi1934")}&rdquo; Lòng tin cậy và miệng xưng nhận chính là hai mặt của tiếng &ldquo;Tôi tin.&rdquo;</li>
<li>Ông trao lại Tin Lành trọng yếu trong {v_ref("46:15:3-4", "vi")}: &ldquo;{v_txt("46:15:3-4", "vi1934")}&rdquo; Đoạn thứ hai của bài tín điều triển khai đúng khung cốt lõi này.</li>
<li>Ông cũng dặn Ti-mô-thê trong {v_ref("55:1:13", "vi")}: &ldquo;{v_txt("55:1:13", "vi1934")}&rdquo; Bài tín điều giống như một mẫu mực giúp chúng ta nắm vững bộ khung lẽ thật.</li>
</ul>
<p>Giáo trình gốc nêu rõ ba công dụng của bài tín điều:</p>
<ul>
<li><strong>Tuyên xưng hiệp một trong thờ phượng</strong>: cả Hội Thánh đồng tâm kính thờ Đức Chúa Trời.</li>
<li><strong>Đại cương đức tin trong dạy dỗ</strong>: dùng lời giản dị, cô đọng mà đầy đủ để phác họa niềm tin cốt lõi cho mọi tín hữu.</li>
<li><strong>Đá thử vàng phân biệt tà giáo</strong>: giữ vững lẽ thật cốt lõi trước các sai lệch (sẽ học kỹ ở Bài 10).</li>
</ul>
<p>Bài học này giữ vững hai thế quân bình quan trọng:</p>
<ol>
<li><strong>Tín điều &amp; Kinh Thánh</strong>: bài tín điều quý báu vì tóm lược trung thực Kinh Thánh, chứ không thêm giáo lý mới ngoài Kinh Thánh. Mỗi câu đều có thể và cần được tra xem lại trong Kinh Thánh.</li>
<li><strong>&ldquo;Biết&rdquo; &amp; &ldquo;Tin cậy&rdquo;</strong>: Gia-cơ 2:19 nhắc rằng ma quỷ cũng biết chỉ có một Đức Chúa Trời mà run sợ. Thuộc lòng bài tín điều chưa hẳn là có đức tin sống. Đức tin chân thật đáp lại sự mặc khải bên ngoài (Kinh Thánh và sự cứu chuộc của Đấng Christ) cùng sự biến đổi bên trong bởi Đức Thánh Linh ngự trị &mdash; phó thác chính mình cho Đức Chúa Trời.</li>
</ol>
<div class="b100r-asset" role="note"><p class="b100r-asset-k">Khung dự trữ thẻ thảo luận</p><p><strong>Gợi ý hình ảnh:</strong> Thẻ 3 đoạn Tín điều &mdash; Đức Chúa Cha (Sáng tạo), Chúa Con (Cứu chuộc), Đức Thánh Linh (Đổi mới &amp; Đời sống Hội Thánh), mỗi đoạn kèm một câu Kinh Thánh và một ký hiệu động tác.</p></div>
</section>
<section class="b100r-sec tone-walk"><h3>4. Tân tín hữu bước đi thế nào? &mdash; 1 Hình ảnh + 1 Hành động sống</h3>
<ul>
<li><strong>1 Hình ảnh</strong>: Chúa Giê-xu hỏi môn đồ trong Ma-thi-ơ 16:15&ndash;16: &ldquo;Còn các ngươi nói Ta là ai?&rdquo; Phi-e-rơ thưa rằng Ngài là Đấng Christ, Con Đức Chúa Trời hằng sống. Đó là một lời xưng tín. Hôm nay, khi ai hỏi bạn tin gì, bạn có thể bắt đầu từ câu đầu tiên: &ldquo;Tôi tin Đức Chúa Trời Toàn Năng là Cha, Đấng dựng nên trời đất.&rdquo;</li>
<li><strong>1 Hành động trong tuần</strong>: Mỗi ngày tuần này, đọc chậm Bài tín điều các sứ đồ một lần (nhìn chữ đọc rất tốt). Dừng nhẹ ở mỗi chữ &ldquo;Tôi tin&rdquo; và tự hỏi: &ldquo;Điều này mình đã thật sự giao phó cho Chúa chưa?&rdquo; Viết lại một câu chạm lòng nhất hoặc một câu bạn muốn tìm hiểu thêm.</li>
<li><strong>1 Hành động Chúa Nhật</strong>: Chúa Nhật tới, nếu Hội Thánh cùng đọc tín điều, hãy đọc chậm rãi với cả tấm lòng; nếu Hội Thánh không đọc trong chương trình, hãy đọc thầm trước giờ nhóm và để ý bài thánh ca hay đoạn giảng nào nhắc đến một ý trong tín điều.</li>
</ul>
</section>
<section class="b100r-sec tone-plain"><h3>5. Trọng tâm giáo trình gốc: Tám &ldquo;Tôi tin&rdquo; &amp; 22 Bước động tác</h3>
<p>(Nguồn: <em>Bài Tín Điều Các Sứ Đồ Phiên Bản Động Tác v3</em> slide chính 3&ndash;5, 9&ndash;22; tài liệu tham khảo về mục đích, ý nghĩa và công dụng &mdash; trọn 22 bước.)</p>
<ul>
<li><strong>&ldquo;Làm động tác nhỏ, nhớ lẽ thật lớn&rdquo;</strong> (slide 3&ndash;4): phương pháp Bốn Báu kết hợp khẩu quyết, động tác và phương vị với mục tiêu dễ học, dễ hiểu, dễ nhớ, dễ chia sẻ lại.</li>
<li><strong>Mục đích phiên bản động tác</strong>: giúp tân tín hữu sớm nắm bức tranh đức tin khi thờ phượng, hát thánh ca, nghe giảng và đọc Kinh Thánh; giúp tín hữu lâu năm ôn tập và hướng dẫn người khác.</li>
<li><strong>Bố cục tam giác</strong>: đặt ba vật làm mốc ở ba góc tam giác biểu tượng cho Ba Ngôi; đứng bên trong tam giác biểu thị ở trong sự hiện diện Chúa là Hội Thánh; bước ra ngoài tam giác biểu thị được sai đi với hy vọng.</li>
<li><strong>Động tác nền &ldquo;Tôi tin&rdquo;</strong>: một bàn tay vỗ nhẹ và đặt lên ngực tỏ bày lòng tin chân thật; khi xưng nhận Đức Chúa Trời, ngón trỏ tay kia giơ thẳng lên cao chỉ có một Đức Chúa Trời duy nhất.</li>
<li><strong>Đức tin là gì</strong> (slide 14&ndash;21): đức tin không chỉ dựa vào mắt thấy hay tự mình tu dưỡng ngộ đạo, mà là bàn tay đón nhận ân điển ({v_ref("49:2:8-9", "vi")}: &ldquo;{v_txt("49:2:8-9", "vi1934")}&rdquo;).</li>
</ul>
<figure class="b100r-fig"><img src="../../images/t4/t3/v3/v3_s004_action_method.jpg" alt="Giáo trình gốc: Cấu trúc phương pháp động tác Bốn Báu &mdash; khẩu quyết, động tác, phương vị (slide chính v3 số 4)" loading="lazy"><figcaption>Giáo trình gốc: Ba yếu tố phiên bản động tác &mdash; khẩu quyết, động tác, phương vị: dễ học, dễ hiểu, dễ nhớ, dễ dạy (slide chính v3 số 4)</figcaption></figure>
<h4>Toàn cảnh 22 bước động tác qua năm vị trí</h4>
<ul>
<li><strong>Vị trí 1 &middot; Tôi tin Đức Chúa Trời là Cha (Bước 1&ndash;3)</strong>: Bước 1 &ldquo;Tôi tin Đức Chúa Trời&rdquo; (đặt tay lên ngực + ngón trỏ chỉ lên) &rarr; Bước 2 &ldquo;Cha Toàn Năng&rdquo; (hai tay nắm vững ngang hông như người mạnh mẽ và như người cha ôm con) &rarr; Bước 3 &ldquo;Đấng dựng nên trời đất&rdquo; (hai bàn tay úp mở ngang nhau rồi tách lên trên và xuống dưới như phân rẽ sáng tối).</li>
<li><strong>Vị trí 2 &middot; Tôi tin Chúa Giê-xu Christ (Bước 4&ndash;15)</strong>: Bước 4 &ldquo;Tôi tin Chúa Giê-xu Christ&rdquo; (tay lên ngực + ngón trỏ chỉ lên) &rarr; Bước 5 &ldquo;Con Độc Sanh&rdquo; (đưa ngón trỏ ra trước tầm mắt) &rarr; Bước 6 &ldquo;thai dựng bởi Đức Thánh Linh&rdquo; (hai ngón cái móc nhau, lòng bàn tay mở hạ xuống như chim bồ câu) &rarr; Bước 7 &ldquo;sanh bởi nữ đồng trinh Ma-ri&rdquo; (hai bàn tay nâng nhẹ trước bụng như bồng em bé) &rarr; Bước 8 &ldquo;chịu thương khó&rdquo; (hai cổ tay chụm ra trước như bị trói) &rarr; Bước 9 &ldquo;đóng đinh trên thập tự giá, chịu chết&rdquo; (hai tay dang ngang) &rarr; Bước 10 &ldquo;chôn, xuống âm phủ&rdquo; (buông tay cúi thấp người) &rarr; Bước 11 &ldquo;ngày thứ ba sống lại&rdquo; (giơ ba ngón tay, từ từ đứng thẳng, mở rộng hai tay trước ngực) &rarr; Bước 12 &ldquo;thăng thiên&rdquo; (hai ngón trỏ song song nâng từ bụng lên ngang mắt) &rarr; Bước 13 &ldquo;ngồi bên hữu Cha&rdquo; (chắp hai tay nghiêng nhẹ về bên phải) &rarr; Bước 14 &ldquo;từ đó Ngài sẽ trở lại&rdquo; (hai ngón trỏ song song hạ từ trên đầu xuống ngực) &rarr; Bước 15 &ldquo;phán xét kẻ sống và kẻ chết&rdquo; (bàn tay trái ngửa, ngón trỏ phải chạm phía trên rồi phía dưới lòng bàn tay).</li>
<li><strong>Vị trí 3 &middot; Tôi tin Đức Thánh Linh (Bước 16)</strong>: Bước 16 (tay đặt lên ngực, rồi làm động tác chim bồ câu đáp xuống).</li>
<li><strong>Vị trí 4 &middot; Giữa tam giác (Bước 17&ndash;19)</strong>: Bước 17 &ldquo;Hội Thánh phổ thông thánh khiết&rdquo; (hai tay giơ cao chạm đầu ngón giữa như mái nhà chung) &rarr; Bước 18 &ldquo;thánh đồ thông công&rdquo; (nâng đỡ khuỷu tay nhau nghiêng nhẹ qua lại) &rarr; Bước 19 &ldquo;sự tha tội&rdquo; (hai tay móc vào nhau như bị trói rồi tung mở dứt khoát).</li>
<li><strong>Vị trí 5 &middot; Bước ra ngoài tam giác (Bước 20&ndash;22)</strong>: Bước 20 &ldquo;thân thể sống lại&rdquo; (hơi cúi buông tay rồi vươn thẳng người mở hai tay ngang hông) &rarr; Bước 21 &ldquo;sự sống đời đời&rdquo; (đứng thẳng, hai tay mở cao trên đầu, ngước nhìn lên đầy hy vọng) &rarr; Bước 22 &ldquo;A-men&rdquo; (chắp hai tay, nối tiếp động tác A-men của T2).</li>
</ul>
<figure class="b100r-fig"><img src="../../images/t4/t3/v3/v3_s009_gestures_1.jpg" alt="Giáo trình gốc: Bảng động tác Bài Tín Điều Các Sứ Đồ câu 1 đến câu 7 (slide chính v3 số 9)" loading="lazy"><figcaption>Giáo trình gốc: Bảng động tác câu 1&ndash;7 (slide chính v3 số 9)</figcaption></figure>
<p>Hôm nay chỉ cần nhìn trọn bức tranh và làm theo một lượt; các bài sau sẽ tập kỹ từng cụm ngắn.</p>
<h4>Câu gốc ghi nhớ (VI 1934 &middot; Bản dịch chính thức khóa chuẩn)</h4>
<blockquote class="b100r-verse">&ldquo;{v_txt("45:10:10", "vi1934")}&rdquo; ({v_ref("45:10:10", "vi")})</blockquote>
<blockquote class="b100r-verse">&ldquo;{v_txt("55:1:13", "vi1934")}&rdquo; ({v_ref("55:1:13", "vi")})</blockquote>
<blockquote class="b100r-verse">&ldquo;{v_txt("43:20:31", "vi1934")}&rdquo; ({v_ref("43:20:31", "vi")})</blockquote>
</section>
<section class="b100r-sec tone-care"><h3>6. Quân bình đức tin &amp; Nhắc nhở chăn bầy: Xưng tín là phó thác, không phải kỳ thi</h3>
<ul>
<li><strong>Chưa thuộc lòng không sao cả</strong>: buổi đầu nhìn chữ và làm theo đã là sự dự phần thật sự. Đừng để việc chưa thuộc biến thành mặc cảm &ldquo;đức tin yếu.&rdquo;</li>
<li><strong>Có thắc mắc cứ nêu ra</strong>: băn khoăn về các cụm như &ldquo;sanh bởi nữ đồng trinh,&rdquo; &ldquo;xuống nơi âm phủ,&rdquo; hay &ldquo;thân thể sống lại&rdquo; là điều rất tự nhiên; hãy ghi câu hỏi lại để cùng tra xem Kinh Thánh trong các bài tiếp theo.</li>
<li><strong>Không so sánh các Hội Thánh</strong>: Hội Thánh đọc tín điều mỗi tuần hay không đọc thành tiếng đều có thể trung tín thờ phượng Chúa; hãy dự phần theo truyền thống Hội Thánh mình.</li>
<li><strong>Động tác phù hợp thể trạng</strong>: các bước cúi người, ngồi thấp hay giơ cao đều có thể làm khi ngồi trên ghế cho người lớn tuổi hoặc người hạn chế vận động.</li>
<li><strong>Đón nhận chia sẻ tổn thương nặng</strong>: khi học viên nhắc đến xâm hại, nghiện ngập hay sang chấn sâu, hãy lắng nghe dịu dàng, không gặng hỏi chi tiết tại lớp và chuyển tuyến chăm sóc mục vụ sau buổi học; riêng trường hợp trẻ vị thành niên bị hại hoặc nguy cơ tự hại, phải hỗ trợ khẩn cấp ngay, không chờ sau giờ học.</li>
</ul>
</section>
<section class="b100r-sec tone-plain"><h3>7. Tổng quan Cẩm nang Thực hành Bài Tín Điều (Dòng thần học R1&ndash;R19 &amp; Bảy bảng ứng dụng)</h3>
<p>Toàn trụ T3 sắp xếp 19 mệnh đề của Bài tín điều (R1&ndash;R19) thành năm dải thần học tương ứng với năm vị trí đứng và bảy bảng thực hành (giáo lý, đáp ứng cầu nguyện, nếp sống hằng ngày, thờ phượng Chúa Nhật, ranh giới mục vụ, câu hỏi nhóm nhỏ và liên kết tra cứu):</p>
<ul>
<li><strong>Đức Chúa Cha &middot; R1&ndash;R3 (Bài 2)</strong>: Cha Toàn Năng và Đấng Tạo Hóa &mdash; đưa lòng khỏi nỗi lo mồ côi để bước vào sự tôn thờ và tin cậy sự quan phòng của Ngài.</li>
<li><strong>Chúa Con &middot; R4&ndash;R12 (Bài 3&ndash;4)</strong>: Sự nhập thể, thập tự giá, chôn, sống lại, thăng thiên và tái lâm của Chúa Giê-xu Christ &mdash; đặt nền cứu rỗi trên sự kiện Tin Lành lịch sử.</li>
<li><strong>Đức Thánh Linh &middot; R13 (Bài 5&ndash;6)</strong>: Đấng Thánh Linh ngự trị và mầu nhiệm Ba Ngôi hiệp một trong một Đức Chúa Trời chân thật.</li>
<li><strong>Hội Thánh &amp; Tha tội &middot; R14&ndash;R16 (Bài 7&ndash;8)</strong>: Hội Thánh phổ thông thánh khiết, sự thông công của các thánh đồ và ân điển tha tội sống động giữa cộng đồng.</li>
<li><strong>Hy vọng &amp; A-men &middot; R17&ndash;R19 (Bài 9&ndash;10)</strong>: Sự sống lại của thân thể, sự sống đời đời và tiếng A-men giữ vững cốt lõi đức tin trong tình yêu thương.</li>
</ul>
<p class="b100r-handbook-note">Giáo viên song ngữ cần tra cứu trọn 16 bảng chi tiết nguyên bản có thể mở ngăn tham khảo bản gốc ngay bên dưới.</p>
</section>"""

    id_html = f"""<h2>Ringkasan Pengakuan Iman Rasuli &amp; Versi Gerakan / L1 Aku Percaya &middot; Pelajaran 1 dari 10</h2>
<section class="b100r-sec tone-plain"><h3>1. Pembuka: Dari &ldquo;Rumah Doa&rdquo; Melangkah ke &ldquo;Jalan Pengakuan&rdquo;</h3>
<p>Di T1 kita telah menyeberangi Jembatan Injil; di T2 kita belajar di dalam Rumah Doa untuk menyapa Bapa di surga. Namun suatu hari rekan kerja, keluarga, atau sahabat akan bertanya: &ldquo;Sebenarnya orang Kristen percaya apa?&rdquo; Banyak orang terdiam sejenak dan hanya menjawab singkat, &ldquo;Percaya Yesus.&rdquo;</p>
<p><strong>Pengakuan Iman Rasuli</strong> adalah jawaban bersama gereja di seluruh dunia. Kalimatnya ringkas &mdash; dibaca perlahan tidak sampai satu menit:</p>
<blockquote class="b100r-verse">Aku percaya kepada Allah, Bapa yang Mahakuasa, Khalik langit dan bumi.</blockquote>
<blockquote class="b100r-verse">Dan kepada Yesus Kristus, Anak-Nya yang tunggal, Tuhan kita, yang dikandung daripada Roh Kudus, lahir dari anak dara Maria, yang menderita di bawah pemerintahan Pontius Pilatus, disalibkan, mati dan dikuburkan, turun ke dalam kerajaan maut, pada hari yang ketiga bangkit pula dari antara orang mati, naik ke surga, duduk di sebelah kanan Allah, Bapa yang Mahakuasa, dan dari sana Ia akan datang untuk menghakimi orang yang hidup dan yang mati.</blockquote>
<blockquote class="b100r-verse">Aku percaya kepada Roh Kudus; gereja yang kudus dan am; persekutuan orang kudus; pengampunan dosa; kebangkitan tubuh; dan hidup yang kekal. Amin.</blockquote>
<p>Jika dihitung dalam edisi pengajaran ini, terdapat <strong>delapan pernyataan &ldquo;Aku percaya&rdquo;</strong>: percaya kepada Allah Bapa, kepada Yesus Kristus, kepada Roh Kudus, kepada gereja yang kudus dan am, kepada persekutuan orang kudus, kepada pengampunan dosa, kepada kebangkitan tubuh, dan kepada hidup yang kekal. Kita menjalaninya sebagai <strong>Jalan Pengakuan</strong> dengan <strong>22 gerakan</strong> di lima posisi lantai. Semboyan materi sumber ialah <strong>&ldquo;gerakan kecil, kebenaran besar&rdquo;</strong>: hari ini tujuannya hanya melihat gambaran utuh dan mencoba sekali bersama &mdash; tidak perlu langsung hafal semuanya.</p>
<p>(Rumusan terjemahan di tiap gereja dapat sedikit berbeda; ucapkan sesuai teks yang dipakai jemaat Anda.)</p>
<figure class="b100r-fig"><img src="../../images/t4/t3/v3/v3_s005_position_map.jpg" alt="Materi sumber: Peta lima posisi Pengakuan Iman Rasuli versi gerakan &mdash; segitiga posisi 1 sampai 3, tengah 4, luar 5 (slide utama v3 nomor 5)" loading="lazy"><figcaption>Materi sumber: Peta posisi versi gerakan &mdash; segitiga 1&ndash;3, tengah 4, luar 5 (slide utama v3 nomor 5)</figcaption></figure>
</section>
<section class="b100r-sec tone-worship"><h3>2. Mengaku Iman Adalah Menyembah: Bersama Mengucapkan &ldquo;Aku Percaya&rdquo; pada Hari Minggu</h3>
<p>Sepanjang pilar T3, ingatlah satu kalimat kunci: <strong>mengaku iman adalah menyembah</strong>. Materi sumber menyebutkan fungsi pertama pengakuan iman sebagai pengakuan serentak dalam ibadah: ketika seluruh jemaat mengucapkan Pengakuan Iman Rasuli dengan satu suara, itu menjadi kesaksian indah bahwa seluruh umat berakar pada iman yang sama dan bersekutu menyembah Allah yang benar.</p>
<p>Karena itu <strong>Pengakuan Iman</strong> dalam ibadah Minggu bukanlah pembacaan naskah kuno secara kaku, melainkan seluruh gereja berkata kepada Allah: &ldquo;Inilah iman kami.&rdquo; Letakkan kelima posisi pengakuan iman di samping tata ibadah Minggu, maka makna tiap bagian terlihat jelas:</p>
<ul>
<li><strong>Posisi 1 &middot; Aku percaya kepada Allah Bapa</strong> &harr; <strong>Panggilan Beribadah &amp; Pujian</strong>: datang ke hadapan Sang Pencipta langit dan bumi.
<ul><li>Aku bisa: saat menyanyi, memperhatikan siapa yang sedang dipuji dalam syair lagu.</li></ul></li>
<li><strong>Posisi 2 &middot; Aku percaya kepada Yesus Kristus</strong> &harr; <strong>Pembacaan Alkitab, Khotbah &amp; Perjamuan Kudus</strong>: mendengar dan mengingat karya penyelamatan Yesus bagi kita.
<ul><li>Aku bisa: saat mendengar khotbah, mencatat satu kalimat tentang Yesus.</li></ul></li>
<li><strong>Posisi 3 &middot; Aku percaya kepada Roh Kudus</strong> &harr; <strong>Doa Sebelum Firman</strong>: memohon Roh Kudus menolong kita memahami firman Allah.
<ul><li>Aku bisa: berdoa dalam hati, &ldquo;Roh Kudus, tolong aku mengerti dan taat.&rdquo;</li></ul></li>
<li><strong>Posisi 4 &middot; Gereja, Persekutuan Orang Kudus &amp; Pengampunan Dosa</strong> &harr; <strong>Doa Pengakuan Dosa, Salam Damai, Baptisan &amp; Doa Syafaat</strong>: hidup sebagai satu keluarga yang diampuni dan saling terhubung.
<ul><li>Aku bisa: menyapa dengan hangat seorang saudara seiman di dekatku.</li></ul></li>
<li><strong>Posisi 5 &middot; Kebangkitan Tubuh, Hidup Kekal &amp; Amin</strong> &harr; <strong>Berkat &amp; Pengutusan</strong>: kembali ke keseharian dengan pengharapan kebangkitan.
<ul><li>Aku bisa: seusai ibadah, membawa pulang satu kalimat pengharapan untuk minggu ini.</li></ul></li>
</ul>
<div class="b100r-asset b100r-illus" role="note"><p class="b100r-asset-k">Ruang ilustrasi &middot; Diagram buku pelajaran</p><p><strong>Saran diagram:</strong> Delapan &ldquo;Aku Percaya&rdquo; &times; Peta Partisipasi Ibadah Minggu &mdash; kolom kiri lima posisi lantai, kolom kanan bagian ibadah yang sejajar beserta satu langkah partisipasi.</p><p><strong>Penempatan:</strong> tepat di bawah daftar perbandingan di atas.</p></div>
<p>Tidak setiap gereja mengucapkan Pengakuan Iman setiap Minggu: ada yang membacakannya saat baptisan, Perjamuan Kudus, atau hari raya gerejawi; ada yang menyanyikannya; ada pula yang tidak mengucapkannya secara lisan dalam kebaktian. <strong>Ikuti tata ibadah gereja Anda sendiri.</strong> Walau tidak dibacakan keras-keras, setiap pokoknya tetap hadir di dalam nyanyian, khotbah, doa, dan sakramen hari Minggu.</p>
</section>
<section class="b100r-sec tone-word"><h3>3. Alkitab &amp; Konteks Iman: Dari Mana Pengakuan Iman Rasuli Berasal?</h3>
<p>Istilah <em>kredo</em> berasal dari kata Latin <em>Credo</em> yang berarti <strong>&ldquo;Aku percaya&rdquo;</strong>, sehingga tiap bagiannya diawali dengan &ldquo;Aku percaya.&rdquo; Disebut &ldquo;Rasuli&rdquo; karena mewarisi ajaran sehat para rasul. Materi sumber menegaskan: <strong>kedudukan pengakuan iman berada di bawah Alkitab dan tidak pernah menggantikan Alkitab</strong>. Berawal dari pengakuan baptisan gereja mula-mula, bentuk yang dipakai banyak gereja masa kini menjadi mapan sekitar abad kedelapan.</p>
<p>Akar pengakuan iman sesungguhnya ada di dalam Perjanjian Baru, ketika jemaat perdana sudah memakai pengakuan singkat:</p>
<ul>
<li>Paulus menulis dalam {v_ref("45:10:9", "id")}: &ldquo;{v_txt("45:10:9", "id_ayt")}&rdquo; Percaya di dalam hati dan mengaku dengan mulut adalah dua sisi dari ucapan &ldquo;Aku percaya.&rdquo;</li>
<li>Ia meneruskan berita Injil yang paling utama dalam {v_ref("46:15:3-4", "id")}: &ldquo;{v_txt("46:15:3-4", "id_ayt")}&rdquo; Bagian kedua Pengakuan Iman Rasuli menjabarkan inti Injil ini.</li>
<li>Ia juga mengingatkan Timotius dalam {v_ref("55:1:13", "id")}: &ldquo;{v_txt("55:1:13", "id_ayt")}&rdquo; Pengakuan iman berfungsi seperti kerangka pokok ajaran sehat yang menolong kita memegang teguh tulang punggung iman.</li>
</ul>
<p>Materi sumber merangkum tiga fungsi utama Pengakuan Iman Rasuli:</p>
<ul>
<li><strong>Pengakuan bersama dalam ibadah</strong>: menyatukan seluruh jemaat menyembah Allah dengan sehati.</li>
<li><strong>Kerangka pengajaran iman</strong>: memakai bahasa yang jernih, ringkas, namun utuh agar siapa pun dapat mengenal pokok iman Kristen.</li>
<li><strong>Batu uji membedakan ajaran sesat</strong>: menjaga kebenaran inti dari penyimpangan (dipelajari mendalam pada Pelajaran 10).</li>
</ul>
<p>Dalam pelajaran ini ada dua keseimbangan iman yang perlu dijaga:</p>
<ol>
<li><strong>Pengakuan Iman &amp; Alkitab</strong>: pengakuan iman penting karena merangkum Alkitab secara setia, bukan menambahkan ajaran baru di luar Alkitab. Setiap kalimatnya dapat dan patut diuji kembali ke dalam ayat Alkitab.</li>
<li><strong>&ldquo;Tahu&rdquo; &amp; &ldquo;Mempercayakan Diri&rdquo;</strong>: Yakobus 2:19 mengingatkan bahwa roh-roh jahat pun tahu Allah itu esa dan gemetar. Hafal pengakuan iman belum tentu sama dengan beriman. Iman sejati lahir dari penyataan Allah di dalam Alkitab dan penebusan Kristus serta karya pembaruan Roh Kudus di dalam hati &mdash; menyerahkan seluruh hidup kepada Allah.</li>
</ol>
<div class="b100r-asset" role="note"><p class="b100r-asset-k">Ruang kartu visual diskusi</p><p><strong>Saran visual:</strong> Kartu tiga bagian Pengakuan Iman &mdash; Bapa (Penciptaan), Anak (Penebusan), Roh Kudus (Pembaruan &amp; Kehidupan Gereja), masing-masing disertai satu ayat Alkitab dan satu ikon gerakan.</p></div>
</section>
<section class="b100r-sec tone-walk"><h3>4. Langkah Awal Petobat Baru: 1 Gambaran + 1 Aksi Hidup</h3>
<ul>
<li><strong>1 Gambaran</strong>: Yesus bertanya kepada murid-murid-Nya dalam Matius 16:15&ndash;16, &ldquo;Menurut kamu, siapakah Aku ini?&rdquo; Petrus menjawab bahwa Dialah Kristus, Anak Allah yang hidup. Itulah pengakuan iman. Hari ini, bila seseorang bertanya apa yang kamu percayai, kamu pun dapat memulai dari kalimat pertama: &ldquo;Aku percaya kepada Allah, Bapa yang Mahakuasa, Khalik langit dan bumi.&rdquo;</li>
<li><strong>1 Aksi harian</strong>: Sepanjang minggu ini, bacalah Pengakuan Iman Rasuli satu kali setiap hari (membaca teks sangat baik). Berhentilah sejenak pada tiap kata &ldquo;Aku percaya&rdquo; dan tanyakan pada diri sendiri: &ldquo;Apakah bagian ini sungguh sudah kuserahkan kepada Tuhan?&rdquo; Tuliskan satu kalimat yang paling menyentuh atau paling ingin kamu pelajari lebih lanjut.</li>
<li><strong>1 Aksi hari Minggu</strong>: Minggu depan, bila gerejamu mengucapkan Pengakuan Iman, ikutilah perlahan tanpa tergesa; bila tidak diucapkan dalam tata ibadah, bacalah dalam hati sebelum kebaktian dimulai dan perhatikan lagu atau bagian khotbah mana yang menyuarakan kalimat pengakuan iman tersebut.</li>
</ul>
</section>
<section class="b100r-sec tone-plain"><h3>5. Sorotan Materi Sumber: Delapan &ldquo;Aku Percaya&rdquo; &amp; 22 Langkah Versi Gerakan</h3>
<p>(Sumber: <em>Pengakuan Iman Rasuli Versi Gerakan v3</em> slide utama 3&ndash;5, 9&ndash;22; naskah acuan tujuan, makna, dan fungsi &mdash; mencakup seluruh 22 langkah.)</p>
<ul>
<li><strong>&ldquo;Gerakan kecil, kebenaran besar&rdquo;</strong> (slide 3&ndash;4): metode Empat Harta memadukan kata kunci, gerakan tubuh, dan posisi lantai agar mudah dipelajari, dipahami, diingat, dan diajarkan kembali.</li>
<li><strong>Tujuan versi gerakan</strong>: menolong petobat baru cepat mengikuti pengakuan iman serta memahami pokok iman saat beribadah, bernyanyi, mendengar khotbah, dan membaca Alkitab; sekaligus menolong jemaat lama mengulang dan membimbing orang lain.</li>
<li><strong>Tata letak segitiga</strong>: letakkan tiga penanda di tiga sudut segitiga yang melambangkan Tiga Pribadi Allah; berdiri di dalam segitiga melambangkan hidup di hadirat Allah sebagai gereja; melangkah keluar segitiga melambangkan diutus dengan pengharapan.</li>
<li><strong>Gerakan dasar &ldquo;Aku percaya&rdquo;</strong>: satu tangan menepuk lembut lalu diletakkan di dada sebagai tanda keyakinan yang sungguh; saat menyebut Allah, jari telunjuk tangan lainnya diangkat ke atas menandakan hanya ada satu Allah yang benar.</li>
<li><strong>Apa itu iman</strong> (slide 14&ndash;21): iman bukan sekadar percaya pada apa yang terlihat mata atau hasil olah batin sendiri, melainkan tangan terbuka yang menerima kasih karunia ({v_ref("49:2:8-9", "id")}: &ldquo;{v_txt("49:2:8-9", "id_ayt")}&rdquo;).</li>
</ul>
<figure class="b100r-fig"><img src="../../images/t4/t3/v3/v3_s004_action_method.jpg" alt="Materi sumber: Komponen metode gerakan Empat Harta &mdash; kata kunci, gerakan, posisi (slide utama v3 nomor 4)" loading="lazy"><figcaption>Materi sumber: Komponen metode gerakan &mdash; kata kunci, gerakan, posisi: mudah dipelajari, dipahami, diingat, dan diajarkan (slide utama v3 nomor 4)</figcaption></figure>
<h4>Drama Lengkap 22 Langkah di Lima Posisi</h4>
<ul>
<li><strong>Posisi 1 &middot; Allah Bapa (Langkah 1&ndash;3)</strong>: Langkah 1 &ldquo;Aku percaya kepada Allah&rdquo; (tangan di dada + telunjuk ke atas) &rarr; Langkah 2 &ldquo;Bapa yang Mahakuasa&rdquo; (kedua tangan mengepal kuat di samping pinggang, juga seperti ayah yang menggendong bayi) &rarr; Langkah 3 &ldquo;Khalik langit dan bumi&rdquo; (kedua telapak tangan bertemu mendatar lalu berpisah ke atas dan ke bawah seperti memisahkan terang dan gelap).</li>
<li><strong>Posisi 2 &middot; Yesus Kristus (Langkah 4&ndash;15)</strong>: Langkah 4 &ldquo;Aku percaya kepada Yesus Kristus Tuhan kita&rdquo; (tangan di dada + telunjuk ke atas) &rarr; Langkah 5 &ldquo;Anak-Nya yang tunggal&rdquo; (telunjuk dibawa ke depan mata) &rarr; Langkah 6 &ldquo;dikandung daripada Roh Kudus&rdquo; (kedua ibu jari berkaitan, telapak terbuka turun seperti burung merpati) &rarr; Langkah 7 &ldquo;lahir dari anak dara Maria&rdquo; (kedua telapak menengadah di depan perut seperti menimang bayi) &rarr; Langkah 8 &ldquo;menderita di bawah Pontius Pilatus&rdquo; (kedua pergelangan tangan dirapatkan di depan seperti terikat) &rarr; Langkah 9 &ldquo;disalibkan, mati&rdquo; (kedua lengan direntangkan mendatar) &rarr; Langkah 10 &ldquo;dikuburkan, turun ke kerajaan maut&rdquo; (lengan diturunkan sambil membungkuk rendah) &rarr; Langkah 11 &ldquo;hari ketiga bangkit pula&rdquo; (acungkan tiga jari sambil berdiri tegak, tangan terbuka di depan dada) &rarr; Langkah 12 &ldquo;naik ke surga&rdquo; (dua telunjuk sejajar naik dari depan perut ke setinggi mata) &rarr; Langkah 13 &ldquo;duduk di sebelah kanan Bapa&rdquo; (kedua telapak tangan menyatu condong ke kanan) &rarr; Langkah 14 &ldquo;dari sana Ia akan datang&rdquo; (dua telunjuk sejajar turun dari atas kepala ke dada) &rarr; Langkah 15 &ldquo;menghakimi yang hidup dan yang mati&rdquo; (telapak kiri terbuka ke atas, telunjuk kanan menyentuh bagian atas lalu bawah telapak).</li>
<li><strong>Posisi 3 &middot; Roh Kudus (Langkah 16)</strong>: Langkah 16 &ldquo;Aku percaya kepada Roh Kudus&rdquo; (tangan di dada, lalu gerakan merpati turun).</li>
<li><strong>Posisi 4 &middot; Di Tengah Segitiga (Langkah 17&ndash;19)</strong>: Langkah 17 &ldquo;gereja yang kudus dan am&rdquo; (kedua tangan diangkat, ujung jari tengah bertemu membentuk atap rumah) &rarr; Langkah 18 &ldquo;persekutuan orang kudus&rdquo; (saling menopang siku bergeser lembut ke kiri dan kanan) &rarr; Langkah 19 &ldquo;pengampunan dosa&rdquo; (jari kedua tangan saling mengait seperti terbelenggu lalu dilepaskan dengan bebas).</li>
<li><strong>Posisi 5 &middot; Melangkah Keluar Segitiga (Langkah 20&ndash;22)</strong>: Langkah 20 &ldquo;kebangkitan tubuh&rdquo; (membungkuk dengan tangan rileks lalu tegak kembali membuka tangan setinggi pinggang) &rarr; Langkah 21 &ldquo;hidup yang kekal&rdquo; (berdiri tegak, kedua tangan terentang tinggi di atas kepala sambil menengadah penuh harap) &rarr; Langkah 22 &ldquo;Amin&rdquo; (kedua telapak tanganatup berdoa, melanjutkan gerakan Amin dari T2).</li>
</ul>
<figure class="b100r-fig"><img src="../../images/t4/t3/v3/v3_s009_gestures_1.jpg" alt="Materi sumber: Tabel gerakan Pengakuan Iman Rasuli kalimat 1 sampai 7 (slide utama v3 nomor 9)" loading="lazy"><figcaption>Materi sumber: Tabel gerakan kalimat 1&ndash;7 (slide utama v3 nomor 9)</figcaption></figure>
<p>Hari ini cukup melihat gambaran utuh dan mengikuti sekali; pelajaran-pelajaran berikutnya akan melatih beberapa langkah demi langkah secara mendalam.</p>
<h4>Ayat Hafalan (ID AYT &middot; Terjemahan Resmi Terkunci)</h4>
<blockquote class="b100r-verse">&ldquo;{v_txt("45:10:10", "id_ayt")}&rdquo; ({v_ref("45:10:10", "id")})</blockquote>
<blockquote class="b100r-verse">&ldquo;{v_txt("55:1:13", "id_ayt")}&rdquo; ({v_ref("55:1:13", "id")})</blockquote>
<blockquote class="b100r-verse">&ldquo;{v_txt("43:20:31", "id_ayt")}&rdquo; ({v_ref("43:20:31", "id")})</blockquote>
</section>
<section class="b100r-sec tone-care"><h3>6. Keseimbangan Iman &amp; Penggembalaan: Mengaku Iman Adalah Mempercayakan Diri, Bukan Ujian</h3>
<ul>
<li><strong>Belum hafal tidak apa-apa</strong>: pada pertemuan pertama, membaca teks sambil mengikuti gerakan sudah merupakan partisipasi yang sungguh. Jangan biarkan belum hafal berubah menjadi rasa gagal beriman.</li>
<li><strong>Pertanyaan jujur boleh disampaikan</strong>: bertanya-tanya tentang kalimat seperti &ldquo;lahir dari anak dara,&rdquo; &ldquo;turun ke kerajaan maut,&rdquo; atau &ldquo;kebangkitan tubuh&rdquo; sangat wajar; catatlah hari ini karena tiap pelajaran berikutnya akan membahasnya dari Alkitab.</li>
<li><strong>Jangan membandingkan gereja</strong>: baik gereja yang membacakan Pengakuan Iman tiap pekan maupun yang tidak, keduanya dapat setia menyembah Tuhan; ikutilah tata ibadah gereja Anda.</li>
<li><strong>Sesuaikan gerakan dengan kondisi tubuh</strong>: untuk gerakan membungkuk, merendah, atau mengangkat tangan tinggi, lansia maupun peserta dengan keterbatasan gerak dapat melakukannya sambil duduk.</li>
<li><strong>Menyambut cerita luka berat dengan aman</strong>: bila peserta membagikan pengalaman kekerasan, kecanduan, atau trauma berat, sambutlah dengan lembut tanpa mengorek detail di kelas, lalu rujuk seusai pertemuan; namun bila menyangkut kekerasan terhadap anak di bawah umur atau tanda bahaya menyakiti diri, segera ambil tindakan darurat tanpa menunggu kelas selesai.</li>
</ul>
</section>
<section class="b100r-sec tone-plain"><h3>7. Ringkasan Buku Pegangan Praktik Pengakuan Iman Rasuli (Baris Teologis R1&ndash;R19 &amp; Tujuh Tabel)</h3>
<p>Di seluruh pilar T3, kesembilan belas pokok Pengakuan Iman Rasuli (R1&ndash;R19) disusun ke dalam lima jalur teologis yang sejajar dengan lima posisi lantai dan tujuh tabel praktik (doktrin, respons doa, etika harian, ibadah Minggu, batas penggembalaan, diskusi kelompok, dan tautan studi):</p>
<ul>
<li><strong>Allah Bapa &middot; R1&ndash;R3 (Pelajaran 2)</strong>: Bapa yang Mahakuasa dan Pencipta &mdash; menuntun hati dari kecemasan menuju penyembahan dan iman pada pemeliharaan-Nya.</li>
<li><strong>Yesus Kristus &middot; R4&ndash;R12 (Pelajaran 3&ndash;4)</strong>: Inkarnasi, salib, penguburan, kebangkitan, kenaikan, dan kedatangan kembali Kristus &mdash; menambatkan keselamatan pada karya Injil yang nyata.</li>
<li><strong>Roh Kudus &middot; R13 (Pelajaran 5&ndash;6)</strong>: Roh Kudus yang berdiam di dalam umat-Nya serta kesatuan Tritunggal Allah yang esa.</li>
<li><strong>Gereja &amp; Pengampunan &middot; R14&ndash;R16 (Pelajaran 7&ndash;8)</strong>: Gereja yang kudus dan am, persekutuan orang kudus, serta pengampunan dosa yang dihidupi bersama.</li>
<li><strong>Pengharapan &amp; Amin &middot; R17&ndash;R19 (Pelajaran 9&ndash;10)</strong>: Kebangkitan tubuh, hidup yang kekal, dan ucapan Amin yang menjaga inti kebenaran di dalam kasih.</li>
</ul>
<p class="b100r-handbook-note">Pengajar dwibahasa yang membutuhkan seluruh matriks 16 tabel bahasa sumber dapat membuka laci referensi bacaan sumber tepat di bawah.</p>
</section>"""

    return {
        "en": {
            "summary": "Full lesson text (quiet reading)",
            "meta": "~2400 words · ~12 min",
            "html": en_html,
        },
        "vi": {
            "summary": "Bài đọc đầy đủ (đọc tĩnh tâm)",
            "meta": "~2500 từ · ~12 phút",
            "html": vi_html,
        },
        "id": {
            "summary": "Bacaan lengkap pelajaran (baca tenang)",
            "meta": "~2300 kata · ~12 menit",
            "html": id_html,
        },
    }


def main() -> None:
    verses = load_canon_verses()
    for k in KEYS:
        if k not in verses:
            raise KeyError(f"Missing verse key in canon: {k}")

    pack = base_pack_shell(
        unit_id=UNIT_ID,
        title=q(
            "信經總覽＋動作版：我信",
            "Overview of the Apostles' Creed & Action Version: I Believe",
            "Tổng quan Bài Tín Điều Các Sứ Đồ & Phiên bản Động tác: Tôi Tin",
            "Ringkasan Pengakuan Iman Rasuli & Versi Gerakan: Aku Percaya",
        ),
        hero=HERO,
        child=CHILD,
        gallery=[
            "../../images/t4/t3/v3/v3_s005_position_map.jpg",
            "../../images/t4/t3/v3/v3_s004_action_method.jpg",
            "../../images/t4/t3/v3/v3_s009_gestures_1.jpg",
        ],
        scripture_primary=scripture_from_key(verses, "45:10:10"),
        memory_keys=list(KEYS),
        can_do=q(
            "能說出使徒信經的三段結構與八個「我信」，跟著走完五位置 22 步全貌一次，並在主日敬拜中認出宣信與信經的對應。",
            "Name the three articles and eight 'I believe' confessions of the Apostles' Creed, walk through the five positions and 22 gestures once, and recognize the Creed across Sunday worship.",
            "Nêu được cấu trúc ba phần và tám lời 'Tôi tin' của Bài tín điều các sứ đồ, cùng đi qua 5 vị trí 22 bước một lượt, và nhận ra sự tương ứng trong thờ phượng Chúa Nhật.",
            "Menyebutkan tiga bagian dan delapan pernyataan 'Aku percaya' dalam Pengakuan Iman Rasuli, mengikuti 5 posisi 22 gerakan satu kali, serta mengenali kesesuaiannya dalam ibadah Minggu.",
        ),
        hymn_refs=[
            q("《我信上帝》（信經聖詩）", "We Believe in One True God", "Tôi Tin Đức Chúa Trời", "Aku Percaya Allah yang Esa"),
            q("《聖哉聖哉聖哉》", "Holy, Holy, Holy", "Thánh Thay, Thánh Thay, Thánh Thay", "Suci, Suci, Suci"),
            q("《教會唯一的根基》", "The Church's One Foundation", "Nền Hội Thánh Duy Nhất", "Batu Penjuru Gereja"),
        ],
        rag_boundary=q(
            "信經地位次於聖經、不取代聖經；不設「15–30 分鐘背完」門檻，不把未背熟當信心不足；不點名嘲諷其他宗教；不比較各教會是否公開唸信經。",
            "The Creed stands under Scripture and never replaces it; no timed memorization gatekeeping; never mock other religions by name; do not compare churches over whether they recite creeds aloud.",
            "Tín điều đứng dưới Kinh Thánh và không thay thế Kinh Thánh; không ép thuộc lòng theo giờ; không nêu tên chế giễu tôn giáo khác; không so sánh các Hội Thánh về việc đọc hay không đọc tín điều.",
            "Pengakuan iman berada di bawah Alkitab dan tidak menggantikannya; tanpa target hafal berbatas waktu; jangan mengejek agama lain; jangan membandingkan tata ibadah antargereja.",
        ),
    )

    pack["slides"] = [
        {
            "slide_no": 1,
            "layout": "hero",
            "title": q("從禱告屋走上認信路", "Onto the Road of Confession", "Bước lên Lộ trình Xưng tín", "Melangkah ke Jalan Pengakuan"),
            "bullets": {
                "zh-Hant": ["基督徒到底信什麼？", "八個「我信」・一分鐘全貌"],
                "en": ["What do Christians believe?", "Eight 'I believe' in one minute"],
                "vi": ["Người Cơ Đốc thật sự tin gì?", "Tám lời 'Tôi tin' trong một phút"],
                "id": ["Apa yang dipercayai orang Kristen?", "Delapan 'Aku percaya' satu menit"],
            },
            "speaker_note": q("開場不考背誦，先看全貌。", "Open without memory tests; see the whole map first.", "Mở đầu không thi thuộc lòng; nhìn toàn cảnh trước.", "Buka tanpa ujian hafalan; lihat peta utuh dulu."),
        },
        {
            "slide_no": 2,
            "layout": "content",
            "title": q("認信就是敬拜", "To Confess Is to Worship", "Xưng tín là thờ phượng", "Mengaku Iman Adalah Menyembah"),
            "bullets": {
                "zh-Hant": ["五位置對應主日程序", "全教會同心說「我信」"],
                "en": ["Five positions map to Sunday", "One church confessing together"],
                "vi": ["Năm vị trí ứng với Chúa Nhật", "Cả Hội Thánh đồng thanh xưng tín"],
                "id": ["Lima posisi sejajar ibadah Minggu", "Seluruh jemaat mengaku bersama"],
            },
            "speaker_note": q("依所屬教會程序對照。", "Compare using your own church order.", "Đối chiếu theo chương trình Hội Thánh mình.", "Sesuaikan dengan tata ibadah gereja sendiri."),
        },
        {
            "slide_no": 3,
            "layout": "content",
            "title": q("信經從哪裡來？", "Where the Creed Came From", "Bài tín điều từ đâu ra?", "Asal-usul Pengakuan Iman"),
            "bullets": {
                "zh-Hant": ["Credo＝我信・源於聖經", "次於聖經・純正話語規模"],
                "en": ["Credo = I believe · rooted in Bible", "Under Scripture · sound pattern"],
                "vi": ["Credo = Tôi tin · gốc từ Kinh Thánh", "Dưới Kinh Thánh · mẫu mực lành mạnh"],
                "id": ["Credo = Aku percaya · akar Alkitab", "Di bawah Alkitab · pokok ajaran sehat"],
            },
            "speaker_note": q("羅 10:10；提後 1:13。", "Rom 10:10; 2 Tim 1:13.", "Rô-ma 10:10; 2 Ti 1:13.", "Rm 10:10; 2 Tim 1:13."),
        },
        {
            "slide_no": 4,
            "layout": "content",
            "title": q("五位置・22 步動作版", "5 Positions · 22 Gestures", "5 Vị trí · 22 Động tác", "5 Posisi · 22 Gerakan"),
            "bullets": {
                "zh-Hant": ["三角 1–3：父・子・聖靈", "中間 4 教會 → 外面 5 盼望"],
                "en": ["Triangle 1–3: Father, Son, Spirit", "Center 4 Church → Out 5 Hope"],
                "vi": ["Tam giác 1–3: Cha, Con, Thánh Linh", "Giữa 4 Hội Thánh → Ngoài 5 Hy vọng"],
                "id": ["Segitiga 1–3: Bapa, Anak, Roh", "Tengah 4 Gereja → Luar 5 Harapan"],
            },
            "speaker_note": q("長者可坐著用手勢參與。", "Seated gestures welcome for elders.", "Người lớn tuổi có thể ngồi làm động tác.", "Lansia dapat mengikuti sambil duduk."),
        },
        {
            "slide_no": 5,
            "layout": "content",
            "title": q("認信不是考試，是交託", "Trust, Not an Exam", "Phó thác, không phải kỳ thi", "Mempercayakan Diri, Bukan Ujian"),
            "bullets": {
                "zh-Hant": ["每天慢讀一次信經", "寫下最有感或想問的一句"],
                "en": ["Read the Creed slowly once daily", "Jot one touching line or question"],
                "vi": ["Mỗi ngày đọc chậm một lần", "Ghi một câu chạm lòng hoặc thắc mắc"],
                "id": ["Baca perlahan sekali sehari", "Catat satu kalimat atau pertanyaan"],
            },
            "speaker_note": q("允許疑問，後面逐課查考。", "Welcome honest questions for upcoming lessons.", "Đón nhận thắc mắc cho các bài sau.", "Sambut pertanyaan untuk pelajaran berikutnya."),
        },
    ]

    pack["flashcards"] = [
        {
            "id": "t3l1-fc-1",
            "verse_key": "45:10:10",
            "front": q("「信經」（Credo）是什麼意思？", "What does 'Creed' (Credo) mean?", "'Tín điều' (Credo) nghĩa là gì?", "Apa arti 'Kredo' (Credo)?"),
            "back": q("拉丁文 Credo 就是「我信」——心裡相信、口裡承認，把自己交託給神。", "Latin Credo means 'I believe'—believing in the heart and confessing with the mouth in living trust.", "Chữ La-tinh Credo là 'Tôi tin'—lòng tin cậy, miệng xưng nhận và phó thác đời sống cho Chúa.", "Kata Latin Credo berarti 'Aku percaya'—percaya di hati, mengaku dengan mulut, dan menyerahkan diri kepada Allah."),
        },
        {
            "id": "t3l1-fc-2",
            "verse_key": "55:1:13",
            "front": q("信經與聖經的關係是什麼？", "How does the Creed relate to Scripture?", "Tín điều liên hệ với Kinh Thánh thế nào?", "Bagaimana hubungan Pengakuan Iman dengan Alkitab?"),
            "back": q("信經次於聖經、不能取代聖經；它是從聖經整理出來的「純正話語的規模」。", "The Creed stands under Scripture and never replaces it; it is a faithful summary pattern of sound biblical words.", "Tín điều đứng dưới Kinh Thánh, không thay thế Kinh Thánh; đó là mẫu mực tóm lược lời dạy lành mạnh từ Kinh Thánh.", "Pengakuan iman berada di bawah Alkitab dan tidak menggantikannya; ia merangkum pokok ajaran sehat Alkitab."),
        },
        {
            "id": "t3l1-fc-3",
            "verse_key": "43:20:31",
            "front": q("信經的三個功用是什麼？", "What are the three functions of the Creed?", "Ba công dụng của Bài tín điều là gì?", "Apa tiga fungsi Pengakuan Iman Rasuli?"),
            "back": q("① 崇拜中的統一認信；② 教導中的信仰大綱；③ 辨別核心真理的試金石。", "1) United confession in worship; 2) Clear outline in teaching; 3) Touchstone for discerning core truth.", "1) Tuyên xưng hiệp một trong thờ phượng; 2) Đại cương đức tin trong dạy dỗ; 3) Đá thử vàng phân biệt lẽ thật.", "1) Pengakuan serentak dalam ibadah; 2) Kerangka pengajaran iman; 3) Batu uji membedakan kebenaran inti."),
        },
        {
            "id": "t3l1-fc-4",
            "verse_key": "45:10:10",
            "front": q("動作版五個位置代表什麼？", "What do the five floor positions picture?", "Năm vị trí đứng biểu thị điều gì?", "Apa makna lima posisi lantai versi gerakan?"),
            "back": q("三角 1 父、2 子、3 聖靈；中間 4 教會相通赦罪；走出三角 5 復活永生阿們。", "Triangle 1 Father, 2 Son, 3 Holy Spirit; Center 4 Church & forgiveness; Stepping out 5 Resurrection, eternal life & Amen.", "Tam giác 1 Cha, 2 Con, 3 Thánh Linh; Giữa 4 Hội Thánh & tha tội; Bước ra 5 Sống lại, sự sống đời đời & A-men.", "Segitiga 1 Bapa, 2 Anak, 3 Roh Kudus; Tengah 4 Gereja & pengampunan; Keluar 5 Kebangkitan, hidup kekal & Amin."),
        },
    ]

    pack["quiz"] = [
        {
            "id": "t3l1-q1",
            "verse_key": "55:1:13",
            "question": q("關於使徒信經與聖經的地位，哪一個說法正確？", "Which statement rightly describes the Creed and Scripture?", "Câu nào nói đúng về vị trí của Bài tín điều và Kinh Thánh?", "Pernyataan mana yang tepat mengenai Pengakuan Iman dan Alkitab?"),
            "options": {
                "zh-Hant": [
                    "信經從聖經整理而來，地位次於聖經、幫助我們守住純正話語的規模",
                    "信經可以取代聖經，不必再讀經文",
                    "信經是聖經之外加上去的新啟示",
                    "只有每週公開唸信經的教會才算真教會",
                ],
                "en": [
                    "The Creed summarizes Scripture, stands under Scripture, and helps us hold the pattern of sound words",
                    "The Creed replaces Scripture so we no longer need the Bible",
                    "The Creed adds new revelation outside the Bible",
                    "Only churches that recite the Creed weekly are true churches",
                ],
                "vi": [
                    "Tín điều tóm lược Kinh Thánh, đứng dưới Kinh Thánh và giúp giữ mẫu mực lời dạy lành mạnh",
                    "Tín điều thay thế Kinh Thánh nên không cần đọc Kinh Thánh nữa",
                    "Tín điều là mặc khải mới thêm ngoài Kinh Thánh",
                    "Chỉ Hội Thánh nào đọc tín điều mỗi tuần mới là Hội Thánh thật",
                ],
                "id": [
                    "Pengakuan iman merangkum Alkitab, berada di bawah Alkitab, dan menolong memegang pokok ajaran sehat",
                    "Pengakuan iman menggantikan Alkitab sehingga tak perlu baca Alkitab",
                    "Pengakuan iman adalah wahyu baru di luar Alkitab",
                    "Hanya gereja yang membacanya tiap minggu yang merupakan gereja sejati",
                ],
            },
            "answer_index": 0,
            "explanation": q("信經是被聖經定規的信仰大綱，每一句都回到經文查考。", "The Creed is governed by Scripture; every clause points back to the Bible.", "Tín điều chịu sự quy định của Kinh Thánh; mỗi câu đều quay về Kinh Thánh.", "Pengakuan iman tunduk pada Alkitab; tiap kalimat kembali diuji dengan Alkitab."),
        },
        {
            "id": "t3l1-q2",
            "verse_key": "45:10:10",
            "question": q("說「我信」在聖經裡真正的意思是什麼？", "What does saying 'I believe' truly mean in Scripture?", "Nói 'Tôi tin' trong Kinh Thánh thật sự có nghĩa gì?", "Apa makna sejati mengucapkan 'Aku percaya' menurut Alkitab?"),
            "options": {
                "zh-Hant": [
                    "不只是頭腦知道，更是回應神的啟示、把生命交託給這位神",
                    "只要在 15 分鐘內背完文字就算得救",
                    "靠自己修行參悟、心誠則靈",
                    "不能有任何疑問，有問題就是不信",
                ],
                "en": [
                    "More than head knowledge—responding to God's revelation and entrusting our life to Him",
                    "Memorizing the text within 15 minutes earns salvation",
                    "Self-powered enlightenment where sincerity makes anything true",
                    "Never having questions, since asking questions means unbelief",
                ],
                "vi": [
                    "Không chỉ biết trên lý trí, mà là đáp lại mặc khải của Chúa và phó thác đời sống cho Ngài",
                    "Thuộc lòng văn bản trong 15 phút là được cứu",
                    "Tự mình ngộ đạo, miễn thành tâm là linh ứng",
                    "Không được phép có thắc mắc nào cả",
                ],
                "id": [
                    "Lebih dari sekadar tahu di kepala—merespons penyataan Allah dan mempercayakan hidup kepada-Nya",
                    "Menghafal teks dalam 15 menit menjamin keselamatan",
                    "Pencerahan usaha sendiri asal hati tulus",
                    "Tidak boleh punya pertanyaan sama sekali",
                ],
            },
            "answer_index": 0,
            "explanation": q("知道、同意之外，還需要真實的信靠與交託。", "Beyond knowing and agreeing, biblical faith is living trust.", "Ngoài biết và đồng ý, đức tin Kinh Thánh là sự tin cậy phó thác.", "Melampaui tahu dan setuju, iman Alkitab adalah mempercayakan diri."),
        },
        {
            "id": "t3l1-q3",
            "verse_key": "43:20:31",
            "question": q("「認信就是敬拜」提醒我們主日聚會時可以怎麼做？", "How does 'to confess is to worship' guide our Sunday gathering?", "'Xưng tín là thờ phượng' nhắc chúng ta tham dự Chúa Nhật thế nào?", "Bagaimana 'mengaku iman adalah menyembah' menuntun ibadah Minggu kita?"),
            "options": {
                "zh-Hant": [
                    "同心宣信或從詩歌、證道、聖禮中認出我們所信的三一真神",
                    "把唸信經當成趕時間的例行公事",
                    "去評斷別間教會為什麼沒有唸信經",
                    "覺得自己只是台下看表演的觀眾",
                ],
                "en": [
                    "Confess with one heart—or recognize the triune God across hymns, preaching, and sacraments",
                    "Rush through the Creed as an empty routine",
                    "Judge other congregations that do not recite creeds aloud",
                    "Sit as passive spectators watching a stage show",
                ],
                "vi": [
                    "Đồng lòng tuyên xưng hoặc nhận ra Đức Chúa Trời Ba Ngôi qua thánh ca, bài giảng và thánh lễ",
                    "Đọc lướt cho xong như thủ tục",
                    "Phê phán Hội Thánh khác không đọc tín điều",
                    "Ngồi xem như khán giả ngoài cuộc",
                ],
                "id": [
                    "Mengaku sehati atau mengenali Allah Tritunggal lewat pujian, khotbah, dan sakramen",
                    "Membaca terburu-buru sekadar rutinitas",
                    "Menghakimi gereja lain yang tidak membacakannya",
                    "Duduk pasif sebagai penonton pertunjukan",
                ],
            },
            "answer_index": 0,
            "explanation": q("依所屬教會程序參與，每一段敬拜都在回應所信的神。", "Follow your church's order; every part of worship responds to the God we trust.", "Theo chương trình Hội Thánh mình; mỗi phần thờ phượng đều đáp lại Chúa.", "Ikuti tata gereja Anda; tiap bagian ibadah merespons Allah yang kita percayai."),
        },
        {
            "id": "t3l1-q4",
            "verse_key": "45:10:10",
            "question": q("動作版三角佈局中，「位置 4（三角中間）」與「位置 5（走出三角）」代表什麼？", "In the triangle floor map, what do Position 4 (center) and Position 5 (stepping out) represent?", "Trong sơ đồ tam giác, Vị trí 4 (ở giữa) và Vị trí 5 (bước ra ngoài) biểu thị gì?", "Dalam tata letak segitiga, apa makna Posisi 4 (tengah) dan Posisi 5 (melangkah keluar)?"),
            "options": {
                "zh-Hant": [
                    "中間 4 在神同在中作被赦免相通的教會；外面 5 帶著復活永生盼望被差遣進入生活",
                    "中間 4 是休息區；外面 5 是離開信仰",
                    "只有年輕人能走位，長者不能參與",
                    "做錯手勢就不算基督徒",
                ],
                "en": [
                    "Center 4: living in God's presence as a forgiven church; Outside 5: sent into daily life with resurrection hope",
                    "Center 4 is a rest break; Outside 5 means leaving faith",
                    "Only young people may join; elders cannot participate",
                    "Missing a gesture disqualifies someone as a Christian",
                ],
                "vi": [
                    "Giữa 4: sống trong sự hiện diện Chúa là Hội Thánh được tha tội; Ngoài 5: được sai vào đời với hy vọng phục sinh",
                    "Giữa 4 là chỗ nghỉ; Ngoài 5 là rời bỏ đức tin",
                    "Chỉ người trẻ mới được tham gia",
                    "Làm sai động tác thì không còn là Cơ Đốc nhân",
                ],
                "id": [
                    "Tengah 4: hidup di hadirat Allah sebagai gereja yang diampuni; Luar 5: diutus ke keseharian dengan harapan kebangkitan",
                    "Tengah 4 tempat istirahat; Luar 5 meninggalkan iman",
                    "Hanya anak muda yang boleh ikut",
                    "Salah gerakan berarti bukan orang Kristen",
                ],
            },
            "answer_index": 0,
            "explanation": q("做小動作講大道理；坐著用手勢也完全可以。", "Small gestures picture big gospel truths; seated gestures are equally welcome.", "Động tác nhỏ diễn tả lẽ thật lớn; ngồi làm động tác vẫn trọn vẹn.", "Gerakan kecil menggambarkan kebenaran besar; sambil duduk pun tetap penuh makna."),
        },
    ]

    pack["proto_content"] = {
        "hero_lead": q(
            "從禱告屋走上認信路：用八個「我信」與五個位置看懂基督徒信什麼——今天只求看過全貌、跟做一次，認信不是考試，是交託。",
            "Step from the Prayer House onto the Road of Confession: see what Christians believe through eight 'I believe' confessions and five positions—today just see the whole map once; confession is trust, not a test.",
            "Từ Nhà Cầu Nguyện bước lên Lộ trình Xưng tín: nhìn rõ người Cơ Đốc tin gì qua tám lời 'Tôi tin' và năm vị trí—hôm nay chỉ cần nhìn toàn cảnh và làm thử một lượt; xưng tín là phó thác, không phải kỳ thi.",
            "Dari Rumah Doa melangkah ke Jalan Pengakuan: lihat apa yang dipercayai orang Kristen lewat delapan 'Aku percaya' dan lima posisi—hari ini cukup melihat gambaran utuh sekali; pengakuan iman adalah mempercayakan diri, bukan ujian.",
        ),
        "worship_bridge": q(
            "⛪ 主日對應：宣信（統一認信）——全教會同心對神說「這是我們所信的」；不公開唸信經的教會，內容仍在詩歌、證道與聖禮裡。（依所屬教會程序）",
            "⛪ Sunday link: Affirmation of Faith—the congregation confesses together 'This is whom we trust'; where creeds aren't read aloud, their truths still live in hymns, preaching, and sacraments. (Follow your church's order.)",
            "⛪ Chúa Nhật: Tuyên xưng đức tin—cả Hội Thánh đồng lòng thưa 'Đây là Đấng chúng con tin'; nơi không đọc thành tiếng, nội dung vẫn sống trong thánh ca, bài giảng và thánh lễ. (Theo chương trình Hội Thánh bạn.)",
            "⛪ Ibadah Minggu: Pengakuan Iman—jemaat sehati berkata 'Inilah yang kami percayai'; bila tidak dibacakan lisan, isinya tetap hidup dalam pujian, khotbah, dan sakramen. (Ikuti tata gereja Anda.)",
        ),
        "take_home": q(
            "認信就是敬拜：拍胸說「我信」、舉指認獨一真神；把生命交託給父、子、聖靈。",
            "To confess is to worship: hand over heart for 'I believe', one finger upward for the one true God—entrusting life to Father, Son, and Holy Spirit.",
            "Xưng tín là thờ phượng: đặt tay lên ngực nói 'Tôi tin', một ngón chỉ lên xưng nhận Đức Chúa Trời duy nhất—phó thác đời sống cho Cha, Con và Thánh Linh.",
            "Mengaku iman adalah menyembah: tangan di dada untuk 'Aku percaya', satu telunjuk ke atas bagi Allah yang esa—menyerahkan hidup kepada Bapa, Anak, dan Roh Kudus.",
        ),
        "micro_theater": q(
            "✋ 基本動作「我信」：一手拍胸按在心上（真實信靠）＋另一手食指向上（獨一真神）；走過三角 1–3、中間 4、走出外面 5。",
            "✋ Basic 'I believe' gesture: one hand tapped firmly over the heart (sincere trust) + other index finger raised upward (one true God); walk triangle 1–3, center 4, step out 5.",
            "✋ Động tác nền 'Tôi tin': một tay đặt lên ngực (lòng tin thật) + ngón trỏ kia giơ lên (một Đức Chúa Trời); đi qua tam giác 1–3, giữa 4, bước ra 5.",
            "✋ Gerakan dasar 'Aku percaya': satu tangan di dada (percaya sungguh) + telunjuk tangan lain ke atas (satu Allah); jalani segitiga 1–3, tengah 4, keluar 5.",
        ),
        "one_action": q(
            "這週每天慢讀一次使徒信經（可看字），在每個「我信」停一秒問自己「我交託了嗎？」並記下最有感或最想問的一句。",
            "Read the Apostles' Creed slowly once a day this week (text in hand is great), pause at each 'I believe' to ask 'Have I entrusted this?', and jot down one touching line or question.",
            "Tuần này mỗi ngày đọc chậm Bài tín điều một lần (nhìn chữ rất tốt), dừng nhẹ ở mỗi chữ 'Tôi tin' tự hỏi 'Mình đã giao phó chưa?' và ghi lại một câu chạm lòng hoặc thắc mắc.",
            "Minggu ini bacalah Pengakuan Iman Rasuli perlahan sekali sehari (boleh melihat teks), berhenti sejenak di tiap 'Aku percaya' sambil bertanya 'Sudahkah kuserahkan?' lalu catat satu kalimat atau pertanyaan.",
        ),
        "prayer_std": q(
            "全能的父上帝，謝謝你賜下聖經，也藉歷代教會把純正話語的規模傳給我們。當我們說「我信」的時候，求聖靈幫助我們不只是頭腦知道，更是心裡相信、口裡承認，把這週的生活交託在父、子、聖靈手中。阿們。",
            "Almighty Father, thank You for giving us Scripture and handing down the pattern of sound words through Your Church. When we say 'I believe,' may the Holy Spirit move us beyond head knowledge to heartfelt trust and spoken confession, entrusting this week into the hands of Father, Son, and Holy Spirit. Amen.",
            "Lạy Đức Chúa Trời Toàn Năng là Cha, cảm tạ Ngài đã ban Kinh Thánh và truyền lại mẫu mực lời dạy lành mạnh qua Hội Thánh. Khi chúng con thưa 'Tôi tin', xin Đức Thánh Linh giúp chúng con không chỉ biết bằng lý trí mà tin trong lòng, xưng nơi miệng và phó thác tuần này trong tay Cha, Con và Thánh Linh. A-men.",
            "Ya Allah Bapa yang Mahakuasa, terima kasih atas Alkitab dan pokok ajaran sehat yang diwariskan melalui gereja-Mu. Saat kami berkata 'Aku percaya,' kiranya Roh Kudus menolong kami bukan sekadar tahu di kepala, melainkan percaya di hati, mengaku dengan mulut, dan menyerahkan minggu ini ke dalam tangan Bapa, Anak, dan Roh Kudus. Amin.",
        ),
        "prayer_short": q(
            "主啊，幫助我心裡相信、口裡承認，安心把自己交託給你。阿們。",
            "Lord, help me believe in my heart, confess with my mouth, and rest my life in You. Amen.",
            "Chúa ôi, xin giúp con lòng tin cậy, miệng xưng nhận và bình an phó thác đời con nơi Ngài. A-men.",
            "Tuhan, tolonglah aku percaya di dalam hati, mengaku dengan mulut, dan mempercayakan hidupku kepada-Mu. Amin.",
        ),
        "creed_road": {
            "intro": q(
                "點選五個方位，對照八個「我信」、動作版步數，以及主日敬拜怎麼參與：",
                "Tap each of the five floor positions to connect the eight 'I believe' clauses, action steps, and Sunday worship participation:",
                "Chạm từng vị trí trong 5 phương vị để kết nối tám lời 'Tôi tin', số bước động tác và cách dự phần thờ phượng Chúa Nhật:",
                "Ketuk kelima posisi untuk menghubungkan delapan 'Aku percaya', langkah gerakan, dan partisipasi ibadah Minggu:",
            ),
            "positions": [
                {
                    "id": "p1",
                    "icon": "①",
                    "badge": q("三角頂點 1｜第 1–3 步", "Corner 1 · Steps 1–3", "Góc 1 · Bước 1–3", "Sudut 1 · Langkah 1–3"),
                    "label": q("我信上帝（父）", "God the Father", "Đức Chúa Cha", "Allah Bapa"),
                    "creed": q("第 1 個我信：我信上帝，全能的父，創造天地的主（對應 L2）。", "1st 'I believe': God the Father Almighty, Maker of heaven and earth (Lesson 2).", "Lời 'Tôi tin' thứ 1: Đức Chúa Trời Toàn Năng là Cha, Đấng dựng nên trời đất (Bài 2).", "'Aku percaya' ke-1: Allah, Bapa yang Mahakuasa, Khalik langit dan bumi (Pelajaran 2)."),
                    "steps": q("拍胸＋一指向上（我信上帝）→ 雙拳置腰抱嬰勢（全能的父）→ 兩掌上下分開（創造天地）。", "Hand on heart + finger up (God) → strong/cradling arms at waist (Almighty Father) → palms parting up & down (Maker of heaven and earth).", "Tay lên ngực + ngón trỏ chỉ lên → hai nắm tay ngang hông như ôm con → hai lòng bàn tay tách trên dưới.", "Tangan di dada + telunjuk ke atas → kepalan kuat/menggendong di pinggang → telapak berpisah atas bawah."),
                    "worship": q("主日對應：宣召、讚美詩歌——來到創造並看顧我們的父面前。", "Sunday worship: Call to Worship & Praise—coming before our Creator and caring Father.", "Chúa Nhật: Lời kêu gọi thờ phượng & Ca ngợi—đến trước Đấng Tạo Hóa và Cha yêu thương.", "Ibadah Minggu: Panggilan Beribadah & Pujian—datang ke hadapan Sang Pencipta dan Bapa."),
                    "join": q("我可以：唱詩時留意歌詞正在讚美神的哪一種屬性與作為。", "I can: notice while singing which attribute or work of God the hymn praises.", "Tôi có thể: khi hát thánh ca, để ý lời ca đang ngợi khen mỹ đức nào của Chúa.", "Aku bisa: saat bernyanyi, memperhatikan sifat dan karya Allah yang sedang dipuji."),
                },
                {
                    "id": "p2",
                    "icon": "②",
                    "badge": q("三角頂點 2｜第 4–15 步", "Corner 2 · Steps 4–15", "Góc 2 · Bước 4–15", "Sudut 2 · Langkah 4–15"),
                    "label": q("我信耶穌基督（子）", "Jesus Christ the Son", "Chúa Con Giê-xu Christ", "Yesus Kristus Sang Anak"),
                    "creed": q("第 2 個我信：我主耶穌基督——降生、受難、十架、埋葬、復活、升天、再來審判（對應 L3–L4）。", "2nd 'I believe': Jesus Christ our Lord—birth, suffering, cross, burial, resurrection, ascension, return to judge (Lessons 3–4).", "Lời 'Tôi tin' thứ 2: Chúa Giê-xu Christ—giáng sinh, chịu khổ, thập tự, chôn, sống lại, thăng thiên, tái lâm phán xét (Bài 3–4).", "'Aku percaya' ke-2: Yesus Kristus Tuhan kita—lahir, menderita, salib, dikubur, bangkit, naik ke surga, datang menghakimi (Pelajaran 3–4)."),
                    "steps": q("第 4–9 步降生到十架（抱嬰、受綁、平伸雙臂）→ 第 10–15 步埋葬到復活升天再來審判（蹲下起立伸三指、雙指升降）。", "Steps 4–9 birth to cross (cradle, bound wrists, arms wide) → Steps 10–15 burial to resurrection, ascension & return (rise with 3 fingers, index fingers rise & descend).", "Bước 4–9 giáng sinh đến thập tự → Bước 10–15 chôn đến sống lại, thăng thiên, tái lâm phán xét.", "Langkah 4–9 kelahiran hingga salib → Langkah 10–15 dikubur hingga bangkit, naik ke surga, datang kembali."),
                    "worship": q("主日對應：讀經、證道、聖餐——聆聽並記念基督為我們成就的救贖。", "Sunday worship: Scripture Reading, Sermon & Lord's Supper—hearing and remembering Christ's saving work.", "Chúa Nhật: Đọc Kinh Thánh, Giảng luận & Tiệc Thánh—lắng nghe và nhớ ơn cứu chuộc của Đấng Christ.", "Ibadah Minggu: Pembacaan Alkitab, Khotbah & Perjamuan Kudus—mendengar dan mengenang karya tebusan Kristus."),
                    "join": q("我可以：聽道時記下一句關於耶穌為我們做了什麼的話。", "I can: write down one sentence during the sermon about what Jesus has done for us.", "Tôi có thể: khi nghe giảng, ghi lại một câu về điều Chúa Giê-xu đã làm cho chúng ta.", "Aku bisa: saat khotbah, mencatat satu kalimat tentang apa yang Yesus lakukan bagi kita."),
                },
                {
                    "id": "p3",
                    "icon": "③",
                    "badge": q("三角頂點 3｜第 16 步", "Corner 3 · Step 16", "Góc 3 · Bước 16", "Sudut 3 · Langkah 16"),
                    "label": q("我信聖靈", "The Holy Spirit", "Đức Thánh Linh", "Roh Kudus"),
                    "creed": q("第 3 個我信：我信聖靈——使人知罪、重生、明白真理並結出果子的保惠師（對應 L5–L6）。", "3rd 'I believe': the Holy Spirit—the Counselor who regenerates, illuminates truth, and bears fruit (Lessons 5–6).", "Lời 'Tôi tin' thứ 3: Đức Thánh Linh—Đấng Yên Ủi tái sanh, soi sáng lẽ thật và kết quả (Bài 5–6).", "'Aku percaya' ke-3: Roh Kudus—Penolong yang melahirkan baru, menerangi kebenaran, dan menghasilkan buah (Pelajaran 5–6)."),
                    "steps": q("第 16 步：一手拍胸說「我信」，接著兩拇指相勾、掌心向外如鴿子溫柔降下。", "Step 16: tap hand over heart for 'I believe,' then link thumbs with open palms descending gently like a dove.", "Bước 16: vỗ nhẹ tay lên ngực nói 'Tôi tin', rồi móc hai ngón cái mở bàn tay hạ xuống như chim bồ câu.", "Langkah 16: tepuk tangan di dada untuk 'Aku percaya', lalu kaitkan ibu jari turun lembut bagai merpati."),
                    "worship": q("主日對應：證道前的求光照禱告——求聖靈打開我們的心明白神的話。", "Sunday worship: Prayer for Illumination—asking the Holy Spirit to open our hearts to God's Word.", "Chúa Nhật: Cầu nguyện soi sáng trước bài giảng—xin Đức Thánh Linh mở lòng hiểu Lời Chúa.", "Ibadah Minggu: Doa Mohon Pencerahan—memohon Roh Kudus membuka hati memahami firman."),
                    "join": q("我可以：讀經聽道前在心裡安靜說：「聖靈，求你幫助我明白並順服。」", "I can: pray quietly before Scripture is read, 'Holy Spirit, help me understand and obey.'", "Tôi có thể: thầm nguyện trước khi nghe Lời Chúa: 'Xin Đức Thánh Linh giúp con hiểu và vâng theo.'", "Aku bisa: berdoa dalam hati sebelum firman dibacakan, 'Roh Kudus, tolong aku mengerti dan taat.'"),
                },
                {
                    "id": "p4",
                    "icon": "④",
                    "badge": q("走入三角中間｜第 17–19 步", "Triangle Center · Steps 17–19", "Giữa tam giác · Bước 17–19", "Tengah Segitiga · Langkah 17–19"),
                    "label": q("教會・相通・赦罪", "Church · Communion · Forgiveness", "Hội Thánh · Thông công · Tha tội", "Gereja · Persekutuan · Pengampunan"),
                    "creed": q("第 4–6 個我信：聖而公之教會、聖徒相通、罪得赦免——活在三一神同在中的一家人（對應 L7–L8）。", "4th–6th 'I believe': holy universal Church, communion of saints, forgiveness of sins—one forgiven family in God's presence (Lessons 7–8).", "Lời 'Tôi tin' thứ 4–6: Hội Thánh phổ thông thánh khiết, thánh đồ thông công, sự tha tội—một gia đình trong sự hiện diện Chúa (Bài 7–8).", "'Aku percaya' ke-4 s/d ke-6: gereja yang kudus dan am, persekutuan orang kudus, pengampunan dosa—satu keluarga di hadirat Allah (Pelajaran 7–8)."),
                    "steps": q("第 17 步雙手指尖相碰作屋頂（教會）→ 第 18 步互扶手肘輕移（相通）→ 第 19 步雙手互勾再甩開得自由（罪得赦免）。", "Step 17 fingertips form a home roof (Church) → Step 18 support elbows side to side (communion) → Step 19 hooked hands flung free (forgiveness).", "Bước 17 đầu ngón tay chạm làm mái nhà → Bước 18 nâng khuỷu tay nhau → Bước 19 tay móc nhau rồi tung mở tự do.", "Langkah 17 ujung jari membentuk atap rumah → Langkah 18 saling menopang siku → Langkah 19 tangan terkait dilepas bebas."),
                    "worship": q("主日對應：認罪禱告、彼此問安、洗禮、彼此代禱。", "Sunday worship: Prayer of Confession, Passing the Peace, Baptism, and Intercession.", "Chúa Nhật: Cầu nguyện xưng tội, Chào thăm nhau, Báp-têm và Cầu thay.", "Ibadah Minggu: Doa Pengakuan Dosa, Salam Damai, Baptisan, dan Doa Syafaat."),
                    "join": q("我可以：散會或問安時，主動溫暖問候身邊一位弟兄姊妹或新朋友。", "I can: warmly greet one brother, sister, or newcomer sitting near me.", "Tôi có thể: chủ động chào hỏi ấm áp một anh chị em hay thân hữu ngồi gần.", "Aku bisa: menyapa dengan hangat seorang saudara seiman atau tamu baru di dekatku."),
                },
                {
                    "id": "p5",
                    "icon": "⑤",
                    "badge": q("走出三角外面｜第 20–22 步", "Outside Triangle · Steps 20–22", "Bước ra ngoài · Bước 20–22", "Keluar Segitiga · Langkah 20–22"),
                    "label": q("復活・永生・阿們", "Resurrection · Eternal Life · Amen", "Sống lại · Sự sống đời đời · A-men", "Kebangkitan · Hidup Kekal · Amin"),
                    "creed": q("第 7–8 個我信＋阿們：我信身體復活、我信永生、阿們——帶著盼望與使命走回日常（對應 L9–L10）。", "7th–8th 'I believe' + Amen: resurrection of the body, life everlasting, Amen—sent into everyday life with hope (Lessons 9–10).", "Lời 'Tôi tin' thứ 7–8 + A-men: thân thể sống lại, sự sống đời đời, A-men—được sai vào đời sống với hy vọng (Bài 9–10).", "'Aku percaya' ke-7 & ke-8 + Amin: kebangkitan tubuh, hidup yang kekal, Amin—diutus ke keseharian dengan pengharapan (Pelajaran 9–10)."),
                    "steps": q("第 20 步彎腰後挺身張手到腰（身體復活）→ 第 21 步雙手高舉望天（永生）→ 第 22 步雙手合十（阿們）。", "Step 20 bow then rise upright opening hands (bodily resurrection) → Step 21 arms raised overhead looking up (eternal life) → Step 22 palms folded (Amen).", "Bước 20 cúi rồi vươn thẳng mở hai tay → Bước 21 giơ cao hai tay ngước nhìn hy vọng → Bước 22 chắp hai tay A-men.", "Langkah 20 membungkuk lalu tegak membuka tangan → Langkah 21 tangan terangkat menengadah → Langkah 22 tangan berdoa Amin."),
                    "worship": q("主日對應：祝禱與差遣——帶著復活盼望走進家庭、職場與鄰舍。", "Sunday worship: Benediction & Sending—stepping back into home, work, and neighborhood with resurrection hope.", "Chúa Nhật: Chúc phước & Sai phái—mang hy vọng phục sinh bước vào gia đình, công việc và xóm giềng.", "Ibadah Minggu: Berkat & Pengutusan—melangkah ke keluarga, kerja, dan sesama dengan harapan kebangkitan."),
                    "join": q("我可以：散會前選一句今天領受的話，作為這週帶進生活的盼望。", "I can: choose one sentence received in worship today to carry into my week.", "Tôi có thể: trước khi ra về, chọn một câu Lời Chúa đem theo vào tuần mới.", "Aku bisa: sebelum pulang, memilih satu kalimat berkat untuk dibawa sepanjang minggu."),
                },
            ],
            "care_note": q(
                "💡 溫馨提醒：各教會主日程序與信經譯詞略有不同（有的每週唸、有的節期唸、有的唱進詩歌），請依所屬教會習慣參與，不比較高下。",
                "💡 Gentle note: churches vary in liturgy and translation wording (weekly recitation, feast days, or sung in hymns); participate in your own church's rhythm without comparing.",
                "💡 Nhắc nhẹ: chương trình và bản dịch mỗi Hội Thánh có khác nhau (đọc hằng tuần, dịp lễ hoặc hát thánh ca); hãy tham dự theo Hội Thánh mình, không so sánh.",
                "💡 Catatan lembut: tata ibadah dan rumusan teks tiap gereja dapat berbeda (mingguan, hari raya, atau dinyanyikan); ikuti kebiasaan gereja Anda tanpa membandingkan.",
            ),
        },
        "creed_cards": {
            "intro": q(
                "點卡翻面：一次掌握八個「我信」的骨架、三個功用與兩個界線：",
                "Tap any card to flip: grasp the eight 'I believe' landmarks, three functions, and two key guardrails:",
                "Chạm thẻ để lật: nắm gọn tám mốc 'Tôi tin', ba công dụng và hai ranh giới đức tin:",
                "Ketuk kartu untuk membalik: pahami delapan 'Aku percaya', tiga fungsi, dan dua rambu iman:",
            ),
            "items": [
                {
                    "id": "eight",
                    "front": q("① 八個「我信」地標", "1. Eight 'I Believe' Landmarks", "1. Tám mốc 'Tôi tin'", "1. Delapan Tonggak 'Aku Percaya'"),
                    "back": q("信父、信子、信聖靈；信教會、信聖徒相通、信罪得赦免；信身體復活、信永生。一分鐘走完救恩全貌。", "Father, Son, Holy Spirit; Church, communion of saints, forgiveness of sins; bodily resurrection, life everlasting—the whole gospel map in under a minute.", "Tin Cha, Con, Thánh Linh; Hội Thánh, thánh đồ thông công, tha tội; thân thể sống lại, sự sống đời đời—trọn bức tranh cứu rỗi trong một phút.", "Bapa, Anak, Roh Kudus; gereja, persekutuan orang kudus, pengampunan dosa; kebangkitan tubuh, hidup kekal—peta keselamatan utuh dalam satu menit."),
                },
                {
                    "id": "motto",
                    "front": q("② 做小動作，講大道理", "2. Small Gestures, Great Truths", "2. Động tác nhỏ, lẽ thật lớn", "2. Gerakan Kecil, Kebenaran Besar"),
                    "back": q("口訣＋動作＋方位：易學、易明、易記、易教；拍胸代表真誠交託，一指向上代表獨一真神。", "Cues + gestures + floor positions: easy to learn, grasp, remember, and share; hand on heart for trust, one finger up for the one God.", "Khẩu quyết + động tác + phương vị: dễ học, dễ hiểu, dễ nhớ, dễ chia sẻ; tay lên ngực tỏ lòng tin, một ngón chỉ lên xưng một Đức Chúa Trời.", "Kata kunci + gerakan + posisi: mudah dipelajari, dipahami, diingat, diajarkan; tangan di dada tanda percaya, telunjuk ke atas tanda Allah esa."),
                },
                {
                    "id": "fn1",
                    "front": q("③ 功用一：崇拜統一認信", "3. Function 1: United Worship", "3. Công dụng 1: Hiệp một thờ phượng", "3. Fungsi 1: Kesatuan Ibadah"),
                    "back": q("眾信徒同聲說「我信」，見證我們同屬一個身體、同拜一位三一真神。", "Believers confessing with one voice bear witness that we belong to one Body worshiping one triune God.", "Hội chúng đồng thanh nói 'Tôi tin' làm chứng chúng ta thuộc một Thân Thể, cùng thờ phượng một Đức Chúa Trời Ba Ngôi.", "Jemaat sehati mengucapkan 'Aku percaya' menyaksikan kita satu Tubuh yang menyembah Allah Tritunggal."),
                },
                {
                    "id": "fn2",
                    "front": q("④ 功用二：教導信仰大綱", "4. Function 2: Teaching Outline", "4. Công dụng 2: Đại cương dạy dỗ", "4. Fungsi 2: Kerangka Pengajaran"),
                    "back": q("像提後 1:13「純正話語的規模」，幫初信者聽道、讀經時知道自己在地圖的哪裡。", "Like 2 Tim 1:13's 'form of sound words,' giving new believers a clear map when reading Scripture and hearing sermons.", "Như 'mẫu mực lời dạy lành mạnh' (2 Ti 1:13), giúp tân tín hữu định vị rõ khi đọc Kinh Thánh và nghe giảng.", "Seperti 'pokok-pokok ajaran sehat' (2 Tim 1:13), memberi peta jelas saat membaca Alkitab dan mendengar khotbah."),
                },
                {
                    "id": "fn3",
                    "front": q("⑤ 功用三：辨別核心試金石", "5. Function 3: Discerning Core Truth", "5. Công dụng 3: Đá thử vàng lẽ thật", "5. Fungsi 3: Batu Uji Kebenaran Inti"),
                    "back": q("在父創造、子救贖、靈更新的核心真理上站穩，分辨偏離福音的教導（L10 深練）。", "Stand firm on Father's creation, Son's redemption, and Spirit's renewal to discern teachings that drift from the gospel (Lesson 10).", "Đứng vững nơi Cha sáng tạo, Con cứu chuộc, Linh đổi mới để phân biệt lời dạy lệch khỏi Tin Lành (Bài 10).", "Berdiri teguh pada penciptaan Bapa, penebusan Anak, pembaruan Roh untuk mengenali ajaran yang menyimpang (Pelajaran 10)."),
                },
                {
                    "id": "balance",
                    "front": q("⑥ 次於聖經・知道更要信靠", "6. Under Scripture · Trust Beyond Knowing", "6. Dưới Kinh Thánh · Tin cậy hơn chỉ biết", "6. Di Bawah Alkitab · Percaya Lebih dari Tahu"),
                    "back": q("信經不取代聖經；會背也不等於得救（雅 2:19）——真信心是回應神啟示、把自己交託給祂。", "The Creed never replaces Scripture, and reciting isn't saving faith (Jas 2:19)—true faith entrusts our whole self to God.", "Tín điều không thay Kinh Thánh, thuộc lòng chưa phải đức tin cứu rỗi (Gia 2:19)—đức tin thật là phó thác đời mình cho Chúa.", "Pengakuan iman tak menggantikan Alkitab, hafal belum tentu iman sejati (Yak 2:19)—iman sejati menyerahkan diri kepada Allah."),
                },
            ],
            "care_note": q(
                "🌿 今天不求一次背完 22 步——能看著字跟做一次、選出一句最有感或最想問的話，就已經踏上認信路了！",
                "🌿 No need to memorize all 22 steps today—following along once with text in hand and picking one line or question already puts you on the path!",
                "🌿 Hôm nay chưa cần thuộc hết 22 bước—nhìn chữ làm theo một lượt và chọn một câu chạm lòng hay thắc mắc là bạn đã bước lên lộ trình rồi!",
                "🌿 Hari ini tidak perlu hafal seluruh 22 langkah—mengikuti sekali sambil melihat teks dan memilih satu kalimat atau pertanyaan sudah memulai perjalanan!",
            ),
        },
        "confess_card": {
            "storage_key": "b100_t3_l1_note",
            "title": q("✍️ 我的第一張「我信」與提問小卡", "✍️ My First 'I Believe' & Question Card", "✍️ Thẻ 'Tôi tin' & Câu hỏi đầu tiên của tôi", "✍️ Kartu 'Aku Percaya' & Pertanyaan Pertamaku"),
            "prompt": q("寫下今天讀信經最有感的一句，或最想在後面幾課弄明白的一個問題：", "Write one line of the Creed that spoke to you today, or one honest question you want to explore in upcoming lessons:", "Viết một câu trong Bài tín điều chạm lòng bạn hôm nay, hoặc một câu hỏi bạn muốn tìm hiểu ở các bài sau:", "Tuliskan satu kalimat Pengakuan Iman yang paling menyentuh hari ini, atau satu pertanyaan jujur untuk pelajaran berikutnya:"),
            "placeholder": q("我最有感的一句是：「我信上帝，全能的父……」／我想問的是：……", "The phrase touching me most: 'I believe in God the Father Almighty...' / One question I want to ask: ...", "Câu chạm lòng tôi nhất: 'Tôi tin Đức Chúa Trời Toàn Năng là Cha...' / Điều tôi muốn hỏi thêm: ...", "Kalimat yang paling menyentuhku: 'Aku percaya kepada Allah, Bapa yang Mahakuasa...' / Pertanyaanku: ..."),
            "save_hint": q("只存在你的本機瀏覽器，不會上傳，請放心寫下真實感受或疑問。", "Saved only in your local browser and never uploaded—feel free to write honest thoughts or questions.", "Chỉ lưu trên trình duyệt thiết bị của bạn, không tải lên mạng—hãy thoải mái ghi cảm nhận hay thắc mắc thật.", "Hanya tersimpan di peramban perangkat ini dan tidak diunggah—silakan tulis perasaan atau pertanyaan jujur."),
            "care_note": q("認信不是考試；帶著誠實的疑問跟神同行，正是信心成長的開始。", "Confession is not an exam; walking with God with honest questions is how real faith grows.", "Xưng tín không phải kỳ thi; đem thắc mắc chân thật cùng đi với Chúa chính là khởi đầu lớn lên trong đức tin.", "Pengakuan iman bukan ujian; berjalan bersama Allah dengan pertanyaan jujur adalah awal bertumbuhnya iman."),
        },
        "action48": {
            "storage_key": "b100_t3_l1_action48",
            "label": q("48 小時行動打卡", "48-hour action check-in", "Đánh dấu hành động 48 giờ", "Centang aksi 48 jam"),
            "done": q("已完成：慢讀過一次使徒信經＋做過第 1 步「我信」手勢！", "Done: read the Apostles' Creed slowly once + practiced the Step 1 'I believe' gesture!", "Đã xong: đã đọc chậm Bài tín điều một lần + làm động tác Bước 1 'Tôi tin'!", "Selesai: sudah membaca Pengakuan Iman perlahan sekali + melakukan gerakan Langkah 1 'Aku percaya'!"),
            "todo": q("尚未打卡——在 48 小時內看著字慢讀一次信經、拍胸說「我信」即可打卡", "Not yet—read the Creed slowly once with text in hand and tap your heart for 'I believe' within 48 hours", "Chưa đánh dấu—trong 48 giờ hãy nhìn chữ đọc chậm Bài tín điều một lần và đặt tay lên ngực nói 'Tôi tin'", "Belum—dalam 48 jam bacalah Pengakuan Iman perlahan sekali sambil menepuk dada 'Aku percaya'"),
        },
        "highlight_cards": [
            {
                "title": q("八個「我信」一幅地圖", "Eight 'I Believe' Map", "Bản đồ tám lời 'Tôi tin'", "Peta Delapan 'Aku Percaya'"),
                "body": q("父創造、子救贖、聖靈更新與教會盼望——一分鐘回答「基督徒信什麼」。", "Father creates, Son redeems, Spirit renews in Church and hope—answering 'what Christians believe' in one minute.", "Cha sáng tạo, Con cứu chuộc, Thánh Linh đổi mới trong Hội Thánh và hy vọng—trả lời gọn trong một phút.", "Bapa mencipta, Anak menebus, Roh memperbarui dalam gereja dan harapan—menjawab ringkas dalam satu menit."),
            },
            {
                "title": q("認信就是主日敬拜", "Confession Is Worship", "Xưng tín là thờ phượng", "Pengakuan Adalah Ibadah"),
                "body": q("五個位置對應宣召、聽道聖餐、求光照、相通認罪與差遣祝福。", "Five positions connect Call to Worship, Word & Table, Illumination, Fellowship, and Sending.", "Năm vị trí kết nối Kêu gọi thờ phượng, Lời & Tiệc Thánh, Cầu soi sáng, Thông công và Sai phái.", "Lima posisi menghubungkan Panggilan Ibadah, Firman & Meja Tuhan, Doa Pencerahan, Persekutuan, dan Pengutusan."),
            },
            {
                "title": q("次於聖經・真誠交託", "Under Scripture · Living Trust", "Dưới Kinh Thánh · Phó thác thật", "Di Bawah Alkitab · Iman Hidup"),
                "body": q("信經總結聖經而不取代聖經；不比背誦快慢，把生命交託給神。", "The Creed summarizes Scripture without replacing it; never race memory—entrust your life to God.", "Tín điều tóm lược chứ không thay Kinh Thánh; không đua tốc độ thuộc lòng mà phó thác đời mình cho Chúa.", "Pengakuan iman merangkum tanpa menggantikan Alkitab; bukan lomba hafal melainkan mempercayakan hidup."),
            },
        ],
        "gestures": [
            {
                "step": 1,
                "title": q("基本動作｜我信", "Base Gesture · I Believe", "Động tác nền · Tôi tin", "Gerakan Dasar · Aku Percaya"),
                "cue": q("一手拍胸按心＋另一手食指向上", "Hand tapped over heart + other index finger raised up", "Một tay đặt lên ngực + ngón trỏ kia chỉ lên cao", "Satu tangan di dada + telunjuk lain terangkat ke atas"),
                "verse_ref": "Rom 10:10",
                "desc": q("心裡相信、口裡承認；所信的是獨一真神。", "Believing in the heart and confessing with the mouth the one true God.", "Lòng tin cậy, miệng xưng nhận một Đức Chúa Trời chân thật duy nhất.", "Percaya di hati dan mengaku dengan mulut kepada satu Allah yang benar."),
            },
            {
                "step": 2,
                "title": q("位置 1｜第 1–3 步（父）", "Position 1 · Steps 1–3 (Father)", "Vị trí 1 · Bước 1–3 (Cha)", "Posisi 1 · Langkah 1–3 (Bapa)"),
                "cue": q("拍胸舉指 → 雙拳置腰抱嬰勢 → 兩掌上下分開", "Heart & finger → strong/cradling waist arms → palms part up & down", "Tay lên ngực → hai tay ngang hông → hai bàn tay tách trên dưới", "Tangan di dada → kepalan menggendong → telapak pisah atas bawah"),
                "verse_ref": "Gen 1:1",
                "desc": q("我信上帝，全能的父，創造天地的主。", "I believe in God the Father Almighty, Maker of heaven and earth.", "Tôi tin Đức Chúa Trời Toàn Năng là Cha, Đấng dựng nên trời đất.", "Aku percaya kepada Allah, Bapa yang Mahakuasa, Khalik langit dan bumi."),
            },
            {
                "step": 3,
                "title": q("位置 2｜第 4–15 步（子）", "Position 2 · Steps 4–15 (Son)", "Vị trí 2 · Bước 4–15 (Con)", "Posisi 2 · Langkah 4–15 (Anak)"),
                "cue": q("抱嬰 → 受綁平伸十架 → 蹲下起立伸三指 → 雙指升降", "Cradle → bound & cross → rise with 3 fingers → two fingers rise & return", "Bồng trẻ → chịu trói & thập tự → giơ 3 ngón đứng lên → hai ngón nâng hạ", "Menimang → terikat & salib → bangkit 3 jari → dua jari naik turun"),
                "verse_ref": "1 Cor 15:3-4",
                "desc": q("主耶穌降生、受死、埋葬、第三天復活、升天、再來審判。", "Lord Jesus' birth, cross, burial, third-day resurrection, ascension, and return.", "Chúa Giê-xu giáng sinh, chịu chết, chôn, ngày thứ ba sống lại, thăng thiên và tái lâm.", "Tuhan Yesus lahir, disalib, dikubur, bangkit hari ketiga, naik ke surga, dan datang kembali."),
            },
            {
                "step": 4,
                "title": q("位置 3｜第 16 步（聖靈）", "Position 3 · Step 16 (Spirit)", "Vị trí 3 · Bước 16 (Thánh Linh)", "Posisi 3 · Langkah 16 (Roh Kudus)"),
                "cue": q("拍胸＋雙拇指相勾如鴿子降下", "Hand on heart + linked thumbs descending like a dove", "Tay lên ngực + hai ngón cái móc nhau hạ xuống như bồ câu", "Tangan di dada + ibu jari terkait turun bagai merpati"),
                "verse_ref": "Jn 20:31",
                "desc": q("我信聖靈——住在信徒心裡引導更新。", "I believe in the Holy Spirit dwelling within to guide and renew.", "Tôi tin Đức Thánh Linh ngự trong lòng để dẫn dắt và đổi mới.", "Aku percaya kepada Roh Kudus yang tinggal di hati untuk menuntun dan memperbarui."),
            },
            {
                "step": 5,
                "title": q("位置 4｜第 17–19 步（三角中）", "Position 4 · Steps 17–19 (Center)", "Vị trí 4 · Bước 17–19 (Giữa)", "Posisi 4 · Langkah 17–19 (Tengah)"),
                "cue": q("指尖屋頂 → 互扶手肘 → 互勾甩開得自由", "Fingertip roof → link elbows → hooked hands flung open free", "Đầu ngón làm mái nhà → đỡ khuỷu tay → tay móc tung mở tự do", "Atap ujung jari → topang siku → tangan terkait dilepas bebas"),
                "verse_ref": "2 Tim 1:13",
                "desc": q("聖而公之教會、聖徒相通、罪得赦免。", "Holy universal Church, communion of saints, forgiveness of sins.", "Hội Thánh phổ thông thánh khiết, thánh đồ thông công, sự tha tội.", "Gereja yang kudus dan am, persekutuan orang kudus, pengampunan dosa."),
            },
            {
                "step": 6,
                "title": q("位置 5｜第 20–22 步（走出外）", "Position 5 · Steps 20–22 (Step Out)", "Vị trí 5 · Bước 20–22 (Bước ra)", "Posisi 5 · Langkah 20–22 (Keluar)"),
                "cue": q("挺身張手 → 高舉望天 → 雙手合十阿們（可坐著做）", "Rise upright → arms high looking up → folded hands Amen (seated OK)", "Vươn thẳng mở tay → giơ cao ngước nhìn → chắp tay A-men (ngồi làm được)", "Tegak buka tangan → angkat tinggi menengadah → tangan Amin (bisa duduk)"),
                "verse_ref": "Rom 10:10",
                "desc": q("身體復活、永生、阿們——帶著盼望走進日常。", "Resurrection of the body, life everlasting, Amen—sent out in hope.", "Thân thể sống lại, sự sống đời đời, A-men—được sai đi trong hy vọng.", "Kebangkitan tubuh, hidup yang kekal, Amin—diutus dengan pengharapan."),
            },
        ],
        "child": {
            "parent_tip": q(
                "👨‍👩‍👧 爸媽小提醒：今天只要陪孩子學會「拍拍胸口說我信，一根手指神一位」就很棒！彎身蹲下動作請慢慢做注意安全，不要求背完。",
                "👨‍👩‍👧 Parent tip: simply enjoy 'tap your heart for I believe, one finger up for one God' together! Move gently on bending steps and skip any memory pressure.",
                "👨‍👩‍👧 Nhắc phụ huynh: hôm nay chỉ cần cùng bé làm 'vỗ nhẹ ngực nói Tôi tin, một ngón tay chỉ một Đức Chúa Trời' là tuyệt rồi! Làm chậm các động tác cúi người, không ép thuộc lòng.",
                "👨‍👩‍👧 Tips orang tua: hari ini cukup gembira melakukan 'tepuk dada Aku percaya, satu jari Allah yang esa' bersama anak! Lakukan gerakan membungkuk perlahan tanpa paksaan hafal.",
            ),
            "replay_hint": q(
                "想再挑戰一次集星與配對嗎？按下面按鈕就能重新開始！",
                "Want another round of stars and matching? Tap below to play again!",
                "Muốn chơi lại thu thập sao và ghép đôi không? Bấm nút dưới để bắt đầu lại nhé!",
                "Ingin bermain kumpul bintang dan mencocokkan lagi? Tekan tombol di bawah!",
            ),
            "goals": {
                "story": q("🎯 聽彼得勇敢說出心裡所信的：耶穌是基督，是永生神的兒子。", "🎯 Hear Peter bravely confess from his heart: Jesus is the Christ, the Son of the living God.", "🎯 Nghe Phi-e-rơ can đảm xưng nhận từ tấm lòng: Chúa Giê-xu là Đấng Christ, Con Đức Chúa Trời hằng sống.", "🎯 Mendengar Petrus berani mengaku dari hati: Yesus adalah Kristus, Anak Allah yang hidup."),
                "climb": q("🎯 知道說「我信」是真心相信神，不是比賽誰唸最快。", "🎯 Learn that saying 'I believe' means trusting God, not racing to speak fastest.", "🎯 Biết nói 'Tôi tin' là thật lòng tin Chúa, không phải thi ai đọc nhanh nhất.", "🎯 Tahu bahwa berkata 'Aku percaya' berarti sungguh percaya kepada Allah, bukan lomba cepat."),
                "match": q("🎯 把三角位置和我們所信的連起來！", "🎯 Match each floor position with whom and what we believe!", "🎯 Ghép từng vị trí tam giác với điều chúng ta cùng tin!", "🎯 Cocokkan tiap posisi segitiga dengan apa yang kita percayai!"),
            },
            "story_frames": [
                q("1. 耶穌和門徒走在路上，問大家：「別人說我是誰？」門徒說：「有人說是先知！」", "1. Walking along the road, Jesus asked his disciples, 'Who do people say I am?' 'Some say a prophet!' they replied.", "1. Khi cùng đi trên đường, Chúa Giê-xu hỏi môn đồ: 'Người ta nói Ta là ai?' Họ đáp: 'Có người nói là tiên tri!'", "1. Saat berjalan bersama, Yesus bertanya kepada murid-murid, 'Kata orang, siapakah Aku ini?' 'Ada yang bilang nabi!' jawab mereka."),
                q("2. 耶穌看著他們問：「那你們說我是誰？」大家都安靜下來想一想。", "2. Then Jesus looked at them: 'But who do you say I am?' Everyone grew quiet and thought carefully.", "2. Chúa Giê-xu nhìn họ hỏi tiếp: 'Còn các ngươi nói Ta là ai?' Mọi người lặng yên suy nghĩ.", "2. Yesus menatap mereka dan bertanya, 'Lalu menurut kamu, siapakah Aku ini?' Semua terdiam memikirkannya."),
                q("3. 彼得站出來清楚地說：「你是基督，是永生神的兒子！」耶穌好高興！", "3. Peter stepped forward and spoke clearly: 'You are the Christ, the Son of the living God!' Jesus was glad!", "3. Phi-e-rơ bước ra thưa rõ ràng: 'Chúa là Đấng Christ, Con Đức Chúa Trời hằng sống!' Chúa Giê-xu rất vui!", "3. Petrus maju dan berkata jelas, 'Engkau adalah Kristus, Anak Allah yang hidup!' Yesus sangat bersukacita!"),
                q("4. 今天全教會一起唸「使徒信經」，就像一家人手牽手對神說：「我信！」", "4. Today when the church speaks the Apostles' Creed together, it's one big family telling God: 'I believe!'", "4. Hôm nay khi Hội Thánh cùng đọc Bài tín điều, ấy là cả gia đình nắm tay nhau thưa với Chúa: 'Tôi tin!'", "4. Hari ini saat gereja mengucapkan Pengakuan Iman bersama, kita seperti satu keluarga berkata kepada Allah: 'Aku percaya!'"),
            ],
            "activities": [
                q("✋ 第 1 步口訣：「拍拍胸口說我信，一根手指神一位！」", "✋ Step 1 rhyme: 'Tap my heart and say I believe; raise one finger—one true God!'", "✋ Khẩu quyết Bước 1: 'Vỗ nhẹ ngực nói Tôi tin, một ngón tay chỉ một Đức Chúa Trời!'", "✋ Slogan Langkah 1: 'Tepuk dada Aku percaya, satu jari Allah yang esa!'"),
                q("🔺 三角走一圈：三張椅子排三角（1 父→2 耶穌→3 聖靈），走進中間說「我們是一家人」，走出外面合十說「阿們」！", "🔺 Triangle walk: 3 chairs in a triangle (1 Father → 2 Jesus → 3 Holy Spirit), step inside 'We are one family!', step outside palms together 'Amen!'", "🔺 Đi vòng tam giác: xếp 3 ghế (1 Cha → 2 Chúa Giê-xu → 3 Thánh Linh), bước vào giữa 'Chúng ta là một nhà!', bước ra ngoài chắp tay 'A-men!'", "🔺 Jalan segitiga: 3 kursi segitiga (1 Bapa → 2 Yesus → 3 Roh Kudus), masuk tengah 'Kita satu keluarga!', keluar lipat tangan 'Amin!'"),
                q("🔢 數數看「我信」：老師慢唸信經，聽到「我信」就拍一下胸口——一共 8 個！", "🔢 Count 'I believe': listen slowly and tap your heart each time—8 in total!", "🔢 Đếm tiếng 'Tôi tin': nghe đọc chậm, mỗi lần nghe 'Tôi tin' thì vỗ nhẹ ngực—tổng cộng 8 lần!", "🔢 Hitung 'Aku percaya': dengarkan perlahan dan tepuk dada tiap kali terdengar—semuanya 8 kali!"),
            ],
            "climb_qs": [
                {"q": q("1. 說「我信」是跟神說心裡真的相信祂嗎？", "1. Does saying 'I believe' mean telling God we truly trust Him?", "1. Nói 'Tôi tin' có phải là thưa với Chúa rằng lòng mình thật sự tin Ngài không?", "1. Apakah berkata 'Aku percaya' berarti mengatakan kepada Allah bahwa hati kita sungguh percaya kepada-Nya?"), "ans": True},
                {"q": q("2. 今天第一次學，沒背起來也沒關係嗎？", "2. On our very first day, is it totally okay if we haven't memorized it yet?", "2. Hôm nay mới học buổi đầu, chưa thuộc lòng có sao không — vẫn ổn chứ?", "2. Baru belajar hari pertama, apakah tidak apa-apa kalau belum hafal?"), "ans": True},
                {"q": q("3. 一起唸信經是在比賽誰唸得最快最大聲嗎？", "3. When we say the Creed together, is it a race to see who shouts fastest?", "3. Cùng đọc Bài tín điều có phải là thi xem ai đọc nhanh nhất và hét to nhất không?", "3. Saat mengucapkan Pengakuan Iman bersama, apakah itu lomba siapa paling cepat?"), "ans": False},
                {"q": q("4. 聽不懂的詞可以問爸媽和老師嗎？", "4. Can we ask parents or teachers whenever we hear a big word we don't know yet?", "4. Khi gặp từ khó chưa hiểu, chúng mình có được hỏi ba mẹ và thầy cô không?", "4. Kalau ada kata yang belum dimengerti, bolehkah bertanya kepada orang tua atau guru?"), "ans": True},
            ],
            "match_pairs": [
                {"id": "m1", "left": q("拍拍胸口", "Tap my heart", "Đặt tay lên ngực", "Tepuk dada"), "right": q("我真心相信", "I truly believe", "Lòng con thật tin", "Aku sungguh percaya")},
                {"id": "m2", "left": q("一根手指向上", "One finger up", "Một ngón chỉ lên", "Satu jari ke atas"), "right": q("獨一真神", "One true God", "Một Đức Chúa Trời", "Satu Allah yang benar")},
                {"id": "m3", "left": q("走到三角中間", "Step into the center", "Bước vào giữa tam giác", "Masuk tengah segitiga"), "right": q("教會是一家人", "Church is one family", "Hội Thánh là một nhà", "Gereja satu keluarga")},
                {"id": "m4", "left": q("雙手合十阿們", "Folded hands Amen", "Chắp tay A-men", "Lipat tangan Amin"), "right": q("帶著盼望出發", "Sent out with hope", "Mang hy vọng lên đường", "Melangkah dengan harapan")},
            ],
            "action": q(
                "今晚睡前跟爸媽一起做「拍胸＋一指向上」，說：「我信上帝，全能的父，創造天地的主。」",
                "Before bed tonight, do 'hand on heart + one finger up' with Mom or Dad and say: 'I believe in God the Father Almighty, Maker of heaven and earth.'",
                "Tối nay trước khi ngủ, cùng ba mẹ đặt tay lên ngực + giơ một ngón tay và nói: 'Tôi tin Đức Chúa Trời Toàn Năng là Cha, Đấng dựng nên trời đất.'",
                "Malam ini sebelum tidur, lakukan 'tangan di dada + satu jari ke atas' bersama Ayah/Ibu dan ucapkan: 'Aku percaya kepada Allah, Bapa yang Mahakuasa, Khalik langit dan bumi.'",
            ),
            "reassurance": q(
                "💛 慢慢學、慢慢問，天父最喜歡聽你真心的聲音！",
                "💛 Take your time to learn and ask—your heavenly Father loves hearing your honest voice!",
                "💛 Cứ học từ từ và hỏi tự nhiên nhé—Cha trên trời rất yêu tiếng nói chân thật của con!",
                "💛 Belajar dan bertanya pelan-pelan saja—Bapa di surga senang mendengar suaramu yang tulus!",
            ),
        },
        "advance": {
            "context": q(
                "新約早已保留簡短認信：羅 10:9「耶穌是主」（Kyrios Iēsous）、林前 15:3–4「所領受又傳給你們」的死而復活福音骨架、提前 3:16 敬虔奧祕頌歌、猶 3「一次交付聖徒的真道」，以及太 28:19「奉父、子、聖靈的名施洗」。教會史指出使徒信經源於二至四世紀古羅馬洗禮問答（「你信……嗎？」「我信」），至主後第八世紀定型為今日通行的內容；「使徒」指忠於使徒教訓，而非十二使徒各寫一句的傳說。",
                "The New Testament itself preserves early confessions: 'Jesus is Lord' (Kyrios Iēsous, Rom 10:9), the received-and-delivered death-and-resurrection gospel core (1 Cor 15:3–4), the hymn of 1 Tim 3:16, 'the faith once delivered unto the saints' (Jude 3), and the triune baptismal name (Matt 28:19). Historically, the Apostles' Creed grew out of 2nd–4th century Old Roman baptismal questions ('Do you believe...?' 'I believe') and reached its received form around the 8th century; 'Apostles'' signifies fidelity to apostolic teaching rather than the late legend that twelve apostles each wrote a clause.",
                "Chính Tân Ước đã lưu giữ những lời xưng tín ngắn: 'Giê-xu là Chúa' (Kyrios Iēsous, Rô-ma 10:9), cốt lõi Tin Lành chịu chết và sống lại được 'nhận lãnh và truyền lại' (1 Cô 15:3–4), bài ca 1 Ti-mô-thê 3:16, 'đạo đã truyền một lần đủ cả cho các thánh đồ' (Giu-đe 3), và danh Ba Ngôi trong lễ Báp-têm (Ma-thi-ơ 28:19). Lịch sử Hội Thánh ghi nhận Bài tín điều phát triển từ vấn đáp Báp-têm Rô-ma cổ thế kỷ 2–4 và định hình vào khoảng thế kỷ 8; chữ 'Các Sứ Đồ' nghĩa là trung thành với giáo huấn sứ đồ.",
                "Perjanjian Baru sendiri memuat pengakuan iman perdana: 'Yesus adalah Tuhan' (Kyrios Iēsous, Rm 10:9), inti Injil kematian dan kebangkitan yang diterima dan diteruskan (1 Kor 15:3–4), kidung 1 Tim 3:16, iman yang disampaikan sekali untuk selamanya (Yud 3), serta formula baptisan Tritunggal (Mat 28:19). Secara historis Pengakuan Iman Rasuli tumbuh dari tanya-jawab baptisan Roma Kuno abad ke-2 hingga ke-4 dan mapan sekitar abad ke-8; sebutan 'Rasuli' berarti setia pada ajaran para rasul.",
            ),
            "ext_guard": q(
                "外部詞條與信條連結僅供歷史與原文背景參考；各宗派禮儀與洗禮觀點請依所屬教會立場理解。",
                "External lexicon and historic creed links are background reference only; understand liturgical and baptismal practices according to your own church tradition.",
                "Liên kết từ điển và tín điều lịch sử chỉ để tham khảo bối cảnh; thực hành phụng vụ và Báp-têm xin hiểu theo lập trường Hội Thánh mình.",
                "Tautan leksikon dan sejarah kredo hanya untuk latar belakang; pahami praktik liturgi dan baptisan sesuai tradisi gereja Anda.",
            ),
            "word_study": [
                {
                    "term": q("Credo / πιστεύω (pisteuō)｜我信", "Credo / πιστεύω (pisteuō) · I believe", "Credo / πιστεύω (pisteuō) · Tôi tin", "Credo / πιστεύω (pisteuō) · Aku percaya"),
                    "gloss": q("拉丁文 Credo＝我把心安放於；希臘文 pisteuō＝相信、信靠、交託（羅 10:9–10；約 20:31）", "Latin Credo = I set my heart upon; Greek pisteuō = believe, trust, entrust (Rom 10:9–10; Jn 20:31)", "La-tinh Credo = đặt lòng nơi; Hy Lạp pisteuō = tin, tin cậy, phó thác (Rô-ma 10:9–10; Giăng 20:31)", "Latin Credo = menaruh hati pada; Yunani pisteuō = percaya, mengandalkan, menyerahkan diri (Rm 10:9–10; Yoh 20:31)"),
                    "note": q("聖經的「信」不只是贊同命題，更是把生命交託給可信的主。", "Biblical faith is more than mental assent; it entrusts the person to a trustworthy Lord.", "Đức tin Kinh Thánh không chỉ tán thành mệnh đề, mà là giao phó đời sống cho Chúa đáng tin.", "Iman Alkitab bukan sekadar setuju di pikiran, melainkan mempercayakan diri kepada Tuhan yang setia."),
                    "links": [{"href": "https://www.blueletterbible.org/lexicon/g4100/kjv/tr/0-1/", "title": q("BLB｜G4100 pisteuō", "BLB | G4100 pisteuō", "BLB | G4100 pisteuō", "BLB | G4100 pisteuō")}],
                },
                {
                    "term": q("ὑποτύπωσις (hypotypōsis)｜規模／榜樣", "ὑποτύπωσις (hypotypōsis) · pattern / outline", "ὑποτύπωσις (hypotypōsis) · mẫu mực / khung phác", "ὑποτύπωσις (hypotypōsis) · pola / kerangka"),
                    "gloss": q("提後 1:13「純正話語的規模」：畫家或建築師的草圖骨架、標準輪廓", "2 Tim 1:13 'form of sound words': an artist's or builder's guiding outline and standard sketch", "2 Ti 1:13 'mẫu mực của các sự dạy dỗ có ích': bản khung chuẩn giúp giữ đúng đường nét", "2 Tim 1:13 'pokok-pokok ajaran sehat': sketsa kerangka acuan yang menjaga keutuhan ajaran"),
                    "note": q("信經正像這幅骨架圖——用信心和愛心守住福音核心，不走樣。", "The Creed acts like this structural sketch—holding the gospel core steady in faith and love.", "Bài tín điều giống như bộ khung ấy—giữ cốt lõi Tin Lành vững vàng trong đức tin và tình yêu.", "Pengakuan iman bekerja seperti kerangka ini—menjaga inti Injil tetap utuh dalam iman dan kasih."),
                    "links": [{"href": "https://www.blueletterbible.org/lexicon/g5296/kjv/tr/0-1/", "title": q("BLB｜G5296 hypotypōsis", "BLB | G5296 hypotypōsis", "BLB | G5296 hypotypōsis", "BLB | G5296 hypotypōsis")}],
                },
                {
                    "term": q("παραλαμβάνω & παραδίδωμι｜領受又傳給", "παραλαμβάνω & παραδίδωμι · receive & hand on", "παραλαμβάνω & παραδίδωμι · nhận lãnh & truyền lại", "παραλαμβάνω & παραδίδωμι · menerima & meneruskan"),
                    "gloss": q("林前 15:3 保羅忠實領受並傳遞基督死、埋葬、復活的核心福音", "1 Cor 15:3 Paul faithfully receives and hands on the core gospel of Christ's death, burial, and resurrection", "1 Cô 15:3 Phao-lô trung tín nhận lãnh và truyền lại cốt lõi Tin Lành về Đấng Christ chịu chết, chôn và sống lại", "1 Kor 15:3 Paulus dengan setia menerima dan meneruskan inti Injil kematian, penguburan, dan kebangkitan Kristus"),
                    "note": q("認信不是自己發明新信仰，而是加入歷代聖徒忠實傳承的見證。", "Confession never invents a private religion; it joins the faithful witness handed down across generations.", "Xưng tín không tự phát minh niềm tin riêng, mà dự phần vào chứng cớ trung tín truyền qua các thế hệ.", "Mengaku iman bukan menciptakan agama pribadi, melainkan bergabung dalam kesaksian setia lintas generasi."),
                    "links": [{"href": "https://www.blueletterbible.org/lexicon/g3880/kjv/tr/0-1/", "title": q("BLB｜G3880 paralambanō", "BLB | G3880 paralambanō", "BLB | G3880 paralambanō", "BLB | G3880 paralambanō")}],
                },
            ],
            "tensions": [
                {
                    "title": q("① 聖經權威 vs 信經傳統", "1. Biblical Authority vs. Creeds", "1. Thẩm quyền Kinh Thánh vs. Tín điều", "1. Otoritas Alkitab vs. Pengakuan Iman"),
                    "body": q("聖經是「定規一切的準則」，信經是「被聖經定規的準則」。信經有價值，正因它忠實總結聖經；因此 T3 每句都回到經文印證。", "Scripture is the norming norm; the Creed is a normed norm. Its value lies in summarizing Scripture faithfully—so every T3 lesson tests each clause by Scripture.", "Kinh Thánh là chuẩn mực tối hậu quy định mọi sự; tín điều là chuẩn mực chịu Kinh Thánh quy định. Vì thế mỗi bài T3 đều quay về Kinh Thánh.", "Alkitab adalah standar penentu utama; pengakuan iman adalah rangkuman yang diuji oleh Alkitab. Karena itu setiap pelajaran T3 kembali ke ayat Alkitab."),
                },
                {
                    "title": q("② 單數「我信」 vs 群體「我們信」", "2. Personal 'I Believe' vs. Corporate 'We Believe'", "2. Cá nhân 'Tôi tin' vs. Cộng đồng 'Chúng tôi tin'", "2. Pribadi 'Aku Percaya' vs. Jemaat 'Kami Percaya'"),
                    "body": q("使徒信經用「我信」（沒有人能替我交託），尼西亞信經原文用「我們信」（我的信不是孤島，而是融入歷代教會大合唱）。兩面缺一不可。", "The Apostles' Creed says 'I believe' (no one can trust God by proxy); the Nicene Creed says 'We believe' (faith is never a solo island, but joins the historic Church's chorus). Both belong together.", "Bài tín điều các sứ đồ dùng 'Tôi tin' (không ai tin thay tôi được); Tín điều Ni-xê dùng 'Chúng tôi tin' (đức tin không phải ốc đảo cô độc mà hòa vào hợp xướng Hội Thánh). Cả hai đều cần thiết.", "Pengakuan Iman Rasuli memakai 'Aku percaya' (tak seorang pun dapat beriman mewakili aku); Pengakuan Nicea memakai 'Kami percaya' (iman bukan pulau terpencil melainkan paduan suara gereja). Keduanya saling melengkapi."),
                },
                {
                    "title": q("③ 知道、同意 vs 真實信靠", "3. Knowledge & Assent vs. Personal Trust", "3. Biết & Đồng ý vs. Tin cậy phó thác", "3. Pengetahuan & Persetujuan vs. Mempercayakan Diri"),
                    "body": q("神學常分信心三層：知道內容（notitia）、同意為真（assensus）、把自己交託（fiducia）。雅 2:19 提醒只有前兩層還不是得救的信靠。", "Classic theology distinguishes knowing content, agreeing it is true, and personal trust. James 2:19 warns that the first two without entrusting oneself fall short of living faith.", "Thần học phân biệt ba tầng: biết nội dung, đồng ý là thật, và phó thác bản thân. Gia-cơ 2:19 nhắc chỉ có hai tầng đầu mà thiếu lòng tin cậy thì chưa phải đức tin sống.", "Teologi klasik membedakan tiga lapis: tahu isi, setuju itu benar, dan mempercayakan diri. Yakobus 2:19 mengingatkan dua lapis pertama tanpa penyerahan diri bukanlah iman yang hidup."),
                },
            ],
            "god_views": [
                {
                    "w": q("誤解：會背使徒信經、唸得流利，就等於已經有得救的信心。", "Misconception: Reciting the Creed fluently means I automatically possess saving faith.", "Hiểu lầm: Thuộc lòng và đọc trôi chảy Bài tín điều nghĩa là đương nhiên đã có đức tin cứu rỗi.", "Salah paham: Hafal lancar Pengakuan Iman Rasuli otomatis berarti sudah memiliki iman yang menyelamatkan."),
                    "t": q("醫治：信經是指向真神的路標；真信心是藉著聖靈把生命交託給父、子、聖靈（羅 10:10；雅 2:19）。", "Healing: The Creed is a signpost pointing to the living God; true faith entrusts one's life to Father, Son, and Spirit (Rom 10:10; Jas 2:19).", "Chữa lành: Tín điều là biển chỉ đường hướng về Chúa hằng sống; đức tin thật là phó thác đời mình cho Cha, Con và Thánh Linh (Rô-ma 10:10; Gia 2:19).", "Pemulihan: Pengakuan iman adalah penunjuk jalan kepada Allah yang hidup; iman sejati menyerahkan hidup kepada Bapa, Anak, dan Roh Kudus (Rm 10:10; Yak 2:19)."),
                },
                {
                    "w": q("誤解：信心是靠自己苦修參悟、心誠則靈，或是我的功勞換取救恩。", "Misconception: Faith is self-powered enlightenment or a meritorious work that earns salvation.", "Hiểu lầm: Đức tin là tự mình tu dưỡng ngộ đạo, thành tâm thì linh, hoặc là công đức đổi lấy sự cứu rỗi.", "Salah paham: Iman adalah hasil olah batin sendiri atau jasa kebaikan untuk membeli keselamatan."),
                    "t": q("醫治：得救本乎恩、也因著信（弗 2:8–10）——信不是功勞，而是空手領受神啟示與恩典的手。", "Healing: Salvation is by grace through faith (Eph 2:8–10)—faith is never merit, but an open hand receiving God's revelation and gift.", "Chữa lành: Được cứu bởi ân điển, nhờ đức tin (Ê-phê-sô 2:8–10)—đức tin không phải công lao mà là bàn tay mở ra đón nhận ân điển Chúa.", "Pemulihan: Keselamatan karena kasih karunia oleh iman (Ef 2:8–10)—iman bukan jasa, melainkan tangan terbuka menerima pemberian Allah."),
                },
                {
                    "w": q("誤解：只要聖經就夠了，讀信經是多此一舉的人為傳統。", "Misconception: 'No creed but the Bible'—studying historic creeds is useless human tradition.", "Hiểu lầm: Chỉ cần Kinh Thánh là đủ, học tín điều là truyền thống con người dư thừa.", "Salah paham: Cukup Alkitab saja, mempelajari pengakuan iman hanyalah tradisi manusia yang sia-sia."),
                    "t": q("醫治：信經不取代聖經，卻是歷代教會按聖經整理出的「純正話語規模」（提後 1:13），保護初信者不迷路。", "Healing: The Creed never replaces Scripture, yet serves as a Bible-governed 'pattern of sound words' (2 Tim 1:13) keeping believers oriented.", "Chữa lành: Tín điều không thay Kinh Thánh, nhưng là 'mẫu mực lời dạy lành mạnh' (2 Ti 1:13) giúp tín hữu không lạc hướng.", "Pemulihan: Pengakuan iman tidak menggantikan Alkitab, melainkan 'pokok ajaran sehat' (2 Tim 1:13) yang menjaga umat tetap terarah."),
                },
                {
                    "w": q("誤解：對信經某句話有疑問，代表我不夠屬靈、不配來教會。", "Misconception: Having questions about a clause in the Creed means I am unspiritual and don't belong.", "Hiểu lầm: Có thắc mắc về một câu trong tín điều chứng tỏ tôi kém thuộc linh, không xứng đáng đến Hội Thánh.", "Salah paham: Punya pertanyaan tentang kalimat pengakuan iman berarti aku kurang rohani dan tak layak di gereja."),
                    "t": q("醫治：神歡迎誠實的尋求者；把問題寫下來、逐課回到聖經查考，正是健康的門徒成長之路。", "Healing: God welcomes honest seekers; jotting questions down and searching Scripture lesson by lesson is healthy discipleship.", "Chữa lành: Chúa đón nhận người tìm kiếm chân thật; ghi lại câu hỏi để cùng tra xem Kinh Thánh từng bài là bước trưởng thành lành mạnh.", "Pemulihan: Allah menyambut pencari yang jujur; mencatat pertanyaan lalu menggali Alkitab pelajaran demi pelajaran adalah pemuridan yang sehat."),
                },
            ],
            "reflection_qs": [
                q("如果有人說「我只要聖經，不要信經」，你會怎麼溫柔說明信經與聖經的關係？", "If someone says 'I only want the Bible, not creeds,' how would you gently explain how the Creed serves Scripture?", "Nếu ai nói 'Tôi chỉ cần Kinh Thánh, không cần tín điều', bạn sẽ giải thích dịu dàng thế nào về mối liên hệ giữa hai bên?", "Bila seseorang berkata 'Aku hanya butuh Alkitab, bukan kredo,' bagaimana kamu menjelaskan dengan lembut peran pengakuan iman bagi pembacaan Alkitab?"),
                q("八個「我信」當中，今天哪一句最讓你有把握與安慰？哪一句你最想在後面幾課深入查考？", "Among the eight 'I believe' confessions, which one comforts you most today, and which one do you most want to study further?", "Trong tám lời 'Tôi tin', hôm nay câu nào đem lại sự vững tâm nhất cho bạn, và câu nào bạn muốn tra cứu sâu hơn ở các bài tới?", "Di antara delapan 'Aku percaya', kalimat mana yang paling menguatkanmu hari ini, dan mana yang paling ingin kamu gali lebih dalam?"),
                q("「知道、同意、信靠」三層中，你覺得自己目前在哪一層最需要聖靈幫助？", "Across knowing, agreeing, and personally trusting, where do you sense the greatest need for the Holy Spirit's help right now?", "Giữa ba tầng 'biết, đồng ý, tin cậy phó thác', bạn thấy hiện tại mình cần Đức Thánh Linh giúp lớn lên ở tầng nào nhất?", "Di antara tiga lapis 'tahu, setuju, dan mempercayakan diri', di bagian mana kamu paling membutuhkan pertolongan Roh Kudus saat ini?"),
                q("當朋友問「你們基督徒到底信什麼」，試著用父、子、聖靈三段在一分鐘內溫柔說一遍。", "When a friend asks 'What do Christians believe?', try sharing a warm one-minute answer around Father, Son, and Holy Spirit.", "Khi một người bạn hỏi 'Người Cơ Đốc tin gì?', hãy thử chia sẻ ấm áp trong một phút theo ba mạch Cha, Con và Thánh Linh.", "Ketika seorang teman bertanya 'Orang Kristen percaya apa?', cobalah menjawab hangat dalam satu menit melalui tiga bagian: Bapa, Anak, dan Roh Kudus."),
            ],
            "c_radiant_links": [
                {"href": "https://www.crcna.org/welcome/beliefs/creeds/apostles-creed", "title": q("CRCNA｜使徒信經簡介", "CRCNA | Apostles' Creed Overview", "CRCNA | Giới thiệu Bài Tín Điều", "CRCNA | Pengantar Pengakuan Iman Rasuli")},
                {"href": "https://www.blueletterbible.org/kjv/rom/10/9/s_1056009", "title": q("BLB｜羅馬書 10:9–10 原文", "BLB | Romans 10:9–10 Study", "BLB | Nghiên cứu Rô-ma 10:9–10", "BLB | Studi Roma 10:9–10")},
            ],
        },
        "appendix": {
            "child_facilitation": q(
                "兒童帶領心法：先講彼得認信故事（太 16:13–16），再用三張椅子排三角形帶孩子走一圈、聽信經拍胸數出 8 個「我信」。全程像一家人散步認識家譜，零背誦壓力；蹲下動作提醒慢做防跌。",
                "Kids facilitation: tell Peter's confession story first (Matt 16:13–16), set 3 chairs in a triangle to walk through, and tap hearts to count the 8 'I believe' cues. Keep it joyful and family-warm with zero memory testing; guide crouching steps slowly for safety.",
                "Dẫn thiếu nhi: kể chuyện Phi-e-rơ xưng tín trước (Mat 16:13–16), xếp 3 ghế thành tam giác cùng đi một vòng và vỗ nhẹ ngực đếm 8 tiếng 'Tôi tin'. Giữ không khí ấm áp như gia đình, không thi thuộc lòng; nhắc làm chậm các bước cúi thấp.",
                "Fasilitasi anak: ceritakan pengakuan Petrus lebih dulu (Mat 16:13–16), susun 3 kursi segitiga untuk dijelajahi, lalu tepuk dada menghitung 8 'Aku percaya'. Buat suasana hangat tanpa ujian hafalan; pandu gerakan merendah perlahan agar aman.",
            ),
            "schedule": [
                q("① 開場破冰（3 分）：有人問「基督徒信什麼」你會怎麼答？只收集不評分", "1) Warm-up (3 min): How would you answer 'What do Christians believe?' Collect without grading", "1) Mở đầu (3 phút): Nếu ai hỏi 'Cơ Đốc nhân tin gì' bạn đáp sao? Chỉ lắng nghe, không chấm điểm", "1) Pembuka (3 mnt): Bagaimana menjawab 'Orang Kristen percaya apa?' Kumpulkan tanpa menilai"),
                q("② 五位置 22 步全劇跟做（10 分）：排三角慢走一遍，強調只看全貌不用背", "2) 5-Position 22-step walk-through (10 min): slow group demo; emphasize big picture, no memorizing", "2) Đi thử 5 vị trí 22 bước (10 phút): làm mẫu chậm cả lớp; nhấn mạnh nhìn toàn cảnh, chưa cần thuộc", "2) Peragaan 5 posisi 22 langkah (10 mnt): ikuti perlahan bersama; tekankan gambaran utuh tanpa wajib hafal"),
                q("③ 數「我信」互動（3 分）：慢唸信經，聽到「我信」拍胸一次，一起數出 8 個", "3) Count 'I believe' (3 min): read slowly, tap heart at each 'I believe' to count 8", "3) Đếm 'Tôi tin' (3 phút): đọc chậm, nghe 'Tôi tin' đặt tay lên ngực, cùng đếm đủ 8", "3) Hitung 'Aku percaya' (3 mnt): baca perlahan, tepuk dada tiap 'Aku percaya' hingga 8"),
                q("④ 共讀課文重點（8 分）：信經來源與三功用，每人圈出最有感一句", "4) Shared reading (8 min): Creed origins & 3 functions; each circles one resonant line", "4) Đọc chung trọng tâm (8 phút): nguồn gốc & 3 công dụng; mỗi người khoanh một câu chạm lòng", "4) Baca bersama (8 mnt): asal-usul & 3 fungsi; tiap peserta melingkari satu kalimat bermakna"),
                q("⑤ 主日敬拜對照（5 分）：對照本教會週報程序，找出信經真理出現的位置", "5) Sunday worship map (5 min): check your church bulletin to spot Creed truths across worship", "5) Đối chiếu Chúa Nhật (5 phút): xem tờ chương trình Hội Thánh để nhận ra lẽ thật tín điều", "5) Peta ibadah Minggu (5 mnt): lihat warta/tata ibadah gereja untuk mengenali pokok pengakuan iman"),
                q("⑥ 寫小卡＋同唸信經收束（5 分）：寫下一句感受或提問，全班慢唸信經說阿們", "6) Reflection card & closing (5 min): jot one line or question; read the Creed slowly together and say Amen", "6) Ghi thẻ & kết thúc (5 phút): ghi một câu cảm nhận/câu hỏi; cả lớp đọc chậm Bài tín điều và nói A-men", "6) Kartu refleksi & penutup (5 mnt): tulis satu kalimat/pertanyaan; baca Pengakuan Iman perlahan dan ucapkan Amin"),
            ],
            "worship_guide": q(
                "主日對應：宣信（統一認信）。可用本頁「認信路五位置」對照本教會週報；若教會不公開唸信經，引導學員找出當天哪首詩歌或證道講到信經某句，不評論其他教會傳統。",
                "Sunday link: Affirmation of Faith. Pair the 5-position interactive map with your church bulletin; if your church doesn't recite creeds aloud, invite learners to spot which hymn or sermon point echoes a Creed clause—never critique other churches.",
                "Chúa Nhật: Tuyên xưng đức tin. Dùng bản đồ 5 vị trí đối chiếu tờ chương trình Hội Thánh; nếu Hội Thánh không đọc thành tiếng, hướng dẫn học viên nhận ra bài thánh ca hay ý giảng nào nhắc đến tín điều—không bình phẩm Hội Thánh khác.",
                "Ibadah Minggu: Pengakuan Iman. Pasangkan peta 5 posisi dengan tata ibadah gereja Anda; bila gereja tidak membacakannya lisan, ajak peserta menemukan lagu atau khotbah yang menyuarakan pokoknya—jangan mengkritik tradisi gereja lain.",
            ),
            "props": [
                q("三張椅子或地貼（排成三角位置 1–3，中間留 4、外面留 5）", "3 chairs or floor markers (triangle corners 1–3, center 4, outside 5)", "3 chiếc ghế hoặc miếng dán sàn (xếp tam giác 1–3, giữa 4, ngoài 5)", "3 kursi atau penanda lantai (segitiga 1–3, tengah 4, luar 5)"),
                q("八個「我信」字卡＋本教會主日程序單／週報", "Eight 'I believe' cards + your church's Sunday bulletin", "Tám thẻ chữ 'Tôi tin' + tờ chương trình Chúa Nhật Hội Thánh mình", "Delapan kartu 'Aku percaya' + tata ibadah/warta Minggu gereja"),
            ],
            "sticking_points": [
                {
                    "q": q("卡點 A：「22 個動作太多了，我一定記不住！」", "Point A: '22 gestures are way too many—I'll never remember them!'", "Điểm A: '22 động tác nhiều quá, tôi không sao nhớ nổi!'", "Kendala A: '22 gerakan terlalu banyak, aku pasti tidak hafal!'"),
                    "a": q("降壓話術：「今天完全不用記！只要跟著走一次看風景就好。我們有十堂課，每次只練兩三步；動作只是幫忙，不是考試。」", "Gentle reply: 'Zero memorizing today! Just enjoy walking the map once. We have ten lessons taking 2–3 steps at a time; gestures are helpers, never a test.'", "Đáp dịu dàng: 'Hôm nay hoàn toàn không cần nhớ! Chỉ cùng đi ngắm toàn cảnh một lượt thôi. Chúng ta có 10 bài, mỗi bài chỉ tập vài bước; động tác chỉ để giúp, không phải thi.'", "Respons lembut: 'Hari ini sama sekali tidak perlu hafal! Cukup ikuti sekali melihat pemandangannya. Kita punya 10 pelajaran, tiap kali hanya beberapa langkah; gerakan itu alat bantu, bukan ujian.'"),
                },
                {
                    "q": q("卡點 B：「童貞女生子、降在陰間、身體復活……這些我現在還信不來。」", "Point B: 'Virgin birth, descended, bodily resurrection... I struggle to believe those right now.'", "Điểm B: 'Sanh bởi nữ đồng trinh, xuống âm phủ, thân thể sống lại... hiện giờ tôi khó mà tin nổi.'", "Kendala B: 'Lahir dari anak dara, turun ke kerajaan maut, kebangkitan tubuh... aku masih sulit mempercayainya.'"),
                    "a": q("降壓話術：「謝謝你這麼誠實！信經不是逼你今天一秒想通，而是先把教會兩千年所信的地圖攤開。先把問題寫在小卡上，後面每一課都會回到聖經慢慢看。」", "Gentle reply: 'Thank you for your honesty! The Creed doesn't force instant answers today—it lays out the historic map. Jot your question on your card; upcoming lessons will explore each clause in Scripture.'", "Đáp dịu dàng: 'Cảm ơn bạn đã thật lòng! Bài tín điều không ép bạn hiểu hết ngay hôm nay mà mở ra tấm bản đồ hai ngàn năm của Hội Thánh. Hãy ghi câu hỏi vào thẻ, các bài sau sẽ cùng mở Kinh Thánh xem kỹ.'", "Respons lembut: 'Terima kasih atas kejujuranmu! Pengakuan iman tidak memaksamu paham semuanya hari ini, melainkan membentangkan peta iman gereja. Catat pertanyaanmu di kartu; pelajaran berikutnya akan menggalinya dari Alkitab.'"),
                },
                {
                    "q": q("卡點 C：「我們教會主日沒有唸使徒信經，為什麼還要學？」", "Point C: 'Our church doesn't recite the Apostles' Creed on Sunday—why study it?'", "Điểm C: 'Hội Thánh chúng ta không đọc Bài tín điều vào Chúa Nhật, sao lại cần học?'", "Kendala C: 'Gereja kita tidak membacakan Pengakuan Iman Rasuli hari Minggu, mengapa perlu belajar?'"),
                    "a": q("降壓話術：「唸不唸是各教會的敬拜傳統，都很好。學信經就像拿到一張信仰骨架地圖，以後聽道、唱詩、和朋友聊信仰，你都清楚核心在哪裡。」", "Gentle reply: 'Whether recited aloud or not is simply church tradition—both are fine. Learning the Creed hands you a clear faith map for sermons, hymns, and sharing with friends.'", "Đáp dịu dàng: 'Đọc thành tiếng hay không là truyền thống mỗi Hội Thánh, đều tốt cả. Học tín điều giống như cầm tấm bản đồ khung đức tin, giúp bạn nghe giảng, hát thánh ca và chia sẻ rõ ràng hơn.'", "Respons lembut: 'Dibacakan lisan atau tidak adalah tradisi masing-masing gereja, keduanya baik. Mempelajarinya memberi peta kerangka iman saat mendengar khotbah, memuji, dan berbagi dengan teman.'"),
                },
                {
                    "q": q("卡點 D：學員突然分享沉重過往（受虐、成癮或重大失落）。", "Point D: A learner suddenly discloses heavy trauma (abuse, addiction, or deep loss).", "Điểm D: Học viên bất ngờ chia sẻ quá khứ nặng nề (xâm hại, nghiện ngập hoặc mất mát lớn).", "Kendala D: Peserta tiba-tiba membagikan luka berat (kekerasan, kecanduan, atau kehilangan mendalam)."),
                    "a": q("接住話術：「謝謝你願意信任大家說出這麼重的經歷。你今天不用勉強講完細節，神不是要你先整理好自己才接納你；我們先安靜陪伴你，課後再請牧者一起關心。」", "Receive gently: 'Thank you for trusting us with something so heavy. You don't have to explain details today—God welcomes you before everything is sorted out. Let's pause quietly together, and follow up with pastoral care after class.'", "Đón nhận dịu dàng: 'Cảm ơn bạn đã tin tưởng chia sẻ điều nặng nề như vậy. Hôm nay bạn không cần kể hết chi tiết; Chúa đón nhận bạn ngay cả khi lòng còn ngổn ngang. Chúng ta cùng tĩnh lặng bên bạn, và sau buổi học mục sư sẽ cùng chăm sóc thêm.'", "Sambut lembut: 'Terima kasih sudah mempercayai kami dengan pengalaman seberat ini. Kamu tidak perlu menceritakan semua rincian hari ini; Allah menerimamu apa adanya. Mari hening sejenak mendampingimu, dan seusai kelas pelayan pastoral akan mendampingi lebih lanjut.'"),
                },
            ],
            "excuses": [
                {
                    "q": q("1. 「我只要愛耶穌就好，信條教義太冷冰冰了。」", "1. 'Loving Jesus is enough—creeds and doctrine feel cold and dry.'", "1. 'Tôi chỉ cần yêu Chúa Giê-xu thôi, tín điều giáo lý khô khan lắm.'", "1. 'Cukup mengasihi Yesus saja, pengakuan iman terasa kaku dan kering.'"),
                    "a": q("愛一個人就會想真實認識祂是誰、為我們做了什麼；信經正是用信心與愛心守住那位真實的耶穌（提後 1:13）。", "When we love someone, we want to know who He truly is and what He did; the Creed guards the real Jesus in faith and love (2 Tim 1:13).", "Yêu một Đấng thì sẽ muốn biết rõ Ngài thật là ai và đã làm gì; tín điều giúp giữ vững Chúa Giê-xu chân thật trong đức tin và tình yêu (2 Ti 1:13).", "Mengasihi seseorang membuat kita ingin mengenal siapa Dia sebenarnya; pengakuan iman menjaga pengenalan akan Yesus yang sejati di dalam iman dan kasih (2 Tim 1:13)."),
                },
                {
                    "q": q("2. 「我記性不好、年紀大了，動作版跟不上。」", "2. 'My memory is poor and I'm older—I can't keep up with the action steps.'", "2. 'Tôi lớn tuổi hay quên, không theo kịp các bước động tác.'", "2. 'Ingatanku kurang kuat dan usiaku lanjut, sulit mengikuti gerakan.'"),
                    "a": q("動作版原本就是為了幫助大家輕鬆記，坐著只動手、看著字慢慢唸，在神眼中一樣是最美的敬拜。", "The gestures exist to make things gentler, not harder—sitting down, moving your hands lightly, and reading from the page is beautiful worship before God.", "Động tác sinh ra để giúp nhẹ nhàng hơn chứ không làm khó—ngồi tại chỗ cử động tay nhẹ và nhìn chữ đọc chậm vẫn là sự thờ phượng đẹp đẽ trước mặt Chúa.", "Gerakan justru dibuat untuk memudahkan—duduk tenang menggerakkan tangan ringan sambil membaca teks tetaplah ibadah yang indah di hadapan Allah."),
                },
                {
                    "q": q("3. 「等我把信經每一句神學都想通了，我再說『我信』。」", "3. 'I'll wait until I figure out every theological mystery before saying I believe.'", "3. 'Đợi khi nào hiểu thấu mọi mầu nhiệm thần học rồi tôi mới nói Tôi tin.'", "3. 'Tunggu sampai aku memahami semua misteri teologi dulu baru berkata Aku percaya.'"),
                    "a": q("彼得認信時也還沒懂十架全貌（太 16:16）；先從已認識的父與救主開始交託，疑問帶著在課堂裡一起查經成長。", "Even Peter didn't grasp every detail when he first confessed Christ (Matt 16:16); start entrusting what you know today and bring your questions along as we search Scripture.", "Khi Phi-e-rơ xưng tín (Mat 16:16) ông cũng chưa hiểu hết mọi chi tiết; hãy bắt đầu phó thác từ điều đã biết và đem câu hỏi cùng học Kinh Thánh mỗi tuần.", "Petrus pun belum memahami seluruh misteri saat pertama mengaku (Mat 16:16); mulailah mempercayakan apa yang sudah dikenal sambil membawa pertanyaan belajar bersama."),
                },
            ],
            "do_not_use_redbox": q(
                "🛡️ 刻意不採用：① 不把「15–30 分鐘內背完」當課堂目標，不以背誦作為拿講義或信仰身分的門檻；② 不點名或嘲諷其他宗教來凸顯「錯誤的信」；③ 不引用近似形態論（「聖子就是聖父」）的舊稿句；④ 不比較或批評各教會是否公開唸信經。",
                "🛡️ Do Not Use: (1) No 15–30 minute memorization quotas or gating handouts/identity behind memory tests; (2) Do not name or mock other religions to contrast 'false faith'; (3) Never use modalist phrasing ('the Son is the Father'); (4) Never critique churches over whether they recite creeds aloud.",
                "🛡️ Không dùng: (1) Không đặt chỉ tiêu 'thuộc lòng trong 15–30 phút' hay lấy việc thuộc lòng làm điều kiện nhận tài liệu; (2) Không nêu tên hay chế giễu tôn giáo khác; (3) Không dùng câu chữ lẫn lộn Ba Ngôi kiểu hình thái luận ('Chúa Con chính là Chúa Cha'); (4) Không phán xét Hội Thánh khác về việc đọc hay không đọc tín điều.",
                "🛡️ Jangan Gunakan: (1) Tanpa target 'hafal dalam 15–30 menit' atau menjadikannya syarat menerima materi; (2) Jangan menyebut atau mengejek agama lain; (3) Jangan memakai kalimat modalisme ('Anak adalah Bapa'); (4) Jangan mengkritik gereja lain soal membacakan pengakuan iman atau tidak.",
            ),
            **safety_appendix_common(),
        },
    }

    write_pack(UNIT_ID, pack)
    write_reading_i18n(UNIT_ID, _build_reading_i18n(verses), expected_sections=7)


if __name__ == "__main__":
    main()
