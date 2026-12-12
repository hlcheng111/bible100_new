# -*- coding: utf-8 -*-
"""Build T4-T3-L3 study pack + 4-lang full reading i18n (Incarnation to Cross).

Run:
  python scripts/build_t3_l2_study_pack.py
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

UNIT_ID = "T4-T3-L3"
HERO = "assets/t3/T4-T3-L3_hero_notext.webp"
CHILD = "assets/t3/kids/T4-T3-L3_child_story.webp"
KEYS = ("40:1:21", "43:1:14", "50:2:8", "23:53:5")


def _build_reading_i18n(verses: dict) -> dict[str, dict[str, str]]:
    def vt(k: str, f: str) -> str:
        return _html.escape(verses[k][f], quote=False)

    def vr(k: str, lg: str) -> str:
        return _html.escape(verses[k]["ref"][lg], quote=False)

    en_html = f"""<h2>I Believe in Incarnation to Cross of Heaven and Earth / L2 God the Father &middot; Lesson 2 of 10</h2>
<section class="b100r-sec tone-plain"><h3>1. Opening: The First Line of the Creed, Standing at Position 1</h3>
<p>Last lesson we surveyed the whole Road of Confession. Today we step onto <strong>Position 1</strong> of the triangle and practice <strong>Steps 1 to 3</strong> in depth:</p>
<blockquote class="b100r-verse">I believe in Incarnation to Cross of heaven and earth.</blockquote>
<p>This single opening sentence answers humanity&rsquo;s deepest questions: <strong>Is there a God? What is God like? Where did I come from?</strong> As the source curriculum notes, every person longs to know their origin, much like someone searching for their family roots. The first line of the Creed anchors our roots in the Almighty Father who made heaven and earth.</p>
<p>Three key phrases pair with our first three gestures:</p>
<ul>
<li><strong>I believe in God (Step 1)</strong>: tap one hand firmly over your heart (<em>I believe</em>) while raising the other index finger skyward (<em>there is one true God</em>).</li>
<li><strong>The Father Almighty (Step 2)</strong>: hold both fists strong at your waist &mdash; both like a person of mighty strength and like a loving father cradling an infant.</li>
<li><strong>Maker of heaven and earth (Step 3)</strong>: bring both palms together horizontally, then part them upward and downward like God separating light from darkness at creation.</li>
</ul>
<figure class="b100r-fig"><img src="../../images/t4/t3/v3/v3_s009_gestures_1.jpg" alt="Source curriculum: Apostles&rsquo; Creed gestures Steps 1 to 3 &mdash; I believe in God, the Father Almighty, Maker of heaven and earth (v3 slide 9)" loading="lazy"><figcaption>Source curriculum: Gestures Steps 1&ndash;3 &mdash; God, Father Almighty, Maker of heaven and earth (v3 main slide 9)</figcaption></figure>
</section>
<section class="b100r-sec tone-worship"><h3>2. To Confess Is to Worship: Call to Worship &amp; Praise</h3>
<h4>In Sunday Worship</h4>
<p><strong>Call to Worship &amp; Praise to our Creator</strong> &mdash; as the congregation gathers, we say &ldquo;I believe in God&rdquo; before the One who made us. (<strong>Follow your own church&rsquo;s order of service.</strong>)</p>
<p>Sunday worship often opens with a scriptural Call to Worship and songs of adoration, echoing Psalm 95:6 where God&rsquo;s people bow in worship before the LORD our Maker. Because He created and sustains us, we come gladly into His presence:</p>
<ul>
<li><strong>During the Call to Worship</strong>: we do not merely invent our own gathering; our Creator summons us before Him.
<ul><li>I can: say quietly in my heart, &ldquo;I believe in God; here I am.&rdquo;</li></ul></li>
<li><strong>During hymns of praise</strong>: many hymns celebrate God&rsquo;s creation, faithfulness, and almighty power.
<ul><li>I can: notice which line praises God as Creator or Almighty Father.</li></ul></li>
<li><strong>During the Doxology</strong> (where sung): praising Father, Son, and Holy Spirit as the fountain of every blessing.
<ul><li>I can: sing wholeheartedly, remembering every good gift comes from God.</li></ul></li>
</ul>
<p>Congregations open worship in varied ways (a responsive Psalm, silent prayer, or an opening hymn). Follow your own church&rsquo;s liturgy; the heart of Sunday&rsquo;s opening movement is acknowledging our living Maker in reverent praise.</p>
</section>
<section class="b100r-sec tone-word"><h3>3. Scripture &amp; Faith Context: &ldquo;God,&rdquo; &ldquo;Father,&rdquo; &ldquo;Almighty,&rdquo; &ldquo;Maker&rdquo;</h3>
<p><strong>I believe in God</strong>: in Scripture, God reveals Himself as the one living, self-existent LORD (Exodus 3:14, &ldquo;I AM THAT I AM&rdquo;). Israel confessed daily in {vr("5:6:4", "en")}: &ldquo;{vt("5:6:4", "kjv")}&rdquo; Step 1&rsquo;s raised index finger embodies this exact truth. Hebrews 11:6 likewise reminds us that whoever comes to God must believe that He exists and rewards those who diligently seek Him.</p>
<p><strong>The Father Almighty</strong>: the source curriculum unfolds &ldquo;Father&rdquo; in three rich layers:</p>
<ul>
<li><strong>Source of all life</strong>: {vr("45:11:36", "en")} &mdash; &ldquo;{vt("45:11:36", "kjv")}&rdquo;</li>
<li><strong>Attentive provider</strong>: in Matthew 6:26 Jesus points to the birds of the air fed daily by our heavenly Father, assuring us of His tender care.</li>
<li><strong>Intimate relationship</strong>: in Romans 8:15 we receive the Spirit of adoption by whom we cry, &ldquo;Abba, Father,&rdquo; and in {vr("47:6:18", "en")} God promises: &ldquo;{vt("47:6:18", "kjv")}&rdquo;</li>
</ul>
<p>&ldquo;Almighty&rdquo; does not mean arbitrary caprice; Luke 1:37 declares that no word from God shall be void of power, and 2 Timothy 2:13 reminds us God cannot deny Himself. His power always acts in harmony with His holiness, faithfulness, and love. Step 2 unites mighty strength and a father&rsquo;s cradling arms in a single gesture.</p>
<p><strong>Maker of heaven and earth</strong>: {vr("1:1:1", "en")} proclaims, &ldquo;{vt("1:1:1", "kjv")}&rdquo; God created out of nothing by His word (Genesis 1:3; Psalm 33:9; Hebrews 11:3), bringing order out of chaos, and continues to govern and sustain all things as Lord of heaven and earth.</p>
<p>Two vital faith tensions belong together here:</p>
<ol>
<li><strong>Almighty God &amp; Ongoing Suffering</strong>: why pain and injustice remain in a world made by an almighty God cannot be reduced to aglib formula. Yet Scripture assures us God never abandons sufferers &mdash; He is our refuge, strength, and very present help in trouble (Psalm 46:1) and will one day renew all creation (Lesson 9). Never silence someone&rsquo;s grief with a cold &ldquo;God is almighty, so everything happens for a reason.&rdquo;</li>
<li><strong>Creator&rsquo;s Sovereignty &amp; Human Responsibility</strong>: God reigns over all, while humans remain accountable for real choices. Different church traditions explain divine sovereignty and human freedom differently &mdash; learn within your church&rsquo;s teaching while holding fast the practical comfort: God is on the throne so we can rest, and we are responsible so we respond faithfully.</li>
</ol>
<p>(If the word &ldquo;Father&rdquo; stirs painful memories of an earthly parent, remember our T2 Lesson 1 pastoral reminder: our Father in heaven is never a magnified version of a hurtful human father.)</p>
<div class="b100r-asset" role="note"><p class="b100r-asset-k">Visual card placeholder</p><p><strong>Suggested visual:</strong> Three Gestures &times; Three Questions Card &mdash; Step 1 God (Is there a God?), Step 2 Father Almighty (What is God like?), Step 3 Maker (Where did I come from?), each paired with one locked Scripture verse.</p></div>
</section>
<section class="b100r-sec tone-walk"><h3>4. First Steps: One Picture &amp; One Action</h3>
<ul>
<li><strong>One picture</strong>: looking up at the night sky in Psalm 8:3&ndash;4, David marveled that the Maker of moon and stars is mindful of human beings &mdash; and Jesus adds in Matthew 10:30 that even the hairs of your head are numbered.</li>
<li><strong>One daily action</strong>: each day this week, pause for one minute to look at the sky, a tree, or a flower, do Step 3&rsquo;s parting-palms gesture, and pray: &ldquo;Maker of heaven and earth, thank You for creating this world and creating me.&rdquo;</li>
<li><strong>One Sunday action</strong>: during next Sunday&rsquo;s Call to Worship or opening hymn, whisper in your heart, &ldquo;I believe in Incarnation to Cross of heaven and earth,&rdquo; and jot down one lyric celebrating God&rsquo;s creation or faithfulness.</li>
</ul>
</section>
<section class="b100r-sec tone-plain"><h3>5. Source Highlights: God&rsquo;s Attributes, Names &amp; Steps 1&ndash;3</h3>
<p>(Source: <em>Apostles&rsquo; Creed Action Version v3</em> slides 9, 23&ndash;49, 131&ndash;166; reference notes on Steps 1&ndash;3 and the attributes of God.)</p>
<ul>
<li><strong>Who God is</strong> (slide 29): self-existent, omnipresent, omniscient, omnipotent, loving, righteous, holy, faithful, personal Spirit, Creator and Ruler of all, the one triune God.</li>
<li><strong>God&rsquo;s names as self-revelation</strong> (slides 164&ndash;166): <em>Elohim</em> (mighty Creator, as in <em>El Shaddai</em> Genesis 17:1 and <em>El Olam</em> Genesis 21:33); <em>Yahweh / LORD</em> (covenant name of the self-existent One, seen in <em>Jehovah-Jireh</em> the LORD provides in Genesis 22:14, <em>Jehovah-Nissi</em> our banner in Exodus 17:15, and <em>Jehovah-Shalom</em> our peace in Judges 6:24); and <em>Adonai / Lord</em> (rightful Master and Sovereign).</li>
<li><strong>Meaning of Almighty</strong>: human strength is finite and depletes, whereas God Himself is the inexhaustible source of power whose might never diminishes.</li>
<li><strong>Love &amp; Holiness together</strong>: knowing both God&rsquo;s tender love and pure holiness prepares our hearts to see why the Cross in Lesson 3 is so glorious.</li>
</ul>
<h4>Memory Verses (KJV &middot; Locked Canon)</h4>
<blockquote class="b100r-verse">&ldquo;{vt("1:1:1", "kjv")}&rdquo; ({vr("1:1:1", "en")})</blockquote>
<blockquote class="b100r-verse">&ldquo;{vt("5:6:4", "kjv")}&rdquo; ({vr("5:6:4", "en")})</blockquote>
<blockquote class="b100r-verse">&ldquo;{vt("45:11:36", "kjv")}&rdquo; ({vr("45:11:36", "en")})</blockquote>
<blockquote class="b100r-verse">&ldquo;{vt("47:6:18", "kjv")}&rdquo; ({vr("47:6:18", "en")})</blockquote>
</section>
<section class="b100r-sec tone-care"><h3>6. Faith Tensions &amp; Pastoral Care: The Almighty Is Also a Gentle Father</h3>
<ul>
<li><strong>Never use &ldquo;almighty&rdquo; to silence grief</strong>: when someone speaks of bereavement, illness, or disaster, listen patiently first and stand beside them with Psalm 46:1 rather than offering quick explanations.</li>
<li><strong>Care for those wounded by earthly fathers</strong>: if calling God &ldquo;Father&rdquo; feels painful, welcome learners to address Him first as &ldquo;God&rdquo; or &ldquo;Lord&rdquo; while gently discovering His protective heart.</li>
<li><strong>Keep creation from turning into a science debate</strong>: the Creed confesses <em>Who</em> created all things and why every person carries God-given worth; varied Christian views on creation&rsquo;s timeline belong to respectful post-class study rather than arguments in a new-believer group.</li>
<li><strong>Every person is fearfully and wonderfully made</strong>: Psalm 139:14 speaks directly to anyone feeling worthless &mdash; you are intentionally crafted and cherished by God.</li>
<li><strong>Safe response to heavy trauma</strong>: receive disclosures of abuse, addiction, or deep wounds gently without probing in class, and refer afterward through pastoral care; if danger to a minor or self-harm risk surfaces, activate emergency care immediately.</li>
</ul>
</section>"""

    vi_html = f"""<h2>Tôi Tin Đức Chúa Trời Toàn Năng Là Cha, Đấng Dựng Nên Trời Đất / L2 Tin Đức Chúa Cha &middot; Bài 2 / 10</h2>
<section class="b100r-sec tone-plain"><h3>1. Mở đầu: Câu đầu tiên của Bài Tín Điều, đứng tại Vị trí 1</h3>
<p>Bài trước chúng ta đã nhìn toàn cảnh Lộ trình Xưng tín. Hôm nay chúng ta bước đến <strong>Vị trí 1</strong> của tam giác để tập sâu <strong>Bước 1 đến Bước 3</strong>:</p>
<blockquote class="b100r-verse">Tôi tin Đức Chúa Trời Toàn Năng là Cha, Đấng dựng nên trời đất.</blockquote>
<p>Chỉ một câu ngắn nhưng trả lời những câu hỏi căn bản nhất của đời người: <strong>Có Đức Chúa Trời không? Ngài là Đấng thế nào? Tôi từ đâu mà có?</strong> Giáo trình gốc ví như một người luôn khao khát tìm về cội nguồn sinh thành: câu đầu tiên của Bài tín điều cho biết gốc rễ của chúng ta ở nơi Đức Chúa Cha Toàn Năng, Đấng dựng nên trời đất.</p>
<p>Ba cụm từ gắn liền với ba động tác đầu tiên:</p>
<ul>
<li><strong>Tôi tin Đức Chúa Trời (Bước 1)</strong>: một tay đặt vững lên ngực (<em>Tôi tin</em>), ngón trỏ tay kia giơ thẳng lên cao (<em>chỉ có một Đức Chúa Trời duy nhất</em>).</li>
<li><strong>Cha Toàn Năng (Bước 2)</strong>: hai tay nắm vững ngang hông &mdash; vừa như người đầy sức mạnh, vừa như người cha hiền bồng ẵm con thơ.</li>
<li><strong>Đấng dựng nên trời đất (Bước 3)</strong>: hai lòng bàn tay khép ngang nhau rồi tách lên trên và xuống dưới, như thuở ban đầu Đức Chúa Trời phân rẽ sáng và tối.</li>
</ul>
<figure class="b100r-fig"><img src="../../images/t4/t3/v3/v3_s009_gestures_1.jpg" alt="Giáo trình gốc: Động tác Bài Tín Điều bước 1 đến bước 3 &mdash; Tôi tin Đức Chúa Trời, Cha Toàn Năng, Đấng dựng nên trời đất (slide chính v3 số 9)" loading="lazy"><figcaption>Giáo trình gốc: Động tác bước 1&ndash;3 &mdash; Đức Chúa Trời, Cha Toàn Năng, Đấng dựng nên trời đất (slide chính v3 số 9)</figcaption></figure>
</section>
<section class="b100r-sec tone-worship"><h3>2. Xưng tín chính là thờ phượng: Lời kêu gọi thờ phượng &amp; Ca ngợi Đấng Tạo Hóa</h3>
<h4>Trong giờ thờ phượng Chúa Nhật</h4>
<p><strong>Lời kêu gọi thờ phượng &amp; Ca ngợi Đấng Tạo Hóa</strong> &mdash; ngay khi bắt đầu buổi nhóm, Hội chúng thưa &ldquo;Tôi tin Đức Chúa Trời&rdquo; trước Đấng đã dựng nên mình. (<strong>Theo chương trình của Hội Thánh bạn.</strong>)</p>
<p>Đầu giờ nhóm Chúa Nhật thường có Lời kêu gọi thờ phượng và thánh ca tôn vinh, hòa nhịp cùng Thi Thiên 95:6 mời gọi chúng ta quỳ lạy trước mặt Đức Giê-hô-va là Đấng Tạo Hóa:</p>
<ul>
<li><strong>Khi nghe Lời kêu gọi thờ phượng</strong>: không phải tự chúng ta khởi xướng, mà chính Đấng Tạo Hóa gọi chúng ta đến trước mặt Ngài.
<ul><li>Tôi có thể: thầm thưa trong lòng, &ldquo;Con tin Đức Chúa Trời, con có mặt đây.&rdquo;</li></ul></li>
<li><strong>Khi hát thánh ca ngợi khen</strong>: nhiều bài thánh ca ca tụng công trình sáng tạo và quyền năng thành tín của Chúa.
<ul><li>Tôi có thể: để ý câu hát nào đang ngợi khen sự sáng tạo hoặc quyền toàn năng của Ngài.</li></ul></li>
<li><strong>Khi hát Tôn Vinh Ca</strong> (nếu Hội Thánh có hát): dâng lời ngợi khen lên Cha, Con và Thánh Linh là nguồn mọi phước lành.
<ul><li>Tôi có thể: hát hết lòng, nhớ rằng mọi điều tốt lành đều từ Chúa mà đến.</li></ul></li>
</ul>
<p>Cách mở đầu buổi nhóm mỗi Hội Thánh có khác nhau; hãy dự phần theo chương trình Hội Thánh mình với tấm lòng nhìn nhận và kính thờ Đấng Tạo Hóa.</p>
</section>
<section class="b100r-sec tone-word"><h3>3. Kinh Thánh &amp; Bối cảnh đức tin: &ldquo;Đức Chúa Trời,&rdquo; &ldquo;Cha,&rdquo; &ldquo;Toàn Năng,&rdquo; &ldquo;Dựng Nên&rdquo;</h3>
<p><strong>Tôi tin Đức Chúa Trời</strong>: Kinh Thánh bày tỏ Ngài là Đức Chúa Trời hằng sống, Đấng Tự Hữu Hằng Hữu (Xuất Ê-díp-tô Ký 3:14). Dân Y-sơ-ra-ên hằng ngày tuyên đọc trong {vr("5:6:4", "vi")}: &ldquo;{vt("5:6:4", "vi1934")}&rdquo; Ngón trỏ chỉ lên cao ở Bước 1 diễn tả đúng lẽ thật ấy. Hê-bơ-rơ 11:6 cũng nhắc kẻ đến gần Đức Chúa Trời phải tin rằng có Ngài và Ngài thưởng cho kẻ tìm kiếm Ngài.</p>
<p><strong>Cha Toàn Năng</strong>: giáo trình gốc giải thích chữ &ldquo;Cha&rdquo; qua ba tầng ý nghĩa:</p>
<ul>
<li><strong>Nguồn của muôn sự sống</strong>: {vr("45:11:36", "vi")} &mdash; &ldquo;{vt("45:11:36", "vi1934")}&rdquo;</li>
<li><strong>Sự chăm sóc chu đáo</strong>: trong Ma-thi-ơ 6:26 Chúa Giê-xu chỉ chim trời không gieo không gặt mà Cha trên trời vẫn nuôi sống, huống chi con cái Ngài.</li>
<li><strong>Mối tương giao thân mật</strong>: trong Rô-ma 8:15 chúng ta nhận thần của sự làm con nuôi mà kêu &ldquo;A-ba! Cha!&rdquo;, và trong {vr("47:6:18", "vi")} Chúa hứa: &ldquo;{vt("47:6:18", "vi1934")}&rdquo;</li>
</ul>
<p>&ldquo;Toàn Năng&rdquo; không có nghĩa là làm điều tùy tiện trái bản tánh; Lu-ca 1:37 khẳng định không lời nào của Đức Chúa Trời lại không có quyền phép, và 2 Ti-mô-thê 2:13 cho biết Ngài không thể tự chối mình. Quyền năng Chúa luôn đi đôi với sự thánh khiết, thành tín và nhân từ. Bước 2 đặt sức mạnh và vòng tay ôm con của người cha vào chung một động tác.</p>
<p><strong>Đấng dựng nên trời đất</strong>: {vr("1:1:1", "vi")} mở đầu Kinh Thánh: &ldquo;{vt("1:1:1", "vi1934")}&rdquo; Ngài dựng nên muôn vật từ hư không bởi Lời phán (Sáng Thế Ký 1:3; Thi Thiên 33:9; Hê-bơ-rơ 11:3), đem trật tự vào chỗ hỗn độn, và tiếp tục tể trị, gìn giữ muôn vật.</p>
<p>Hai thế quân bình đức tin cần giữ vững:</p>
<ol>
<li><strong>Quyền toàn năng &amp; Hoạn nạn vẫn còn đó</strong>: Kinh Thánh không đưa ra công thức giản đơn giải thích mọi khổ đau, nhưng cam kết Đức Chúa Trời không bỏ rơi người đau khổ &mdash; Ngài là nơi nương náu, sức lực và sự giúp đỡ sẵn có trong cơn gian truân (Thi Thiên 46:1) và sẽ làm mới lại muôn vật (Bài 9). Đừng dùng câu &ldquo;Chúa toàn năng nên ắt có lý do&rdquo; để chặn ngang nước mắt của người đang tổn thương.</li>
<li><strong>Quyền tể trị của Đấng Tạo Hóa &amp; Trách nhiệm con người</strong>: Chúa tể trị muôn sự, đồng thời con người vẫn chịu trách nhiệm về lựa chọn của mình. Các truyền thống Hội Thánh giải thích chi tiết khác nhau &mdash; hãy học theo lập trường Hội Thánh mình và nắm chắc niềm an ủi: Chúa cầm quyền nên lòng được yên, và mình có trách nhiệm nên sống trung tín đáp lời.</li>
</ol>
<p>(Nếu chữ &ldquo;Cha&rdquo; chạm đến vết thương cũ với người cha trần thế, xin nhớ lời nhắc ở T2 Bài 1: Cha trên trời không phải bản phóng đại của người cha làm tổn thương nơi đất.)</p>
<div class="b100r-asset" role="note"><p class="b100r-asset-k">Khung dự trữ thẻ thảo luận</p><p><strong>Gợi ý hình ảnh:</strong> Thẻ Ba động tác &times; Ba câu hỏi &mdash; Bước 1 Đức Chúa Trời (Có Chúa không?), Bước 2 Cha Toàn Năng (Chúa là Đấng thế nào?), Bước 3 Đấng Tạo Hóa (Tôi từ đâu đến?), mỗi ô kèm một câu Kinh Thánh chính thức.</p></div>
</section>
<section class="b100r-sec tone-walk"><h3>4. Tân tín hữu bước đi thế nào? &mdash; 1 Hình ảnh + 1 Hành động sống</h3>
<ul>
<li><strong>1 Hình ảnh</strong>: trong đêm ngước nhìn bầu trời (Thi Thiên 8:3&ndash;4), Đa-vít kinh ngạc vì Đấng dựng nên trăng sao lại đoái nhớ đến con người &mdash; và Chúa Giê-xu nói ngay cả tóc trên đầu bạn cũng đã đếm hết rồi (Ma-thi-ơ 10:30).</li>
<li><strong>1 Hành động trong tuần</strong>: mỗi ngày dành một phút ngắm bầu trời, hàng cây hay bông hoa, làm động tác Bước 3 và thưa: &ldquo;Lạy Đấng dựng nên trời đất, cảm tạ Ngài đã dựng nên muôn vật và dựng nên con.&rdquo;</li>
<li><strong>1 Hành động Chúa Nhật</strong>: trong phần kêu gọi thờ phượng hoặc bài thánh ca đầu tiên Chúa Nhật tới, hãy thầm nguyện câu đầu của Bài tín điều và ghi lại một câu hát ca ngợi sự sáng tạo hay quyền năng Chúa.</li>
</ul>
</section>
<section class="b100r-sec tone-plain"><h3>5. Trọng tâm giáo trình gốc: Mỹ đức Chúa, Danh Chúa &amp; Bước 1&ndash;3</h3>
<p>(Nguồn: <em>Bài Tín Điều Các Sứ Đồ Phiên Bản Động Tác v3</em> slide 9, 23&ndash;49, 131&ndash;166; tài liệu tham khảo Bước 1&ndash;3 và thần học về Đức Chúa Trời.)</p>
<ul>
<li><strong>Đức Chúa Trời chúng ta tin</strong> (slide 29): Tự Hữu Hằng Hữu, vô sở bất tại, vô sở bất tri, vô sở bất năng, yêu thương, công chính, thánh khiết, thành tín, có thân vị, là Thần, Đấng Tạo Hóa và Chúa tể muôn vật, Đức Chúa Trời Ba Ngôi duy nhất.</li>
<li><strong>Danh Chúa là sự tự mặc khải của Ngài</strong> (slide 164&ndash;166): <em>Elohim</em> (Đấng Tạo Hóa quyền năng, như <em>El Shaddai</em> Sáng 17:1, <em>El Olam</em> Sáng 21:33); <em>Giê-hô-va / Yahweh</em> (danh giao ước của Đấng Tự Hữu, như <em>Giê-hô-va Di-rê</em> Chúa sắm sẵn Sáng 22:14, <em>Giê-hô-va Nít-si</em> cờ xí Xuất 17:15, <em>Giê-hô-va Sa-lôm</em> bình an Các Quan Xét 6:24); và <em>Adonai</em> (Chúa và Chủ tể).</li>
<li><strong>Ý nghĩa Toàn Năng</strong>: sức lực con người hữu hạn và hao mòn, còn chính Đức Chúa Trời là nguồn quyền năng không bao giờ vơi cạn.</li>
<li><strong>Tình yêu thương &amp; Sự thánh khiết</strong>: hiểu cả lòng thương xót lẫn sự thánh khiết của Chúa giúp chúng ta thấy vì sao cần thập tự giá ở Bài 3.</li>
</ul>
<h4>Câu gốc ghi nhớ (VI 1934 &middot; Bản dịch chính thức khóa chuẩn)</h4>
<blockquote class="b100r-verse">&ldquo;{vt("1:1:1", "vi1934")}&rdquo; ({vr("1:1:1", "vi")})</blockquote>
<blockquote class="b100r-verse">&ldquo;{vt("5:6:4", "vi1934")}&rdquo; ({vr("5:6:4", "vi")})</blockquote>
<blockquote class="b100r-verse">&ldquo;{vt("45:11:36", "vi1934")}&rdquo; ({vr("45:11:36", "vi")})</blockquote>
<blockquote class="b100r-verse">&ldquo;{vt("47:6:18", "vi1934")}&rdquo; ({vr("47:6:18", "vi")})</blockquote>
</section>
<section class="b100r-sec tone-care"><h3>6. Quân bình đức tin &amp; Nhắc nhở chăn bầy: Đấng Toàn Năng cũng là Người Cha dịu dàng</h3>
<ul>
<li><strong>Không lấy chữ &ldquo;toàn năng&rdquo; chặn ngang nỗi đau</strong>: khi học viên chia sẻ tang chế, bệnh tật hay tai ương, đừng vội giải thích &ldquo;mọi sự đều có lý do&rdquo;; hãy ở bên lắng nghe và cùng đọc Thi Thiên 46:1.</li>
<li><strong>Chăm sóc người mang vết thương về hình ảnh người cha</strong>: nếu ai thấy ngần ngại với chữ &ldquo;Cha,&rdquo; hãy cho phép họ gọi Ngài là &ldquo;Đức Chúa Trời&rdquo; hoặc &ldquo;Chúa&rdquo; trước, từ từ kinh nghiệm vòng tay che chở của Ngài.</li>
<li><strong>Không biến sự sáng tạo thành cuộc tranh cãi khoa học</strong>: trọng tâm của tín điều là <em>Đấng nào</em> dựng nên muôn vật và vì sao mỗi người đều quý giá; cách thức và niên đại sáng tạo có nhiều quan điểm khác nhau, không đem tranh luận trong lớp tân tín hữu.</li>
<li><strong>Mỗi người đều được Chúa dựng nên cách đáng sợ lạ lùng</strong> (Thi Thiên 139:14): lời khích lệ cần thiết cho những ai đang mặc cảm tự ti.</li>
<li><strong>Đón nhận chia sẻ tổn thương nặng</strong>: lắng nghe dịu dàng, không gặng hỏi tại lớp và chuyển tuyến chăm sóc mục vụ sau buổi học; riêng nguy cơ trẻ vị thành niên bị hại hoặc tự hại, phải hỗ trợ khẩn cấp ngay lập tức.</li>
</ul>
</section>"""

    id_html = f"""<h2>Aku Percaya kepada Allah, Bapa yang Mahakuasa, Khalik Langit dan Bumi / L2 Allah Bapa &middot; Pelajaran 2 dari 10</h2>
<section class="b100r-sec tone-plain"><h3>1. Pembuka: Kalimat Pertama Pengakuan Iman, Berdiri di Posisi 1</h3>
<p>Pada pelajaran pertama kita telah melihat keseluruhan Jalan Pengakuan. Hari ini kita melangkah ke <strong>Posisi 1</strong> segitiga untuk melatih <strong>Langkah 1 sampai 3</strong> secara mendalam:</p>
<blockquote class="b100r-verse">Aku percaya kepada Allah, Bapa yang Mahakuasa, Khalik langit dan bumi.</blockquote>
<p>Satu kalimat pembuka ini menjawab pertanyaan paling mendasar manusia: <strong>Adakah Allah? Seperti apakah Dia? Dari mana aku berasal?</strong> Seperti seseorang yang merindukan asal-usul keluarganya, kalimat pertama Pengakuan Iman menegaskan bahwa akar hidup kita berada di dalam Bapa yang Mahakuasa, Pencipta langit dan bumi.</p>
<p>Tiga ungkapan utama berpadu dengan tiga gerakan pertama:</p>
<ul>
<li><strong>Aku percaya kepada Allah (Langkah 1)</strong>: satu tangan menepuk lembut lalu diletakkan di dada (<em>Aku percaya</em>), sementara jari telunjuk tangan lain diangkat ke atas (<em>hanya ada satu Allah yang benar</em>).</li>
<li><strong>Bapa yang Mahakuasa (Langkah 2)</strong>: kedua tangan mengepal tegap di samping pinggang &mdash; seperti pribadi yang kuat sekaligus seperti ayah penuh kasih yang menggendong bayi.</li>
<li><strong>Khalik langit dan bumi (Langkah 3)</strong>: kedua telapak tangan bertemu mendatar lalu berpisah ke atas dan ke bawah, bagaikan Allah memisahkan terang dan gelap pada mulanya.</li>
</ul>
<figure class="b100r-fig"><img src="../../images/t4/t3/v3/v3_s009_gestures_1.jpg" alt="Materi sumber: Gerakan Pengakuan Iman Rasuli langkah 1 sampai 3 &mdash; Aku percaya kepada Allah, Bapa yang Mahakuasa, Khalik langit dan bumi (slide utama v3 nomor 9)" loading="lazy"><figcaption>Materi sumber: Gerakan langkah 1&ndash;3 &mdash; Allah, Bapa yang Mahakuasa, Khalik langit dan bumi (slide utama v3 nomor 9)</figcaption></figure>
</section>
<section class="b100r-sec tone-worship"><h3>2. Mengaku Iman Adalah Menyembah: Panggilan Beribadah &amp; Pujian</h3>
<h4>Dalam Ibadah Minggu</h4>
<p><strong>Panggilan Beribadah &amp; Memuji Sang Pencipta</strong> &mdash; saat ibadah dimulai, jemaat berkata &ldquo;Aku percaya kepada Allah&rdquo; di hadapan Pribadi yang menciptakan kita. (<strong>Ikuti tata ibadah gereja Anda.</strong>)</p>
<p>Permulaan ibadah Minggu sering dibuka dengan Panggilan Beribadah dan nyanyian pujian, selaras dengan Mazmur 95:6 yang mengajak umat sujud menyembah di hadapan TUHAN yang menjadikan kita:</p>
<ul>
<li><strong>Saat Panggilan Beribadah</strong>: bukan kita yang sekadar berinisiatif berkumpul, melainkan Sang Pencipta sendiri memanggil kita menghadap hadirat-Nya.
<ul><li>Aku bisa: berkata tenang di dalam hati, &ldquo;Aku percaya kepada Allah, ini aku datang.&rdquo;</li></ul></li>
<li><strong>Saat menyanyikan pujian</strong>: banyak kidung mengagungkan karya penciptaan dan kemahakuasaan Allah.
<ul><li>Aku bisa: memperhatikan baris syair mana yang memuji penciptaan atau kesetiaan-Nya.</li></ul></li>
<li><strong>Saat menyanyikan Doksologi</strong> (bila ada di gereja Anda): memuliakan Bapa, Anak, dan Roh Kudus sebagai sumber segala berkat.
<ul><li>Aku bisa: bernyanyi dengan tulus sambil mengingat segala kebaikan berasal dari Allah.</li></ul></li>
</ul>
<p>Cara tiap gereja membuka kebaktian berbeda-beda; ikutilah tata ibadah gereja Anda sendiri dengan sikap hati yang mengakui dan menyembah Sang Pencipta.</p>
</section>
<section class="b100r-sec tone-word"><h3>3. Alkitab &amp; Konteks Iman: &ldquo;Allah,&rdquo; &ldquo;Bapa,&rdquo; &ldquo;Mahakuasa,&rdquo; &ldquo;Khalik&rdquo;</h3>
<p><strong>Aku percaya kepada Allah</strong>: Alkitab menyatakan Allah sebagai TUHAN yang hidup dan ada dengan diri-Nya sendiri (Keluaran 3:14). Umat Israel setiap hari mengucapkan pengakuan dalam {vr("5:6:4", "id")}: &ldquo;{vt("5:6:4", "id_ayt")}&rdquo; Telunjuk yang terangkat pada Langkah 1 menggambarkan kebenaran ini. Ibrani 11:6 juga mengingatkan bahwa setiap orang yang datang kepada Allah harus percaya bahwa Dia ada dan memberi upah kepada orang yang sungguh-sungguh mencari-Nya.</p>
<p><strong>Bapa yang Mahakuasa</strong>: materi sumber menguraikan sebutan &ldquo;Bapa&rdquo; dalam tiga makna:</p>
<ul>
<li><strong>Sumber segala kehidupan</strong>: {vr("45:11:36", "id")} &mdash; &ldquo;{vt("45:11:36", "id_ayt")}&rdquo;</li>
<li><strong>Pemeliharaan yang penuh perhatian</strong>: dalam Matius 6:26 Yesus menunjuk burung-burung di udara yang dipelihara Bapa surgawi setiap hari.</li>
<li><strong>Sapaan yang akrab sebagai anak</strong>: dalam Roma 8:15 kita menerima Roh yang menjadikan kita anak sehingga berseru &ldquo;Abba, ya Bapa!&rdquo;, dan dalam {vr("47:6:18", "id")} Tuhan berjanji: &ldquo;{vt("47:6:18", "id_ayt")}&rdquo;</li>
</ul>
<p>&ldquo;Mahakuasa&rdquo; bukan berarti bertindak sewenang-wenang; Lukas 1:37 menegaskan tidak ada yang mustahil bagi firman Allah, dan 2 Timotius 2:13 menyatakan Ia tidak dapat menyangkal diri-Nya. Kuasa-Nya selalu sejalan dengan kekudusan, kesetiaan, dan kasih-Nya. Langkah 2 menyatukan kekuatan besar dan dekapan lembut seorang bapa dalam satu gerakan.</p>
<p><strong>Khalik langit dan bumi</strong>: {vr("1:1:1", "id")} membuka Alkitab: &ldquo;{vt("1:1:1", "id_ayt")}&rdquo; Allah menciptakan dari ketiadaan melalui firman-Nya (Kejadian 1:3; Mazmur 33:9; Ibrani 11:3), mengubah kekacauan menjadi keteraturan, serta terus memerintah dan memelihara semesta.</p>
<p>Dua keseimbangan iman yang perlu dijaga:</p>
<ol>
<li><strong>Kemahakuasaan Allah &amp; Penderitaan yang Masih Ada</strong>: Alkitab tidak memberi rumus dangkal atas penderitaan, tetapi menjamin Allah tidak meninggalkan orang yang terluka &mdash; Dia tempat perlindungan, kekuatan, dan penolong dalam kesesakan sangat terbukti (Mazmur 46:2) serta kelak memperbarui segalanya (Pelajaran 9). Jangan membungkam air mata orang yang berduka dengan kalimat dingin &ldquo;Allah Mahakuasa, pasti ada alasannya.&rdquo;</li>
<li><strong>Kedaulatan Sang Pencipta &amp; Tanggung Jawab Manusia</strong>: Allah memegang kendali atas segala sesuatu, namun manusia tetap bertanggung jawab atas pilihannya. Berbagai tradisi gereja menjelaskannya secara beragam &mdash; pelajarilah sesuai pengajaran gereja Anda sambil memegang penghiburan ini: Allah berdaulat sehingga kita tenang, dan kita bertanggung jawab sehingga kita taat merespons.</li>
</ol>
<p>(Bila kata &ldquo;Bapa&rdquo; menyentuh luka lama dengan ayah kandung di dunia, ingatlah pengingat penggembalaan T2 Pelajaran 1: Bapa surgawi bukanlah perbesaran dari ayah duniawi yang melukai.)</p>
<div class="b100r-asset" role="note"><p class="b100r-asset-k">Ruang kartu visual diskusi</p><p><strong>Saran visual:</strong> Kartu Tiga Gerakan &times; Tiga Pertanyaan &mdash; Langkah 1 Allah (Adakah Allah?), Langkah 2 Bapa Mahakuasa (Seperti apakah Allah?), Langkah 3 Khalik (Dari mana aku berasal?), masing-masing disertai satu ayat Alkitab resmi.</p></div>
</section>
<section class="b100r-sec tone-walk"><h3>4. Langkah Awal: 1 Gambaran + 1 Aksi Hidup</h3>
<ul>
<li><strong>1 Gambaran</strong>: saat Daud menatap langit malam (Mazmur 8:4&ndash;5), ia kagum bahwa Pencipta bulan dan bintang mengingat manusia &mdash; bahkan Yesus berkata rambut kepalamu pun terhitung semuanya (Matius 10:30).</li>
<li><strong>1 Aksi harian</strong>: setiap hari minggu ini, luangkan satu menit memandang langit, pohon, atau bunga, lakukan gerakan Langkah 3, dan ucapkan: &ldquo;Khalik langit dan bumi, terima kasih Engkau menciptakan alam ini dan menciptakan aku.&rdquo;</li>
<li><strong>1 Aksi hari Minggu</strong>: saat Panggilan Beribadah atau lagu pertama Minggu depan, ucapkan kalimat pertama Pengakuan Iman di dalam hati dan catat satu baris pujian tentang penciptaan atau kuasa Allah.</li>
</ul>
</section>
<section class="b100r-sec tone-plain"><h3>5. Sorotan Materi Sumber: Sifat Allah, Nama Allah &amp; Langkah 1&ndash;3</h3>
<p>(Sumber: <em>Pengakuan Iman Rasuli Versi Gerakan v3</em> slide 9, 23&ndash;49, 131&ndash;166; naskah acuan Langkah 1&ndash;3 dan doktrin tentang Allah.)</p>
<ul>
<li><strong>Allah yang dipercayai iman Kristen</strong> (slide 29): ada dengan diri-Nya sendiri, mahahadir, mahatahu, mahakuasa, penuh kasih, adil, kudus, setia, berpribadi, adalah Roh, Pencipta dan Penguasa semesta, satu Allah Tritunggal.</li>
<li><strong>Nama Allah sebagai penyataan diri-Nya</strong> (slide 164&ndash;166): <em>Elohim</em> (Pencipta mulia, seperti <em>El Shaddai</em> Kej 17:1, <em>El Olam</em> Kej 21:33); <em>Yahweh / TUHAN</em> (nama perjanjian, seperti <em>Yehova-Yireh</em> TUHAN menyediakan Kej 22:14, <em>Yehova-Nisi</em> panji kita Kel 17:15, <em>Yehova-Syalom</em> damai sejahtera Hak 6:24); serta <em>Adonai / Tuhan</em> (Penguasa hidup umat-Nya).</li>
<li><strong>Makna Mahakuasa</strong>: kekuatan manusia terbatas dan bisa habis, sedangkan Allah sendiri adalah sumber kuasa yang tak pernah berkurang.</li>
<li><strong>Kasih &amp; Kekudusan</strong>: mengenal kasih sekaligus kekudusan Allah menyiapkan hati kita memahami mengapa salib Kristus di Pelajaran 3 begitu mulia.</li>
</ul>
<h4>Ayat Hafalan (ID AYT &middot; Terjemahan Resmi Terkunci)</h4>
<blockquote class="b100r-verse">&ldquo;{vt("1:1:1", "id_ayt")}&rdquo; ({vr("1:1:1", "id")})</blockquote>
<blockquote class="b100r-verse">&ldquo;{vt("5:6:4", "id_ayt")}&rdquo; ({vr("5:6:4", "id")})</blockquote>
<blockquote class="b100r-verse">&ldquo;{vt("45:11:36", "id_ayt")}&rdquo; ({vr("45:11:36", "id")})</blockquote>
<blockquote class="b100r-verse">&ldquo;{vt("47:6:18", "id_ayt")}&rdquo; ({vr("47:6:18", "id")})</blockquote>
</section>
<section class="b100r-sec tone-care"><h3>6. Keseimbangan Iman &amp; Penggembalaan: Allah yang Mahakuasa Juga Bapa yang Lembut</h3>
<ul>
<li><strong>Jangan memakai kata &ldquo;mahakuasa&rdquo; untuk menutup duka</strong>: ketika peserta bercerita tentang kehilangan, sakit, atau bencana, dampingi dengan empati terlebih dahulu dan baca Mazmur 46 bersama.</li>
<li><strong>Ruang aman bagi yang terluka oleh figur ayah</strong>: bila sebutan &ldquo;Bapa&rdquo; terasa berat, izinkan peserta menyapa-Nya sebagai &ldquo;Allah&rdquo; atau &ldquo;Tuhan&rdquo; sambil perlahan mengenal kasih perlindungan-Nya.</li>
<li><strong>Jangan mengubah penciptaan menjadi debat sains di kelas pemula</strong>: inti pengakuan iman ialah <em>Siapa</em> yang menciptakan dan betapa berharganya setiap manusia; perbedaan pandangan cara serta usia penciptaan dapat dibahas terpisah di luar kelas.</li>
<li><strong>Setiap orang diciptakan secara dahsyat dan ajaib</strong> (Mazmur 139:14): kabar penghiburan bagi peserta yang merasa diri tidak berharga.</li>
<li><strong>Menyambut cerita trauma berat</strong>: sambut lembut tanpa mengorek detail di kelas, lalu rujuk seusai pertemuan; bila menyangkut kekerasan pada anak di bawah umur atau bahaya menyakiti diri, segera aktifkan pertolongan darurat tanpa menunggu selesai kelas.</li>
</ul>
</section>"""

    return {
        "en": {"summary": "Full lesson text (quiet reading)", "meta": "~2100 words · ~10 min", "html": en_html},
        "vi": {"summary": "Bài đọc đầy đủ (đọc tĩnh tâm)", "meta": "~2200 từ · ~10 phút", "html": vi_html},
        "id": {"summary": "Bacaan lengkap pelajaran (baca tenang)", "meta": "~2000 kata · ~10 menit", "html": id_html},
    }


def main() -> None:
    verses = load_canon_verses()
    for k in KEYS:
        if k not in verses:
            raise KeyError(f"Missing verse key in canon: {k}")

    pack = base_pack_shell(
        unit_id=UNIT_ID,
        title=q(
            "我信我主耶穌基督：從降生到十架",
            "I Believe in Incarnation to Cross of Heaven and Earth",
            "Tôi Tin Chúa Giê-xu Christ: Từ Giáng Sinh Đến Thập Tự",
            "Aku Percaya kepada Yesus Kristus: Dari Kelahiran sampai Salib",
        ),
        hero=HERO,
        child=CHILD,
        gallery=["../../images/t4/t3/v3/v3_s009_gestures_1.jpg", "../../images/t4/t3/v3/v3_s010_gestures_2.jpg"],
        scripture_primary=scripture_from_key(verses, "40:1:21"),
        memory_keys=list(KEYS),
        can_do=q(
            "能站在位置 1 做出第 1–3 步手勢，說出「獨一真神、全能慈父、創造與掌管萬有」的核心意義，並在主日宣召與讚美中向創造主獻上敬拜。",
            "Stand at Position 1 to perform Steps 1–3, explain the one true God, Almighty loving Father, and Creator-Sustainer, and respond in Sunday's Call to Worship and praise.",
            "Đứng tại Vị trí 1 làm Bước 1–3, nêu ý nghĩa một Đức Chúa Trời chân thật, Cha Toàn Năng yêu thương, Đấng Tạo Hóa tể trị, và đáp ứng trong phần kêu gọi thờ phượng Chúa Nhật.",
            "Berdiri di Posisi 1 melakukan Langkah 1–3, menjelaskan satu Allah yang benar, Bapa Mahakuasa yang pengasih, serta Pencipta-Pemelihara dalam pujian ibadah Minggu.",
        ),
        hymn_refs=[
            q("《有一位神》", "There Is a God", "Có Một Đức Chúa Trời", "Ada Satu Allah"),
            q("《全能父上帝》", "Almighty Father God", "Đức Chúa Cha Toàn Năng", "Allah Bapa Mahakuasa"),
            q("《天父世界》", "This Is My Father's World", "Thế Giới Của Cha Tôi", "Dunia Bapa"),
        ],
        rag_boundary=q(
            "不用「神全能所以必有原因」堵住受苦者的眼淚；不強迫父愛受傷者立刻喊父；不在初信班爭辯創造年代與演化細節；不嘲諷其他宗教。",
            "Never use God's omnipotence to silence sufferers' tears; never force father-wounded learners; avoid science-timeline debates in new-believer groups; never mock other religions.",
            "Không lấy chữ toàn năng chặn ngang nước mắt người khổ; không ép người tổn thương về cha gọi ngay tiếng Cha; không tranh cãi niên đại khoa học; không chế giễu tôn giáo khác.",
            "Jangan memakai kemahakuasaan Allah membungkam duka; jangan memaksa peserta yang terluka figur ayah; hindari debat usia bumi di kelas pemula; jangan mengejek agama lain.",
        ),
    )

    pack["slides"] = [
        {
            "slide_no": 1,
            "layout": "hero",
            "title": q("位置 1：信經第一句", "Position 1: First Line", "Vị trí 1: Câu đầu tiên", "Posisi 1: Kalimat Pertama"),
            "bullets": {
                "zh-Hant": ["有沒有神？神怎樣？我從哪來？", "我們的根在創造天地的父"],
                "en": ["Is there God? What is He like?", "Our roots rest in our Creator Father"],
                "vi": ["Có Chúa không? Tôi từ đâu đến?", "Cội nguồn ở nơi Cha Tạo Hóa"],
                "id": ["Adakah Allah? Dari mana asalku?", "Akar kita pada Bapa Pencipta"],
            },
            "speaker_note": q("站到三角位置 1，深練第 1–3 步。", "Stand at corner 1; practice Steps 1–3.", "Đứng góc 1; tập kỹ Bước 1–3.", "Berdiri di sudut 1; latih Langkah 1–3."),
        },
        {
            "slide_no": 2,
            "layout": "content",
            "title": q("第 1–3 步手勢", "Steps 1–3 Gestures", "Động tác Bước 1–3", "Gerakan Langkah 1–3"),
            "bullets": {
                "zh-Hant": ["拍胸舉指＝我信獨一上帝", "握拳抱嬰＋分掌＝全能父與創造"],
                "en": ["Heart + finger up = one God", "Cradling fists + parting palms = Father & Maker"],
                "vi": ["Tay ngực + chỉ lên = một Chúa", "Tay ngang hông + tách bàn tay = Cha & Tạo Hóa"],
                "id": ["Dada + telunjuk = satu Allah", "Kepalan menggendong + pisah telapak = Bapa & Khalik"],
            },
            "speaker_note": q("全能與父愛放在同一個手勢。", "Strength and fatherly love share one gesture.", "Sức mạnh và tình cha chung một động tác.", "Kuasa dan kasih bapa menyatu dalam satu gestur."),
        },
        {
            "slide_no": 3,
            "layout": "content",
            "title": q("主日宣召與讚美", "Call to Worship & Praise", "Kêu gọi thờ phượng & Ca ngợi", "Panggilan Ibadah & Pujian"),
            "bullets": {
                "zh-Hant": ["在造我們的耶和華面前敬拜", "留意讚美創造與全能的歌詞"],
                "en": ["Bow before the LORD our Maker", "Spot lyrics praising creation & might"],
                "vi": ["Thờ phượng trước Đấng dựng nên ta", "Để ý lời ca ngợi sự sáng tạo"],
                "id": ["Menyembah di hadapan Sang Pencipta", "Perhatikan syair tentang penciptaan"],
            },
            "speaker_note": q("詩 95:6；依所屬教會程序。", "Ps 95:6; follow church liturgy.", "Thi 95:6; theo chương trình Hội Thánh.", "Mzm 95:6; ikuti tata gereja."),
        },
        {
            "slide_no": 4,
            "layout": "content",
            "title": q("父的三層意義", "Three Meanings of Father", "Ba ý nghĩa của chữ Cha", "Tiga Makna Bapa"),
            "bullets": {
                "zh-Hant": ["生命源頭・貼心看顧・親密阿爸", "從無有中創造並掌管萬有"],
                "en": ["Life's source · daily care · Abba", "Creates from nothing and sustains all"],
                "vi": ["Nguồn sống · chăm sóc · A-ba thân mật", "Dựng nên từ hư không và tể trị"],
                "id": ["Sumber hidup · pemelihara · Abba", "Mencipta dari tiada dan memerintah"],
            },
            "speaker_note": q("創 1:1；申 6:4；羅 11:36。", "Gen 1:1; Deut 6:4; Rom 11:36.", "Sáng 1:1; Phục 6:4; Rô-ma 11:36.", "Kej 1:1; Ul 6:4; Rm 11:36."),
        },
        {
            "slide_no": 5,
            "layout": "content",
            "title": q("全能神也是溫柔的父", "Almighty Yet Gentle Father", "Toàn năng mà dịu dàng", "Mahakuasa Namun Lembut"),
            "bullets": {
                "zh-Hant": ["苦難中神同在作避難所", "每天一分鐘看受造獻感謝"],
                "en": ["Our present refuge in trouble", "One minute daily thanking our Maker"],
                "vi": ["Nơi nương náu sẵn có trong hoạn nạn", "Mỗi ngày một phút tạ ơn Đấng Tạo Hóa"],
                "id": ["Tempat perlindungan di tengah kesesakan", "Satu menit sehari bersyukur pada Pencipta"],
            },
            "speaker_note": q("詩 46:1；詩 139:14。", "Ps 46:1; Ps 139:14.", "Thi 46:1; Thi 139:14.", "Mzm 46:2; Mzm 139:14."),
        },
    ]

    pack["flashcards"] = [
        {
            "id": "t3l3-fc-1",
            "verse_key": "5:6:4",
            "front": q("第 1 步「食指向上」宣告什麼？", "What does Step 1's raised finger confess?", "Ngón trỏ chỉ lên ở Bước 1 xưng nhận gì?", "Apa yang dinyatakan telunjuk ke atas pada Langkah 1?"),
            "back": q("耶和華我們神是獨一的主（申 6:4）——自有永有、有位格的活神。", "The LORD our God is one LORD (Deut 6:4)—the self-existent, personal living God.", "Giê-hô-va Đức Chúa Trời chúng ta là Giê-hô-va có một không hai (Phục 6:4).", "TUHAN, Allah kita, TUHAN itu esa (Ul 6:4)—Allah yang hidup dan berpribadi."),
        },
        {
            "id": "t3l3-fc-2",
            "verse_key": "47:6:18",
            "front": q("第 2 步「全能的父」為什麼既像大力士又像抱嬰孩？", "Why does Step 2 combine strong fists and cradling arms?", "Vì sao Bước 2 vừa như người mạnh mẽ vừa như ôm em bé?", "Mengapa Langkah 2 memadukan kepalan kuat dan gerak menggendong?"),
            "back": q("神的全能總是與祂的慈愛聖潔同行——祂的能力是用來保護並養育兒女（林後 6:18）。", "God's almighty power always acts in holy love—protecting and caring for His children (2 Cor 6:18).", "Quyền toàn năng của Chúa luôn đi đôi với tình cha thánh khiết—để che chở và nuôi nấng con cái (2 Cô 6:18).", "Kemahakuasaan Allah selalu menyatu dengan kasih kudus-Nya—melindungi anak-anak-Nya (2 Kor 6:18)."),
        },
        {
            "id": "t3l3-fc-3",
            "verse_key": "1:1:1",
            "front": q("「創造天地的主」包含哪兩層身分？", "What two roles are in 'Maker of heaven and earth'?", "'Đấng dựng nên trời đất' gồm hai vai trò nào?", "Dua peran apa yang terkandung dalam 'Khalik langit dan bumi'?"),
            "back": q("祂從無有中藉話語創造萬有（創 1:1），也繼續掌管、托住萬有。", "He created all things from nothing by His word (Gen 1:1) and continues to rule and sustain them.", "Ngài dựng nên muôn vật từ hư không bởi Lời phán (Sáng 1:1) và tiếp tục tể trị, gìn giữ muôn vật.", "Ia menciptakan segalanya dari tiada oleh firman-Nya (Kej 1:1) dan terus memerintah semesta."),
        },
        {
            "id": "t3l3-fc-4",
            "verse_key": "45:11:36",
            "front": q("萬有與父神的關係是什麼？", "How do all things relate to God?", "Muôn vật liên hệ với Đức Chúa Trời thế nào?", "Bagaimana hubungan segala sesuatu dengan Allah?"),
            "back": q("因為萬有都是本於他，倚靠他，歸於他。願榮耀歸給他！（羅 11:36）", "For of him, and through him, and to him, are all things: to whom be glory for ever! (Rom 11:36)", "Vì muôn vật đều là từ Ngài, bởi Ngài, và hướng về Ngài. Vinh hiển cho Ngài đời đời! (Rô-ma 11:36)", "Sebab segala sesuatu adalah dari Dia, dan oleh Dia, dan kepada Dia: bagi Dialah kemuliaan! (Rm 11:36)"),
        },
    ]

    pack["quiz"] = [
        {
            "id": "t3l3-q1",
            "verse_key": "5:6:4",
            "question": q("信經第一句「我信上帝」所指向的神是怎樣的一位？", "Who is the God confessed in 'I believe in God'?", "Đức Chúa Trời trong câu 'Tôi tin Đức Chúa Trời' là Đấng thế nào?", "Siapakah Allah yang diakui dalam 'Aku percaya kepada Allah'?"),
            "options": {
                "zh-Hant": [
                    "自有永有、創造並繼續看顧萬有的獨一活神",
                    "造完世界就離開不管的冷漠鐘錶匠",
                    "和自然萬物完全等同、沒有位格的力量",
                    "需要人供奉食物才不缺乏的神明",
                ],
                "en": [
                    "The one self-existent, living God who created and actively cares for all things",
                    "A distant clockmaker who wound up the world and walked away",
                    "An impersonal force identical with nature itself",
                    "A deity dependent on human food offerings to survive",
                ],
                "vi": [
                    "Đức Chúa Trời hằng sống duy nhất, Tự Hữu Hằng Hữu, dựng nên và hằng chăm sóc muôn vật",
                    "Người thợ đồng hồ tạo ra thế giới rồi bỏ mặc",
                    "Một năng lượng vô ngã đồng nhất với thiên nhiên",
                    "Vị thần thiếu thốn cần con người cúng tế mới đủ",
                ],
                "id": [
                    "Satu-satunya Allah yang hidup, ada dengan diri-Nya sendiri, mencipta dan memelihara semesta",
                    "Pembuat jam yang menciptakan dunia lalu pergi tak peduli",
                    "Kekuatan tanpa pribadi yang sama dengan alam itu sendiri",
                    "Dewa yang kekurangan sehingga butuh sesajen manusia",
                ],
            },
            "answer_index": 0,
            "explanation": q("神既超越受造界，又親密臨在看顧（申 6:4；徒 17:24–25）。", "God transcends creation yet stays intimately present and caring (Deut 6:4; Acts 17:24–25).", "Chúa vừa siêu việt trên muôn vật vừa hiện diện chăm sóc (Phục 6:4; Công 17:24–25).", "Allah melampaui ciptaan namun hadir memelihara dengan dekat (Ul 6:4; Kis 17:24–25)."),
        },
        {
            "id": "t3l3-q2",
            "verse_key": "47:6:18",
            "question": q("聖經說神「全能」，正確的理解是什麼？", "What does God's omnipotence rightly mean in Scripture?", "Hiểu đúng chữ 'Toàn Năng' trong Kinh Thánh là gì?", "Apa pemahaman yang benar tentang kemahakuasaan Allah menurut Alkitab?"),
            "options": {
                "zh-Hant": [
                    "神能成就一切合乎祂聖潔、信實與慈愛本性的旨意，且不能背乎自己",
                    "神可以隨意做邪惡或背信的事",
                    "信主的人從此永遠不會遇到任何生病或苦難",
                    "苦難發生時應該對受苦者說「神全能，你不要難過」",
                ],
                "en": [
                    "God accomplishes all His holy, faithful, and loving purposes and cannot deny Himself",
                    "God acts arbitrarily, including doing evil or breaking promises",
                    "Believers are guaranteed never to face illness or hardship",
                    "We should tell grieving people 'God is almighty, so stop crying'",
                ],
                "vi": [
                    "Chúa làm trọn mọi ý chỉ hợp với bản tánh thánh khiết, thành tín, yêu thương và không tự chối mình",
                    "Chúa tùy tiện làm điều ác hoặc thất hứa",
                    "Tin Chúa thì không bao giờ gặp bệnh tật hay hoạn nạn",
                    "Nên bảo người đang khóc rằng 'Chúa toàn năng, đừng buồn nữa'",
                ],
                "id": [
                    "Allah menggenapi segala kehendak-Nya yang kudus, setia, dan penuh kasih serta tak menyangkal diri-Nya",
                    "Allah bertindak sewenang-wenang termasuk berbuat jahat",
                    "Orang percaya dijamin tak pernah sakit atau menderita",
                    "Menegur orang berduka agar berhenti menangis karena Allah Mahakuasa",
                ],
            },
            "answer_index": 0,
            "explanation": q("能力與慈愛同行；苦難中神是隨時的避難所（提後 2:13；詩 46:1）。", "Power and love walk together; in trouble God is our present refuge (2 Tim 2:13; Ps 46:1).", "Quyền năng đi đôi với tình thương; trong hoạn nạn Chúa là nơi nương náu (2 Ti 2:13; Thi 46:1).", "Kuasa berjalan bersama kasih; dalam kesesakan Allah tempat perlindungan kita (2 Tim 2:13; Mzm 46:2)."),
        },
        {
            "id": "t3l3-q3",
            "verse_key": "1:1:1",
            "question": q("初信課堂談「創造天地的主」，最核心要守住什麼？", "When teaching 'Maker of heaven and earth' to new believers, what is the core focus?", "Khi học 'Đấng dựng nên trời đất' ở lớp tân tín hữu, trọng tâm cốt lõi là gì?", "Saat membahas 'Khalik langit dan bumi' di kelas pemula, apa fokus intinya?"),
            "options": {
                "zh-Hant": [
                    "萬有是神從無有中創造並掌管的，每個人都是神親手所造、極其寶貴",
                    "先在小組裡辯論地球年齡和恐龍細節分出勝負",
                    "認為物質世界與身體本身是邪惡的",
                    "覺得神造完世界後就不再關心我的日常小事",
                ],
                "en": [
                    "God created and rules all things from nothing, and every person is wonderfully made and precious",
                    "Debating Earth's exact age and dinosaurs until one side wins",
                    "Treating the physical body and material world as inherently evil",
                    "Assuming God is too busy with galaxies to care about my life",
                ],
                "vi": [
                    "Chúa dựng nên và tể trị muôn vật từ hư không, mỗi người đều được dựng nên quý báu trước mặt Ngài",
                    "Tranh cãi thắng thua về tuổi trái đất và khủng long ngay tại lớp",
                    "Xem thế giới vật chất và thân thể là xấu xa",
                    "Nghĩ Chúa quá bận với vũ trụ nên chẳng quan tâm đời mình",
                ],
                "id": [
                    "Allah mencipta dan memerintah semesta dari tiada, serta setiap pribadi diciptakan sangat berharga",
                    "Berdebat soal usia bumi dan dinosaurus sampai ada yang menang",
                    "Menganggap tubuh jasmani dan alam ini jahat pada dirinya",
                    "Mengira Allah terlalu sibuk mengurus galaksi hingga lupa padaku",
                ],
            },
            "answer_index": 0,
            "explanation": q("創 1:31 神看一切所造的甚好；詩 139:14 我受造奇妙可畏。", "Gen 1:31 God saw all He made was very good; Ps 139:14 fearfully and wonderfully made.", "Sáng 1:31 mọi vật Chúa dựng nên rất tốt lành; Thi 139:14 được dựng nên cách lạ lùng.", "Kej 1:31 segala ciptaan-Nya sungguh amat baik; Mzm 139:14 diciptakan dahsyat dan ajaib."),
        },
        {
            "id": "t3l3-q4",
            "verse_key": "45:11:36",
            "question": q("主日聚會一開始的「宣召與讚美」，和本課有什麼關聯？", "How does Sunday's opening Call to Worship & Praise connect to Lesson 2?", "Phần Kêu gọi thờ phượng & Ca ngợi đầu giờ Chúa Nhật gắn với Bài 2 thế nào?", "Bagaimana Panggilan Beribadah & Pujian pembuka hari Minggu terhubung dengan Pelajaran 2?"),
            "options": {
                "zh-Hant": [
                    "受造的兒女回應創造天地的父，承認生命氣息萬物都本於祂、歸於祂",
                    "只是等遲到的人進場的暖場音樂",
                    "因為神缺少東西，需要我們去供應祂",
                    "只有嗓音好的人才能參與讚美",
                ],
                "en": [
                    "Created children respond to our Maker-Father, confessing that life, breath, and all things come from Him",
                    "Just background music while waiting for latecomers",
                    "Supplying something God lacks and needs from human hands",
                    "Only trained singers can truly worship",
                ],
                "vi": [
                    "Con cái được dựng nên đáp lời Cha Tạo Hóa, nhìn nhận sự sống, hơi thở và muôn vật đều từ Ngài",
                    "Chỉ là nhạc dạo chờ người đi trễ",
                    "Vì Chúa thiếu thốn nên cần tay người phục vụ",
                    "Chỉ người hát hay mới được dự phần ngợi khen",
                ],
                "id": [
                    "Anak-anak ciptaan-Nya merespons Bapa Pencipta, mengakui hidup, napas, dan segalanya berasal dari Dia",
                    "Sekadar musik pengantar menunggu jemaat yang terlambat",
                    "Memberi sesuatu karena Allah kekurangan",
                    "Hanya orang bersuara merdu yang boleh memuji",
                ],
            },
            "answer_index": 0,
            "explanation": q("詩 95:6；羅 11:36——敬拜是受造者向創造主感恩的回應。", "Ps 95:6; Rom 11:36—worship is the creature's grateful response to the Creator.", "Thi 95:6; Rô-ma 11:36—thờ phượng là lời đáp biết ơn dâng lên Đấng Tạo Hóa.", "Mzm 95:6; Rm 11:36—ibadah adalah respons syukur ciptaan kepada Sang Pencipta."),
        },
    ]

    pack["proto_content"] = {
        "nativity_cross": {
            "intro": q(
                "點選三步尋根台：有沒有神？神是怎樣的一位？我從哪裡來？",
                "Tap the three-step roots desk: Is there a God? What is God like? Where did I come from?",
                "Chạm bàn tìm cội nguồn ba bước: Có Chúa không? Chúa là Đấng thế nào? Tôi từ đâu?",
                "Ketuk meja tiga langkah mencari akar: Adakah Allah? Seperti apakah Allah? Dari mana asalku?",
            ),
            "positions": [
                {
                    "id": "believe",
                    "icon": "☝️",
                    "badge": q("第 1 步", "Step 1", "Bước 1", "Langkah 1"),
                    "label": q("我信上帝", "I Believe in God", "Tôi tin Đức Chúa Trời", "Aku Percaya Allah"),
                    "creed": q("我信上帝——耶和華是獨一自有永有的活神。", "I believe in God—the LORD is the one living, self-existent God.", "Tôi tin Đức Chúa Trời—Đức Giê-hô-va là Đấng Tự Hữu Hằng Hữu duy nhất.", "Aku percaya kepada Allah—TUHAN adalah satu-satunya Allah yang hidup."),
                    "steps": q("一手拍胸按住（我信），另一手食指向上（只有一位神）。", "One hand on the heart (I believe); the other index finger up (one God).", "Một tay đặt lên ngực (tôi tin); ngón trỏ kia chỉ lên (chỉ một Chúa).", "Satu tangan di dada (aku percaya); telunjuk lain ke atas (satu Allah)."),
                    "worship": q("宣召時心裡說：我信上帝，我來了。", "At the Call to Worship: I believe in God; here I am.", "Khi kêu gọi thờ phượng: Tôi tin Đức Chúa Trời, con đến.", "Pada panggilan ibadah: Aku percaya kepada Allah, aku datang."),
                    "join": q("問：有沒有神？答案在這位獨一的活神。", "Ask: Is there a God? The answer is this one living God.", "Hỏi: Có Chúa không? Câu trả lời là Đấng sống duy nhất này.", "Tanya: Adakah Allah? Jawabannya adalah satu Allah yang hidup ini."),
                },
                {
                    "id": "father",
                    "icon": "🤲",
                    "badge": q("第 2 步", "Step 2", "Bước 2", "Langkah 2"),
                    "label": q("全能的父", "The Father Almighty", "Cha Toàn Năng", "Bapa yang Mahakuasa"),
                    "creed": q("全能的父——能力與父愛放在同一個手勢裡。", "The Father Almighty—might and fatherly love in one gesture.", "Cha Toàn Năng—quyền năng và tình cha trong cùng một động tác.", "Bapa yang Mahakuasa—kuasa dan kasih bapa dalam satu gerakan."),
                    "steps": q("兩手握拳伸在腰旁，像有力的人，也像抱著嬰孩的慈父。", "Fists at the waist: mighty strength and a father cradling an infant.", "Hai tay nắm ngang hông: vừa mạnh mẽ vừa như bồng con thơ.", "Kepalan di pinggang: kuat sekaligus menggendong bayi."),
                    "worship": q("讚美時留意歌詞裡的「全能」與「父」。", "In praise, notice lyrics of 'Almighty' and 'Father'.", "Khi ca ngợi, để ý lời 'Toàn Năng' và 'Cha'.", "Dalam pujian, perhatikan kata 'Mahakuasa' dan 'Bapa'."),
                    "join": q("問：神是怎樣的一位？全能、信實、聖潔、慈愛的父。", "Ask: What is God like? Almighty, faithful, holy, loving Father.", "Hỏi: Chúa là Đấng thế nào? Cha toàn năng, thành tín, thánh khiết, yêu thương.", "Tanya: Seperti apakah Allah? Bapa yang mahakuasa, setia, kudus, dan mengasihi."),
                },
                {
                    "id": "maker",
                    "icon": "🌌",
                    "badge": q("第 3 步", "Step 3", "Bước 3", "Langkah 3"),
                    "label": q("創造天地的主", "Maker of Heaven and Earth", "Đấng dựng nên trời đất", "Khalik Langit dan Bumi"),
                    "creed": q("創造天地的主——萬有本於他、倚靠他、歸於他。", "Maker of heaven and earth—all things from, through, and to Him.", "Đấng dựng nên trời đất—muôn vật từ Ngài, bởi Ngài, hướng về Ngài.", "Khalik langit dan bumi—segala sesuatu dari, oleh, dan kepada Dia."),
                    "steps": q("兩掌上下相合，再上下分開，像神把光和暗分開。", "Palms together, then part up and down like light from darkness.", "Hai bàn tay úp rồi tách trên dưới như Chúa phân rẽ sáng tối.", "Telapak bertemu lalu berpisah atas-bawah seperti terang dipisah dari gelap."),
                    "worship": q("唱創造與全能的詩歌時，做第 3 步感謝。", "When singing creation praise, do Step 3 in thanks.", "Khi hát ngợi khen sáng tạo, làm Bước 3 tạ ơn.", "Saat menyanyi pujian ciptaan, lakukan Langkah 3 bersyukur."),
                    "join": q("問：我從哪裡來？根在創造天地的父那裡。", "Ask: Where did I come from? Roots rest in the Father who made heaven and earth.", "Hỏi: Tôi từ đâu? Cội nguồn ở Cha dựng nên trời đất.", "Tanya: Dari mana asalku? Akar ada pada Bapa yang menciptakan langit dan bumi."),
                },
            ],
            "care_note": q(
                "💛 苦難仍在時，不用「神全能所以一定有原因」堵住眼淚；祂是患難中隨時的幫助。若「父」觸動舊傷，可先稱祂為神或主。",
                "💛 When suffering remains, do not plug tears with 'God is almighty so there must be a reason'; He is a present help in trouble. If 'Father' wounds, call Him God or Lord first.",
                "💛 Khi hoạn nạn còn đó, đừng lấy 'Chúa toàn năng nên ắt có lý do' chặn nước mắt; Ngài là sự giúp đỡ sẵn có. Nếu chữ Cha chạm vết thương, hãy gọi Ngài là Đức Chúa Trời hoặc Chúa trước.",
                "💛 Saat duka masih ada, jangan menyumbat air mata dengan 'Allah Mahakuasa jadi pasti ada alasan'; Ia pertolongan yang nyata. Jika 'Bapa' menyentuh luka, sapa Dia Allah atau Tuhan dulu.",
            ),
        },
        "hero_lead": q(
            "站在三角位置 1，深練第 1–3 步：「我信上帝，全能的父，創造天地的主」——造星宿的主宰，也是數過你頭髮、把你抱在懷裡的天父。",
            "Stand at Position 1 and practice Steps 1–3: 'I believe in Incarnation to Cross of heaven and earth'—the Maker of stars who numbers your hairs and holds you close.",
            "Đứng tại Vị trí 1 tập sâu Bước 1–3: 'Tôi tin Đức Chúa Trời Toàn Năng là Cha, Đấng dựng nên trời đất'—Đấng dựng nên trăng sao cũng đếm từng sợi tóc và ấp ủ bạn.",
            "Berdiri di Posisi 1 melatih Langkah 1–3: 'Aku percaya kepada Allah, Bapa yang Mahakuasa, Khalik langit dan bumi'—Pencipta bintang yang menghitung rambutmu dan mendekapmu.",
        ),
        "worship_bridge": q(
            "⛪ 主日對應：宣召與讚美——在造我們的耶和華面前屈身敬拜（詩 95:6），承認生命氣息萬物都從父而來。（依所屬教會程序）",
            "⛪ Sunday link: Call to Worship & Praise—bowing before the LORD our Maker (Ps 95:6), confessing that life and breath come from the Father. (Follow your church's order.)",
            "⛪ Chúa Nhật: Kêu gọi thờ phượng & Ca ngợi—cúi thờ trước Đức Giê-hô-va là Đấng dựng nên ta (Thi 95:6), nhận biết hơi thở sự sống từ Cha. (Theo Hội Thánh bạn.)",
            "⛪ Ibadah Minggu: Panggilan Beribadah & Pujian—menyembah TUHAN yang menjadikan kita (Mzm 95:6), mengakui hidup dan napas berasal dari Bapa. (Ikuti tata gereja Anda.)",
        ),
        "take_home": q(
            "我們的根在創造天地的父那裡：全能與父愛放在同一個手勢裡。",
            "Our roots rest in the Father who made heaven and earth: almighty strength and tender care meet in one gesture.",
            "Cội nguồn chúng ta ở nơi Cha dựng nên trời đất: quyền toàn năng và tình cha nằm chung một động tác.",
            "Akar hidup kita ada pada Bapa Pencipta langit dan bumi: kuasa besar dan kasih lembut menyatu dalam satu gerakan.",
        ),
        "micro_theater": q(
            "🏔️ 位置 1 三步曲：① 拍胸＋一指向上（獨一上帝）→ ② 雙拳置腰抱嬰勢（全能慈父）→ ③ 兩掌合起再上下分開（創造天地）。",
            "🏔️ Position 1 Trio: (1) Hand on heart + finger up (one God) → (2) Strong/cradling arms at waist (Almighty Father) → (3) Palms part up & down (Maker of heaven & earth).",
            "🏔️ Ba bước Vị trí 1: ① Tay ngực + ngón trỏ chỉ lên (một Chúa) → ② Hai tay ngang hông ôm con (Cha Toàn Năng) → ③ Hai bàn tay tách trên dưới (dựng nên trời đất).",
            "🏔️ Tiga Langkah Posisi 1: (1) Tangan di dada + telunjuk ke atas (satu Allah) → (2) Kepalan menggendong di pinggang (Bapa Mahakuasa) → (3) Telapak pisah atas bawah (Pencipta).",
        ),
        "one_action": q(
            "這週每天花一分鐘看天空、一棵樹或一朵花，做第 3 步手勢說：「創造天地的主，謝謝你造了這個，也造了我。」",
            "Spend one minute daily looking at the sky, a tree, or a flower, do Step 3, and pray: 'Maker of heaven and earth, thank You for making this and making me.'",
            "Mỗi ngày tuần này dành một phút ngắm bầu trời, cái cây hay bông hoa, làm Bước 3 và thưa: 'Lạy Đấng dựng nên trời đất, cảm ơn Ngài đã dựng nên vật này và dựng nên con.'",
            "Luangkan satu menit tiap hari memandang langit, pohon, atau bunga, lakukan Langkah 3, dan berdoa: 'Khalik langit dan bumi, terima kasih telah menciptakan ini dan menciptakan aku.'",
        ),
        "prayer_std": q(
            "全能的父、創造天地的主，謝謝你藉著話語從無有中造出萬有，也按你的心意造了我。在順境中教我向你獻上讚美；在難處中幫助我信靠你是隨時的避難所，把今天的憂慮安放在你慈愛全能的手中。阿們。",
            "Almighty Father, Maker of heaven and earth, thank You for speaking creation into being and crafting me with care. Teach me to praise You in gladness and trust You as my present refuge in trouble, resting today's worries in Your loving, almighty hands. Amen.",
            "Lạy Cha Toàn Năng, Đấng dựng nên trời đất, cảm tạ Ngài đã phán dựng nên muôn vật từ hư không và dựng nên con cách quý báu. Xin dạy con ngợi khen Chúa khi thuận cảnh và nương náu nơi Ngài giữa gian truân, đặt mọi lo âu hôm nay trong tay toàn năng nhân từ của Cha. A-men.",
            "Bapa yang Mahakuasa, Khalik langit dan bumi, terima kasih telah menciptakan semesta lewat firman-Mu dan membentukku dengan kasih. Ajarlah aku memuji-Mu di waktu senang dan berlindung pada-Mu di tengah kesesakan, menaruh kekuatiran hari ini di tangan-Mu yang kuat dan lembut. Amin.",
        ),
        "prayer_short": q(
            "創造天地的主，謝謝你造了萬物，也看顧我的一生。阿們。",
            "Maker of heaven and earth, thank You for creating all things and caring for my life. Amen.",
            "Lạy Đấng dựng nên trời đất, cảm tạ Ngài đã dựng nên muôn vật và chăm sóc đời con. A-men.",
            "Khalik langit dan bumi, terima kasih telah menciptakan segalanya dan memelihara hidupku. Amin.",
        ),
        "father_triad": {
            "intro": q(
                "點卡翻面：信經第一句三個手勢，回答人生最根本的三個問題＋苦難中的依靠：",
                "Tap to flip: the first line's three gestures answer life's three foundational questions + our refuge in trouble:",
                "Chạm lật thẻ: ba động tác câu đầu trả lời ba câu hỏi nền tảng của đời người + nơi nương náu giữa gian truân:",
                "Ketuk balik kartu: tiga gerakan kalimat pertama menjawab tiga pertanyaan dasar hidup + perlindungan di saat sukar:",
            ),
            "items": [
                {
                    "id": "q1",
                    "front": q("① 我信上帝｜有沒有神？", "1. I Believe in God · Is There a God?", "1. Tôi tin Đức Chúa Trời · Có Chúa không?", "1. Aku Percaya Allah · Adakah Allah?"),
                    "back": q("拍胸＋一指向上：耶和華是自有永有、獨一的活神（申 6:4；出 3:14），不是人想像出來的偶像。", "Hand on heart + finger up: the LORD is the one self-existent living God (Deut 6:4; Exod 3:14), never a human invention.", "Tay ngực + ngón chỉ lên: Đức Giê-hô-va là Đấng Tự Hữu Hằng Hữu duy nhất (Phục 6:4; Xuất 3:14).", "Tangan di dada + telunjuk ke atas: TUHAN adalah satu-satunya Allah yang hidup (Ul 6:4; Kel 3:14)."),
                },
                {
                    "id": "q2",
                    "front": q("② 全能的父｜神是怎樣的一位？", "2. Father Almighty · What Is God Like?", "2. Cha Toàn Năng · Chúa là Đấng thế nào?", "2. Bapa Mahakuasa · Seperti Apakah Allah?"),
                    "back": q("雙拳置腰像勇士也像抱嬰慈父：神「是」永不耗盡的能力，且祂的全能總與聖潔、信實、父愛同行（林後 6:18）。", "Strong yet cradling arms: God's inexhaustible power always works in holiness, faithfulness, and fatherly love (2 Cor 6:18).", "Tay mạnh mẽ mà êm ái ôm con: quyền năng không vơi cạn của Chúa luôn đi cùng sự thánh khiết và tình cha (2 Cô 6:18).", "Lengan kuat namun lembut menggendong: kuasa Allah yang tak terbatas selalu bekerja dalam kasih kebapaan (2 Kor 6:18)."),
                },
                {
                    "id": "q3",
                    "front": q("③ 創造天地的主｜我從哪裡來？", "3. Maker of All · Where Did I Come From?", "3. Đấng Tạo Hóa · Tôi từ đâu mà có?", "3. Khalik Semesta · Dari Mana Asalku?"),
                    "back": q("兩掌合起再上下分開：神藉話語從無有中造出秩序與生命（創 1:1），你受造奇妙可畏，不是偶然的塵埃。", "Palms parting light and dark: God spoke cosmos and life out of nothing (Gen 1:1)—you are wonderfully made, never an accident.", "Hai tay tách sáng tối: Chúa phán dựng nên muôn vật từ hư không (Sáng 1:1)—bạn được dựng nên quý báu, không phải ngẫu nhiên.", "Telapak memisah terang gelap: Allah berfirman mencipta dari tiada (Kej 1:1)—kamu diciptakan mulia, bukan kebetulan."),
                },
                {
                    "id": "q4",
                    "front": q("④ 苦難仍在時｜隨時的避難所", "4. When Suffering Remains · Present Refuge", "4. Khi hoạn nạn còn đó · Nơi nương náu", "4. Saat Duka Masih Ada · Tempat Berlindung"),
                    "back": q("不用公式堵住眼淚；全能的父沒有離開受苦的人——祂是患難中隨時的幫助（詩 46:1），終必更新萬有。", "No cold formulas over tears; the Almighty Father never leaves sufferers—He is our very present help in trouble (Ps 46:1).", "Không dùng công thức lạnh lùng chặn nước mắt; Cha Toàn Năng là sự giúp đỡ sẵn có trong cơn gian truân (Thi 46:1).", "Tanpa rumus dingin atas air mata; Bapa Mahakuasa adalah penolong yang sangat terbukti dalam kesesakan (Mzm 46:2)."),
                },
            ],
        },
        "name_cards": {
            "intro": q(
                "點卡翻面：父的三層意義與聖經中神的自我啟示之名：",
                "Tap to flip: three layers of 'Father' and God's covenant names in Scripture:",
                "Chạm lật thẻ: ba tầng ý nghĩa chữ 'Cha' và các danh tự mặc khải của Chúa trong Kinh Thánh:",
                "Ketuk balik kartu: tiga lapis makna 'Bapa' dan nama-nama penyataan diri Allah di Alkitab:",
            ),
            "items": [
                {
                    "id": "f_src",
                    "front": q("🌱 父＝生命的源頭與歸宿", "🌱 Father = Source & Goal of Life", "🌱 Cha = Nguồn cội & Đích đến", "🌱 Bapa = Sumber & Tujuan Hidup"),
                    "back": q("萬有都是本於他，倚靠他，歸於他（羅 11:36）——尋根的心在祂裡面找到家。", "Of Him, through Him, and to Him are all things (Rom 11:36)—every searching heart finds home in Him.", "Muôn vật đều từ Ngài, bởi Ngài và hướng về Ngài (Rô-ma 11:36)—lòng tìm cội nguồn gặp được mái nhà.", "Segala sesuatu dari Dia, oleh Dia, dan kepada Dia (Rm 11:36)—hati yang mencari akar menemukan rumah."),
                },
                {
                    "id": "f_care",
                    "front": q("🐦 父＝貼心看顧與親密阿爸", "🐦 Father = Daily Care & Intimate Abba", "🐦 Cha = Chăm sóc & Tiếng gọi A-ba", "🐦 Bapa = Pemeliharaan & Sapaan Abba"),
                    "back": q("養活飛鳥的天父數過你的頭髮（太 6:26；10:30），賜下兒子的心呼叫「阿爸！父！」（羅 8:15）。", "The Father who feeds the birds numbers your hairs (Matt 6:26; 10:30) and gives the Spirit to cry 'Abba, Father!' (Rom 8:15).", "Cha nuôi chim trời cũng đếm tóc trên đầu bạn (Mat 6:26; 10:30) và ban Thánh Linh kêu 'A-ba! Cha!' (Rô-ma 8:15).", "Bapa yang memberi makan burung menghitung rambutmu (Mat 6:26; 10:30) dan memberi Roh berseru 'Abba, Bapa!' (Rm 8:15)."),
                },
                {
                    "id": "n_el",
                    "front": q("✨ Elohim & Adonai｜創造與掌權的主", "✨ Elohim & Adonai · Creator & Sovereign", "✨ Elohim & Adonai · Đấng Tạo Hóa & Chủ Tể", "✨ Elohim & Adonai · Pencipta & Penguasa"),
                    "back": q("全能的神 El Shaddai（創 17:1）、永生神 El Olam（創 21:33）、掌管生命主權的主 Adonai。", "Almighty God El Shaddai (Gen 17:1), Everlasting God El Olam (Gen 21:33), and rightful Master Adonai.", "Đức Chúa Trời Toàn Năng El Shaddai (Sáng 17:1), Hằng Sống El Olam (Sáng 21:33), và Chủ Tể Adonai.", "Allah Mahakuasa El Shaddai (Kej 17:1), Allah Kekal El Olam (Kej 21:33), dan Tuhan Penguasa Adonai."),
                },
                {
                    "id": "n_yhwh",
                    "front": q("🕊️ 耶和華（Yahweh）｜立約同在的神", "🕊️ Yahweh / LORD · Covenant Presence", "🕊️ Giê-hô-va · Đấng Giao Ước Hiện Diện", "🕊️ Yahweh / TUHAN · Allah Perjanjian"),
                    "back": q("耶和華以勒（必預備，創 22:14）、耶和華尼西（我旌旗，出 17:15）、耶和華沙龍（賜平安，士 6:24）。", "Jehovah-Jireh (provides, Gen 22:14), Jehovah-Nissi (banner, Exod 17:15), Jehovah-Shalom (peace, Judg 6:24).", "Giê-hô-va Di-rê (sắm sẵn, Sáng 22:14), Nít-si (cờ xí, Xuất 17:15), Sa-lôm (bình an, Quan 6:24).", "Yehova-Yireh (menyediakan, Kej 22:14), Nisi (panji, Kel 17:15), Syalom (damai, Hak 6:24)."),
                },
            ],
            "care_note": q(
                "💛 若「父」這個字觸動你與地上父親的舊傷，請放心先稱祂為「神」或「主」——天父絕不是地上傷害者的放大版。",
                "💛 If 'Father' stirs wounds from an earthly parent, feel free to call Him 'God' or 'Lord' first—He is never a magnified image of a hurtful earthly father.",
                "💛 Nếu chữ 'Cha' chạm đến vết thương với cha trần thế, bạn cứ gọi Ngài là 'Đức Chúa Trời' hoặc 'Chúa' trước—Cha trên trời không bao giờ giống người cha gây tổn thương.",
                "💛 Bila kata 'Bapa' menyentuh luka lama dari ayah duniawi, silakan sapa Dia 'Allah' atau 'Tuhan' dulu—Bapa surgawi bukan cerminan ayah yang melukai.",
            ),
        },
        "confess_card": {
            "storage_key": "b100_t3_l3_note",
            "title": q("🌿 我的受造感恩與交託小卡", "🌿 My Creation Thanks & Trust Card", "🌿 Thẻ Biết Ơn Sáng Tạo & Phó Thác", "🌿 Kartu Syukur Ciptaan & Penyerahan"),
            "prompt": q("寫下今天看到的一樣受造之物，或本週最想倚靠神哪一個屬性／名字（如：必預備、賜平安）：", "Name one created wonder you noticed today, or one attribute/name of God you most need this week (e.g., Provider, Peace):", "Ghi lại một nét đẹp sáng tạo bạn thấy hôm nay, hoặc một mỹ đức/danh Chúa bạn cần nhất tuần này (như Đấng Sắm Sẵn, Bình An):", "Tuliskan satu keindahan ciptaan hari ini, atau satu sifat/nama Allah yang paling kamu perlukan minggu ini (mis. Penyedia, Damai):"),
            "placeholder": q("創造天地的主，謝謝你造了＿＿；這週在＿＿的事上，我倚靠你是賜平安的父。", "Maker of heaven and earth, thank You for creating ___; this week in ___, I trust You as my Father of peace.", "Lạy Đấng dựng nên trời đất, cảm ơn Ngài đã dựng nên ___; tuần này trong việc ___, con nương cậy Cha bình an.", "Khalik langit dan bumi, terima kasih telah menciptakan ___; minggu ini dalam ___, aku mengandalkan-Mu Bapa damai sejahtera."),
            "save_hint": q("只保存在你的本機瀏覽器，不會上傳。", "Saved only in your local browser; never uploaded.", "Chỉ lưu cục bộ trên trình duyệt của bạn.", "Hanya tersimpan lokal di peramban ini."),
            "care_note": q("造星宿的主認識你的名字，也數過你的頭髮（詩 8:3–4；太 10:30）。", "The Maker of the stars knows your name and numbers the hairs of your head (Ps 8:3–4; Matt 10:30).", "Đấng dựng nên các vì sao biết tên bạn và đếm từng sợi tóc bạn (Thi 8:3–4; Mat 10:30).", "Pencipta bintang mengenal namamu dan menghitung rambut kepalamu (Mzm 8:4–5; Mat 10:30)."),
        },
        "action48": {
            "storage_key": "b100_t3_l3_action48",
            "label": q("48 小時行動打卡", "48-hour action check-in", "Đánh dấu hành động 48 giờ", "Centang aksi 48 jam"),
            "done": q("已完成：看天空／花木一分鐘＋做第 3 步手勢向創造主獻上感謝！", "Done: paused one minute outdoors + did Step 3 to thank our Maker!", "Đã xong: ngắm trời/cây hoa một phút + làm Bước 3 tạ ơn Đấng Tạo Hóa!", "Selesai: memandang langit/alam satu menit + melakukan Langkah 3 bersyukur pada Pencipta!"),
            "todo": q("尚未打卡——出門看天空或花草一分鐘、做一次第 3 步感謝即可打卡", "Not yet—look at the sky or a plant for one minute and thank your Maker with Step 3", "Chưa—hãy ngắm bầu trời hay cây cỏ một phút và làm Bước 3 cảm tạ Chúa", "Belum—pandanglah langit atau tanaman satu menit sambil bersyukur dengan Langkah 3"),
        },
        "highlight_cards": [
            {
                "title": q("獨一自有永有", "One Living LORD", "Đấng Tự Hữu Duy Nhất", "Satu TUHAN yang Hidup"),
                "body": q("神不是自然界本身，也不是造完就離開；祂超乎萬有又親密同在。", "Neither nature itself nor an absent clockmaker—God transcends all and stays near.", "Không phải thiên nhiên vô ngã hay Đấng bỏ mặc—Chúa siêu việt mà gần gũi.", "Bukan alam itu sendiri atau Pencipta yang pergi—Allah melampaui semua namun dekat."),
            },
            {
                "title": q("全能與父愛合一", "Might & Fatherly Love", "Toàn năng & Tình cha", "Kuasa & Kasih Bapa"),
                "body": q("第 2 步雙拳像勇士也像抱嬰孩：神的能力永不耗盡，專為成全慈愛與信實。", "Step 2 unites strength and a cradling embrace: infinite power serving holy love.", "Bước 2 kết hợp sức mạnh và vòng tay ôm con: quyền năng phục vụ tình yêu thánh.", "Langkah 2 menyatukan kekuatan dan dekapan: kuasa tak terbatas bagi kasih yang setia."),
            },
            {
                "title": q("受造奇妙可畏", "Wonderfully Made", "Được dựng nên lạ lùng", "Diciptakan Ajaib"),
                "body": q("萬有本於祂、倚靠祂、歸於祂（羅 11:36）；每一條生命在神眼中都尊貴。", "All things are from, through, and to Him (Rom 11:36); every person is precious to God.", "Muôn vật từ Ngài, bởi Ngài, hướng về Ngài (Rô-ma 11:36); mỗi đời người đều quý giá.", "Segalanya dari, oleh, dan kepada Dia (Rm 11:36); setiap jiwa berharga di mata-Nya."),
            },
        ],
        "gestures": [
            {
                "step": 1,
                "title": q("第 1 步｜我信上帝", "Step 1 · I Believe in God", "Bước 1 · Tôi tin Đức Chúa Trời", "Langkah 1 · Aku Percaya Allah"),
                "cue": q("一手拍胸按心＋另一手食指高舉向上", "One hand tapped over heart + other index finger raised high", "Một tay đặt lên ngực + ngón trỏ tay kia giơ thẳng lên", "Satu tangan di dada + telunjuk tangan lain diangkat tinggi"),
                "verse_ref": "Deut 6:4",
                "desc": q("心裡真誠信靠，承認耶和華我們神是獨一的主。", "Heartfelt trust confessing that the LORD our God is one LORD.", "Lòng chân thành tin cậy, xưng nhận Đức Giê-hô-va là Chúa duy nhất.", "Kepercayaan tulus mengakui TUHAN Allah kita adalah esa."),
            },
            {
                "step": 2,
                "title": q("第 2 步｜全能的父", "Step 2 · The Father Almighty", "Bước 2 · Cha Toàn Năng", "Langkah 2 · Bapa yang Mahakuasa"),
                "cue": q("兩手握拳伸在腰旁（如勇士出力、又如慈父抱嬰）", "Both fists poised at waist (mighty strength + cradling an infant)", "Hai tay nắm vững ngang hông (vừa mạnh mẽ vừa như bồng con)", "Kedua tangan mengepal di pinggang (kuat sekaligus menggendong bayi)"),
                "verse_ref": "2 Cor 6:18",
                "desc": q("神有無窮大能，又是養育保護兒女的天父。", "God holds inexhaustible power and tenderly protects His children.", "Chúa có quyền năng vô hạn và dịu dàng che chở con cái Ngài.", "Allah memiliki kuasa tak terbatas sekaligus melindungi anak-anak-Nya."),
            },
            {
                "step": 3,
                "title": q("第 3 步｜創造天地的主", "Step 3 · Maker of Heaven and Earth", "Bước 3 · Đấng dựng nên trời đất", "Langkah 3 · Khalik Langit dan Bumi"),
                "cue": q("兩掌上下相合，再一上一下分開", "Palms together horizontally, then parting upward and downward", "Hai bàn tay úp mở ngang nhau rồi tách lên trên và xuống dưới", "Kedua telapak bertemu mendatar lalu berpisah ke atas dan ke bawah"),
                "verse_ref": "Gen 1:1",
                "desc": q("神說有就有，分開光暗，從無有中創造並掌管天地。", "God spoke light from darkness, creating from nothing and ruling heaven and earth.", "Chúa phán phân rẽ sáng tối, dựng nên từ hư không và tể trị trời đất.", "Allah berfirman memisahkan terang gelap, mencipta dari tiada dan memerintah."),
            },
        ],
        "child": {
            "parent_tip": q(
                "👨‍👩‍👧 爸媽小提醒：帶孩子觀察天空、花草與小鳥，強調「你是神特別造的寶貝」；若孩子問恐龍或地球年齡，溫柔說「我們一起查資料，最重要的是世界和我們都是天父愛裡造的」。",
                "👨‍👩‍👧 Parent tip: look at sky, flowers, and birds together, affirming 'You are God's treasured creation!' If kids ask about dinosaurs or Earth's age, explore gently without turning faith into an exam.",
                "👨‍👩‍👧 Nhắc phụ huynh: cùng bé ngắm bầu trời, hoa cỏ và chim nhỏ, khẳng định 'Con là bảo bối Chúa dựng nên!' Nếu bé hỏi về khủng long hay tuổi trái đất, hãy cùng tìm hiểu nhẹ nhàng.",
                "👨‍👩‍👧 Tips orang tua: ajak anak mengamati langit, bunga, dan burung sambil menegaskan 'Kamu ciptaan Tuhan yang berharga!' Bila anak bertanya soal dinosaurus, tanggapi hangat penuh kasih.",
            ),
            "replay_hint": q("想再玩一次創造集星與配對嗎？按一鍵就能重來！", "Play creation stars and matching again anytime!", "Chơi lại thu thập sao và ghép đôi sáng tạo nhé!", "Mainkan lagi bintang dan mencocokkan penciptaan!"),
            "goals": {
                "story": q("🎯 聽神一說話，光、天空、大海、花鳥和我們就出現了！", "🎯 Hear how God spoke—and light, sky, sea, birds, and people appeared!", "🎯 Nghe Chúa phán một lời—ánh sáng, bầu trời, biển, chim muông và con người xuất hiện!", "🎯 Mendengar Allah berfirman—terang, langit, laut, burung, dan manusia tercipta!"),
                "climb": q("🎯 知道天父連小鳥都養活，更愛祂親手造的我們。", "🎯 Know our Father feeds the little birds and loves us even more.", "🎯 Biết Cha trên trời nuôi chim nhỏ và càng yêu thương chúng mình hơn.", "🎯 Tahu Bapa memelihara burung kecil dan terlebih lagi mengasihi kita."),
                "match": q("🎯 把第 1–3 步手勢和天父的創造連起來！", "🎯 Match Steps 1–3 gestures with our Creator Father!", "🎯 Ghép động tác Bước 1–3 với Cha Tạo Hóa!", "🎯 Cocokkan gerakan Langkah 1–3 dengan Bapa Pencipta!"),
            },
            "story_frames": [
                q("1. 起初黑漆漆一片，神說：「要有光！」哇——明亮的光就出現了，有了白天和晚上！", "1. Long ago in total darkness, God said, 'Let there be light!' Bright light shone—day and night began!", "1. Ban đầu tối tăm mịt mù, Chúa phán: 'Phải có sự sáng!' Ánh sáng bừng lên—có ngày và đêm!", "1. Pada mulanya gelap gulita, Allah berfirman, 'Jadilah terang!' Terang bersinar—ada siang dan malam!"),
                q("2. 神繼續說話：藍藍的天空、大海、綠樹、香香的花，還有太陽月亮星星都掛好了！", "2. God kept speaking: blue sky, deep seas, green trees, sweet flowers, sun, moon, and twinkling stars!", "2. Chúa phán tiếp: bầu trời xanh, biển rộng, cây hoa thơm ngát, cùng mặt trời, mặt trăng và sao lấp lánh!", "2. Allah terus berfirman: langit biru, lautan, pohon hijau, bunga harum, matahari, bulan, dan bintang!"),
                q("3. 魚在水裡游、小鳥在天上飛、動物跑跳；最後神照自己的形像造了人，說：「甚好！」", "3. Fish swam, birds flew, animals leaped; finally God made people in His image and said, 'Very good!'", "3. Cá bơi, chim bay, muông thú chạy nhảy; cuối cùng Chúa dựng nên loài người theo ảnh tượng Ngài và phán: 'Rất tốt lành!'", "3. Ikan berenang, burung terbang; akhirnya Allah menciptakan manusia menurut gambar-Nya dan berkata, 'Sungguh amat baik!'"),
                q("4. 耶穌說天父連不種田的小鳥都餵飽，我們是天父最珍貴的孩子，祂一定看顧我們！", "4. Jesus said our Father feeds even little birds that don't farm—and we are His precious children!", "4. Chúa Giê-xu dạy Cha trên trời còn nuôi chim nhỏ chẳng gieo gặt—huống chi chúng mình là con yêu quý của Cha!", "4. Yesus berkata Bapa memberi makan burung kecil—apalagi kita anak-anak yang sangat dikasihi-Nya!"),
            ],
            "activities": [
                q("✋ 口訣跟做：「拍胸指天信上帝，握拳像爸好有力，兩手分開造天地！」", "✋ Action rhyme: 'Tap heart, point high—one true God; strong cradling arms—Father Almighty; part my palms—Maker of sky and earth!'", "✋ Khẩu quyết: 'Vỗ ngực chỉ cao tin một Chúa, tay ôm mạnh mẽ Cha Toàn Năng, hai tay tách mở dựng trời đất!'", "✋ Slogan gerakan: 'Tepuk dada tunjuk atas satu Allah, lengan kuat Bapa Mahakuasa, buka telapak Pencipta semesta!'"),
                q("🐦 創造變變變：老師喊「神說要有鳥／魚／大樹！」，大家用身體動作變出來！", "🐦 Creation freeze-play: teacher calls 'God made birds / fish / tall trees!' and kids act each one out!", "🐦 Trò chơi biến hình sáng tạo: thầy cô hô 'Chúa dựng nên chim / cá / cây cao!' và các bé làm động tác!", "🐦 Permainan ciptaan: guru berseru 'Allah menjadikan burung / ikan / pohon!' dan anak-anak memperagakannya!"),
                q("🎨 畫一張感謝卡：畫你最喜歡的一樣受造物，對天父說謝謝！", "🎨 Thank-You drawing: sketch your favorite thing God made and thank our heavenly Father!", "🎨 Vẽ thiệp cảm ơn: vẽ một vật Chúa dựng nên mà em thích nhất để cảm ơn Cha!", "🎨 Kartu gambar syukur: gambar satu ciptaan Tuhan favoritmu dan ucapkan terima kasih Bapa!"),
            ],
            "climb_qs": [
                {"q": q("1. 天空、星星和我們，都是神用愛創造的嗎？", "1. Did God create the sky, stars, and us with love?", "1. Bầu trời, ngôi sao và chúng mình đều do Chúa yêu thương dựng nên phải không?", "1. Apakah langit, bintang, dan kita semua diciptakan Allah dengan kasih?"), "ans": True},
                {"q": q("2. 神造完世界以後，就忘記我們、不管我們了嗎？", "2. After making the world, did God forget all about us?", "2. Sau khi dựng nên thế giới, có phải Chúa quên và bỏ mặc chúng mình không?", "2. Setelah menciptakan dunia, apakah Allah melupakan dan membiarkan kita?"), "ans": False},
                {"q": q("3. 連天上的小鳥天父都餵飽，我們在天父眼中更寶貴嗎？", "3. Since Father feeds the little birds, are we even more precious to Him?", "3. Cha trên trời còn nuôi chim nhỏ, vậy chúng mình càng quý giá trước mặt Cha phải không?", "3. Karena Bapa memberi makan burung kecil, apakah kita jauh lebih berharga di mata-Nya?"), "ans": True},
                {"q": q("4. 不管我跑得快不快、成績怎樣，我都是神親手造的寶貝嗎？", "4. Whether I run fast or slow, am I still God's wonderfully made treasure?", "4. Dù chạy nhanh hay chậm, học giỏi hay đang cố gắng, em vẫn là bảo bối Chúa dựng nên phải không?", "4. Entah aku cepat atau lambat, apakah aku tetap ciptaan Tuhan yang sangat berharga?"), "ans": True},
            ],
            "match_pairs": [
                {"id": "c1", "left": q("食指指向天", "One finger skyward", "Một ngón chỉ lên trời", "Satu jari ke langit"), "right": q("獨一真神", "One true God", "Một Đức Chúa Trời", "Satu Allah yang benar")},
                {"id": "c2", "left": q("握拳像抱寶寶", "Strong cradling arms", "Tay mạnh mẽ ôm em bé", "Lengan kuat menggendong"), "right": q("全能慈愛的天父", "Almighty loving Father", "Cha Toàn Năng yêu thương", "Bapa Mahakuasa pengasih")},
                {"id": "c3", "left": q("兩掌上下分開", "Palms parting up & down", "Hai bàn tay tách trên dưới", "Telapak pisah atas bawah"), "right": q("分開光暗造天地", "Made heaven and earth", "Phân sáng tối dựng trời đất", "Mencipta langit dan bumi")},
                {"id": "c4", "left": q("天上的小麻雀", "Little birds in the sky", "Chim nhỏ trên trời", "Burung kecil di udara"), "right": q("天父天天看顧養活", "Father cares every day", "Cha chăm sóc mỗi ngày", "Bapa pelihara tiap hari")},
            ],
            "action": q(
                "今天看一朵花、一棵樹或夜裡的星星，做第 3 步手勢說：「謝謝天父造了這個，也造了我！」",
                "Look at a flower, tree, or evening star today, do Step 3, and say: 'Thank You, Father, for making this and making me!'",
                "Hôm nay ngắm một bông hoa, cái cây hay ngôi sao, làm Bước 3 và nói: 'Cảm ơn Cha đã dựng nên vật này và dựng nên con!'",
                "Hari ini lihatlah bunga, pohon, atau bintang, lakukan Langkah 3, dan ucapkan: 'Terima kasih Bapa telah menciptakan ini dan aku!'",
            ),
            "reassurance": q(
                "💛 你不是意外，你是天父看著說「甚好」的寶貝！",
                "💛 You are never an accident—you are Father's 'very good' treasure!",
                "💛 Con không phải sự tình cờ—con là bảo bối Chúa nhìn xem và phán 'Rất tốt lành'!",
                "💛 Kamu bukan kebetulan—kamu ciptaan berharga yang Bapa sebut 'sungguh amat baik'!",
            ),
        },
        "advance": {
            "context": q(
                "申 6:4「示瑪」（Shema）宣告獨一的耶和華，出 3:14「我是自有永有的」（ehyeh asher ehyeh）顯明神不依賴任何受造物而永存。信經拉丁文 Patrem omnipotentem 對應希臘文 Pantokratōr（全能掌權者，林後 6:18；啟 19:6），把全能與父愛緊緊相連；創 1:1 希伯來文 bara（專指神的創造）與來 11:3 奠定教會「從無有中創造」（creatio ex nihilo）的認信。",
                "Deut 6:4 (the Shema) confesses the one LORD, while Exod 3:14 ('I AM THAT I AM,' ehyeh asher ehyeh) reveals God's self-existence. Latin Patrem omnipotentem answers Greek Pantokratōr (Almighty Ruler, 2 Cor 6:18; Rev 19:6), binding omnipotence to fatherhood; Gen 1:1's Hebrew verb bara (used uniquely of God) and Heb 11:3 ground creatio ex nihilo—creation out of nothing by God's word.",
                "Phục 6:4 (Shema) tuyên xưng Đức Giê-hô-va duy nhất, còn Xuất 3:14 ('Ta là Đấng Tự Hữu Hằng Hữu') bày tỏ sự tự tồn của Chúa. Cụm La-tinh Patrem omnipotentem tương ứng Hy Lạp Pantokratōr (Đấng Toàn Năng, 2 Cô 6:18; Khải 19:6), gắn chặt quyền năng với tình cha; động từ Hê-bơ-rơ bara (Sáng 1:1) cùng Hê-bơ-rơ 11:3 đặt nền cho giáo lý sáng tạo từ hư không (creatio ex nihilo).",
                "Ul 6:4 (Shema) mengakui TUHAN yang esa, sedangkan Kel 3:14 ('AKU ADALAH AKU') menyatakan kemandirian kekal Allah. Frasa Latin Patrem omnipotentem sejajar dengan Yunani Pantokratōr (Penguasa Mahakuasa, 2 Kor 6:18; Why 19:6), mengikat kuasa dengan kebapaan; kata kerja Ibrani bara (Kej 1:1) dan Ibr 11:3 mendasari creatio ex nihilo—penciptaan dari ketiadaan oleh firman-Nya.",
            ),
            "ext_guard": q(
                "哲學有神論論證與神學詞條僅供思考輔助；真正認識神根基於聖經啟示，主權與自由意志細節請依所屬教會立場。",
                "Philosophical arguments and lexicon links serve only as study aids; saving knowledge rests on Scripture, and predestination/free-will details follow your church's confession.",
                "Các luận chứng triết học và từ điển chỉ hỗ trợ suy ngẫm; sự nhận biết Chúa đặt nền trên Kinh Thánh, chi tiết tiền định và ý chí tự do theo lập trường Hội Thánh mình.",
                "Argumen filosofis dan leksikon hanya alat bantu; pengenalan akan Allah berakar pada Alkitab, dan rincian kedaulatan-kebebasan mengikuti pengajaran gereja Anda.",
            ),
            "word_study": [
                {
                    "term": q("בָּרָא (bara)｜從無有創造", "בָּרָא (bara) · create out of nothing", "בָּרָא (bara) · dựng nên từ hư không", "בָּרָא (bara) · menciptakan dari tiada"),
                    "gloss": q("創 1:1「起初，神創造天地」：舊約此動詞主詞唯獨是神，不需既有材料", "Gen 1:1 'God created': in the Hebrew Bible its subject is exclusively God, needing no pre-existing matter", "Sáng 1:1 'Đức Chúa Trời dựng nên': trong Cựu Ước chủ ngữ động từ này duy chỉ là Đức Chúa Trời", "Kej 1:1 'Allah menciptakan': dalam Alkitab Ibrani subjek kata kerja ini semata-mata Allah"),
                    "note": q("來 11:3 印證諸世界是藉神話造成的，不是從顯然之物造出來的。", "Heb 11:3 confirms the worlds were framed by the word of God, not made of visible things.", "Hê-bơ-rơ 11:3 ấn chứng vũ trụ được dựng nên bởi Lời Chúa, không từ vật thấy được.", "Ibr 11:3 menegaskan alam semesta dijadikan oleh firman Allah, bukan dari apa yang tampak."),
                    "links": [{"href": "https://www.blueletterbible.org/lexicon/h1254/kjv/wlc/0-1/", "title": q("BLB｜H1254 bara", "BLB | H1254 bara", "BLB | H1254 bara", "BLB | H1254 bara")}],
                },
                {
                    "term": q("Παντοκράτωρ (Pantokratōr)｜全能者", "Παντοκράτωρ (Pantokratōr) · Almighty Ruler", "Παντοκράτωρ (Pantokratōr) · Đấng Toàn Năng", "Παντοκράτωρ (Pantokratōr) · Penguasa Mahakuasa"),
                    "gloss": q("林後 6:18「全能的主」：掌管萬有、托住一切的主宰", "2 Cor 6:18 'the Lord Almighty': the Sovereign who holds and sustains all creation", "2 Cô 6:18 'Chúa Toàn Năng': Đấng cầm quyền và nâng đỡ muôn vật", "2 Kor 6:18 'Tuhan Yang Mahakuasa': Penguasa yang menopang seluruh ciptaan"),
                    "note": q("林後 6:18 把「作你們的父」與「全能的主」放在同一句——全能是父保護兒女的保證。", "2 Cor 6:18 places 'a Father unto you' and 'the Lord Almighty' in one breath—omnipotence pledges fatherly care.", "2 Cô 6:18 đặt 'làm Cha các ngươi' cùng 'Chúa Toàn Năng' trong một câu—quyền năng bảo đảm tình cha.", "2 Kor 6:18 menyandingkan 'menjadi Bapamu' dengan 'Tuhan Yang Mahakuasa'—kuasa-Nya menjamin kasih Bapa."),
                    "links": [{"href": "https://www.blueletterbible.org/lexicon/g3841/kjv/tr/0-1/", "title": q("BLB｜G3841 Pantokratōr", "BLB | G3841 Pantokratōr", "BLB | G3841 Pantokratōr", "BLB | G3841 Pantokratōr")}],
                },
            ],
            "tensions": [
                {
                    "title": q("① 超越受造 vs 親密臨在", "1. Transcendence vs. Immanence", "1. Siêu việt vs. Hiện diện gần gũi", "1. Transendensi vs. Imanensi"),
                    "body": q("神不同於泛神論（萬物即神），也不同於自然神論（造完不管）；祂超乎眾人之上，也貫乎眾人之中（弗 4:6）。", "Against pantheism (all is God) and deism (an absent Creator), God is above all and through all (Eph 4:6).", "Khác với phiếm thần luận và tự nhiên thần luận, Chúa vừa siêu việt trên muôn vật vừa hiện diện chăm sóc (Ê-phê-sô 4:6).", "Berbeda dari panteisme maupun deisme, Allah melampaui segala sesuatu sekaligus hadir memelihara (Ef 4:6)."),
                },
                {
                    "title": q("② 神的全能 vs 神「不能背乎自己」", "2. Omnipotence vs. 'Cannot Deny Himself'", "2. Toàn năng vs. 'Không thể tự chối mình'", "2. Kemahakuasaan vs. 'Tak Menyangkal Diri'"),
                    "body": q("提後 2:13 說神「不能背乎自己」——神不做惡事、不背約，不是能力不足，而是祂的能力完全忠於聖潔慈愛的本性。", "2 Tim 2:13 says God cannot deny Himself—never doing evil or breaking covenant is not weakness, but perfect fidelity to His holy nature.", "2 Ti 2:13 nói Chúa không thể tự chối mình—không làm ác hay bội ước không phải thiếu quyền năng mà là trung tín tuyệt đối với bản tánh thánh.", "2 Tim 2:13 menyatakan Allah tak dapat menyangkal diri—tidak berbuat jahat bukanlah kelemahan, melainkan kesetiaan mutlak pada kekudusan-Nya."),
                },
                {
                    "title": q("③ 創造主的主權 vs 人的責任", "3. Divine Sovereignty vs. Human Responsibility", "3. Quyền tể trị của Chúa vs. Trách nhiệm con người", "3. Kedaulatan Allah vs. Tanggung Jawab Manusia"),
                    "body": q("神掌權使我們不恐慌，人有責任使我們不推卸；各宗派神學詮釋依所屬教會立場理解。", "God's rule frees us from panic while human accountability calls for faithful choices; study detailed formulations within your church's tradition.", "Chúa cầm quyền giúp ta không hoảng sợ, trách nhiệm giúp ta không thoái thác; chi tiết thần học hiểu theo lập trường Hội Thánh mình.", "Kedaulatan Allah membebaskan dari panik dan tanggung jawab memanggil ketaatan; pelajari rinciannya sesuai tradisi gereja Anda."),
                },
            ],
            "god_views": [
                {
                    "w": q("誤解：神造完宇宙就像上緊發條的鐘錶匠，離我很遠、不管小事。", "Misconception: God wound up the universe like a distant clockmaker and ignores daily life.", "Hiểu lầm: Chúa tạo dựng vũ trụ như thợ đồng hồ lên dây cót rồi bỏ đi, chẳng màng việc nhỏ của tôi.", "Salah paham: Allah menciptakan alam seperti pembuat jam lalu pergi jauh tak peduli urusan kecilku."),
                    "t": q("醫治：祂是全能的父，養活飛鳥也數算你的頭髮（太 6:26；10:30），萬有都倚靠祂而立（羅 11:36）。", "Healing: He is our Almighty Father who feeds the birds, numbers our hairs (Matt 6:26; 10:30), and sustains all things (Rom 11:36).", "Chữa lành: Ngài là Cha Toàn Năng nuôi chim trời, đếm từng sợi tóc bạn (Mat 6:26; 10:30) và nâng đỡ muôn vật (Rô-ma 11:36).", "Pemulihan: Dia Bapa Mahakuasa yang memberi makan burung, menghitung rambutmu (Mat 6:26; 10:30), dan menopang semesta (Rm 11:36)."),
                },
                {
                    "w": q("誤解：神既然全能，我遇到苦難一定代表神冷漠不在乎我。", "Misconception: If God is almighty, my suffering proves He is cold and uncaring.", "Hiểu lầm: Nếu Chúa toàn năng, việc tôi gặp hoạn nạn chứng tỏ Chúa lạnh lùng không quan tâm.", "Salah paham: Jika Allah Mahakuasa, penderitaanku membuktikan Dia dingin dan tak peduli."),
                    "t": q("醫治：在患難中神親自與受苦者同在，作我們的避難所與力量（詩 46:1），並在十架上顯明祂付代價的愛。", "Healing: In trouble God draws near as our refuge and strength (Ps 46:1) and proves His costly love at the Cross.", "Chữa lành: Giữa hoạn nạn Chúa ở cùng làm nơi nương náu và sức lực (Thi 46:1), và bày tỏ tình yêu trả giá trên thập tự.", "Pemulihan: Di tengah kesesakan Allah hadir sebagai tempat perlindungan dan kekuatan (Mzm 46:2) serta membuktikan kasih-Nya di salib."),
                },
                {
                    "w": q("誤解：天上的父就像地上嚴厲、易怒或缺席的父親一樣可怕。", "Misconception: The heavenly Father is harsh, volatile, or absent like a hurtful earthly father.", "Hiểu lầm: Cha trên trời cũng khắc nghiệt, nóng giận hoặc bỏ rơi như người cha trần thế gây tổn thương.", "Salah paham: Bapa di surga keras, pemarah, atau abai seperti figur ayah duniawi yang melukai."),
                    "t": q("醫治：天父的能力從不用來傷害兒女，而是信實溫柔地保護與醫治（林後 6:18；詩 103:13）。", "Healing: Our Father's power never harms His children; He faithfully shelters, heals, and welcomes us (2 Cor 6:18).", "Chữa lành: Quyền năng Cha không bao giờ làm hại con cái, mà thành tín che chở và chữa lành (2 Cô 6:18).", "Pemulihan: Kuasa Bapa surgawi tak pernah menyakiti anak-Nya, melainkan setia melindungi dan memulihkan (2 Kor 6:18)."),
                },
            ],
            "reflection_qs": [
                q("「相信有神存在」與「把生命信靠交給神」（來 11:6）在你身上有什麼不同？", "How does believing that God exists differ from personally trusting Him in daily life (Heb 11:6)?", "'Tin rằng có Chúa' và 'tin cậy phó thác đời mình cho Chúa' (Hê-bơ-rơ 11:6) khác nhau thế nào nơi bạn?", "Apa bedanya 'percaya Allah itu ada' dengan 'mempercayakan hidup kepada-Nya' (Ibr 11:6) dalam keseharianmu?"),
                q("「全能」與「慈父」兩面中，你平常禱告時比較容易只想到哪一面？", "Between 'Almighty' and 'loving Father,' which side do you naturally lean toward in prayer, and which do you forget?", "Giữa 'Toàn Năng' và 'Cha yêu thương', khi cầu nguyện bạn thường dễ nghiêng về mặt nào hơn?", "Antara 'Mahakuasa' dan 'Bapa pengasih', sisi mana yang lebih sering kamu ingat saat berdoa?"),
                q("神「不能背乎自己」（提後 2:13），這在你遇到困境時帶來什麼確據？", "How does knowing God 'cannot deny Himself' (2 Tim 2:13) steady your heart when facing trials?", "Biết rằng Chúa 'không thể tự chối mình' (2 Ti 2:13) đem lại sự vững tâm nào khi bạn gặp thử thách?", "Bagaimana kepastian bahwa Allah 'tidak dapat menyangkal diri-Nya' (2 Tim 2:13) menguatkanmu saat sukar?"),
                q("如果天地與你的身體都是神親手所造並託付的，這週你會如何看待休息、工作與環境？", "If this world and your body are crafted and entrusted by God, how does that shape your work, rest, and care for creation this week?", "Nếu thế giới và thân thể bạn đều do Chúa dựng nên và giao phó, tuần này bạn sẽ nhìn công việc và sự nghỉ ngơi thế nào?", "Jika alam dan tubuhmu adalah ciptaan yang Allah percayakan, bagaimana itu mengubah cara pandangmu terhadap kerja dan istirahat minggu ini?"),
            ],
            "c_radiant_links": [
                {"href": "https://www.crcna.org/welcome/beliefs/confessions/heidelberg-catechism", "title": q("海德堡要理問答｜第 26–28 問（父與護理）", "Heidelberg Catechism | Q&A 26–28 (Father & Providence)", "Giáo lý Heidelberg | Câu 26–28 (Cha & Quan phòng)", "Katekismus Heidelberg | P&J 26–28 (Bapa & Pemeliharaan)")},
                {"href": "https://www.blueletterbible.org/kjv/gen/1/1/s_1001", "title": q("BLB｜創世記 1:1 原文查考", "BLB | Genesis 1:1 Study", "BLB | Nghiên cứu Sáng Thế Ký 1:1", "BLB | Studi Kejadian 1:1")},
            ],
        },
        "appendix": {
            "child_facilitation": q(
                "兒童帶領心法：用「神說要有光！」的戲劇語氣帶創造故事，接上「創造變變變」肢體遊戲與畫感謝卡；不把孩子對恐龍或宇宙的好奇當成挑戰，溫柔肯定神創造的奇妙與孩子本身的寶貴。",
                "Kids facilitation: tell creation with lively wonder ('Let there be light!'), play creation freeze-poses, and draw thank-you cards; welcome dinosaur/space questions warmly while centering on God's love and each child's worth.",
                "Dẫn thiếu nhi: kể chuyện sáng tạo sinh động, chơi trò biến hình muông thú và vẽ thiệp cảm ơn; đón nhận câu hỏi tò mò về khủng long/vũ trụ cách ấm áp, nhấn mạnh tình yêu Chúa dành cho từng bé.",
                "Fasilitasi anak: ceritakan penciptaan dengan antusias, mainkan gerak ciptaan, dan gambar kartu syukur; sambut rasa ingin tahu anak tentang alam sambil menegaskan betapa berharganya mereka bagi Bapa.",
            ),
            "schedule": [
                q("① 複習全劇並站到位置 1（5 分）：快速走過五位置，停在頂點 1", "1) Quick map review to Position 1 (5 min): walk the 5 positions, stop at corner 1", "1) Ôn nhanh và đứng vào Vị trí 1 (5 phút): đi lướt 5 vị trí, dừng tại góc 1", "1) Ulas peta & berdiri di Posisi 1 (5 mnt): lewati 5 posisi, berhenti di sudut 1"),
                q("② 第 1–3 步深練（7 分）：兩兩互做手勢並說出「獨一神／全能父／創造主」", "2) Practice Steps 1–3 in pairs (7 min): gesture and name one God / Almighty Father / Maker", "2) Tập kỹ Bước 1–3 theo cặp (7 phút): làm động tác và nêu ý nghĩa từng bước", "2) Latih Langkah 1–3 berpasangan (7 mnt): peragakan dan sebutkan maknanya"),
                q("③ 共讀課文（8–10 分）：讀上帝／父／全能／創造，圈出最安慰自己的一句", "3) Shared reading (8–10 min): read God / Father / Almighty / Maker; circle one comforting line", "3) Đọc chung (8–10 phút): đọc 4 mục cốt lõi, khoanh một câu an ủi nhất", "3) Baca bersama (8–10 mnt): baca 4 pokok utama, lingkari satu kalimat penghiburan"),
                q("④ 主日宣召對照（5 分）：從教會週報圈出宣召或首首詩歌裡讚美創造主的詞", "4) Sunday Call-to-Worship check (5 min): spot Creator/Father words in the bulletin's opening hymn", "4) Đối chiếu Chúa Nhật (5 phút): tìm từ ngợi khen Đấng Tạo Hóa trong tờ chương trình", "4) Peta ibadah Minggu (5 mnt): temukan kata pujian Pencipta di lagu pembuka warta gereja"),
                q("⑤ 低壓分享＋一分鐘看天空行動（8 分）：可選擇「我先聽」，最後同做第 1–3 步說阿們", "5) Low-pressure sharing + sky-gazing action (8 min): 'pass/listen' welcome; close with Steps 1–3 & Amen", "5) Chia sẻ nhẹ nhàng + hành động ngắm trời (8 phút): tôn trọng người muốn lắng nghe; kết với Bước 1–3", "5) Berbagi santai + aksi memandang langit (8 mnt): boleh memilih mendengar dulu; tutup dengan Langkah 1–3"),
            ],
            "worship_guide": q(
                "主日對應：宣召與開頭讚美詩（詩 95:6）。若所屬教會無宣召經文，可直接對照第一首讚美詩或三一頌，引導學員體會「敬拜不是供應缺少的神，而是受造兒女向父感恩」。",
                "Sunday link: Call to Worship & opening praise (Ps 95:6). If your church opens directly with song, use the first hymn or Doxology to show worship as grateful creatures responding to our generous Father.",
                "Chúa Nhật: Kêu gọi thờ phượng & thánh ca mở đầu (Thi 95:6). Nếu Hội Thánh mở đầu ngay bằng hát ngợi khen, hãy đối chiếu bài hát đầu tiên để thấy thờ phượng là lời đáp biết ơn của con cái.",
                "Ibadah Minggu: Panggilan Beribadah & pujian pembuka (Mzm 95:6). Bila gereja langsung mulai dengan nyanyian, gunakan lagu pertama untuk melihat ibadah sebagai syukur anak kepada Bapa.",
            ),
            "props": [
                q("位置 1 標記牌＋原教材第 9 張第 1–3 步動作圖", "Position 1 marker + v3 slide 9 gesture chart (Steps 1–3)", "Biển đánh dấu Vị trí 1 + hình động tác Bước 1–3 (slide 9)", "Penanda Posisi 1 + gambar gerakan Langkah 1–3 (slide 9)"),
                q("神的名字小卡（耶和華以勒／尼西／沙龍）＋教會主日週報", "God's Names mini-cards (Jireh / Nissi / Shalom) + church Sunday bulletin", "Thẻ Danh Chúa (Di-rê / Nít-si / Sa-lôm) + tờ chương trình Chúa Nhật", "Kartu Nama Allah (Yireh / Nisi / Syalom) + warta ibadah Minggu"),
            ],
            "sticking_points": [
                {
                    "q": q("卡點 A：「神既然全能，為什麼沒有阻止我家發生的那場苦難？」", "Point A: 'If God is almighty, why didn't He stop the tragedy in my family?'", "Điểm A: 'Nếu Chúa toàn năng, sao Ngài không ngăn biến cố xảy đến với gia đình tôi?'", "Kendala A: 'Jika Allah Mahakuasa, mengapa Ia tidak mencegah musibah di keluargaku?'"),
                    "a": q("降壓話術：「這是詩篇作者也誠實向神哭喊過的問題。今天不用勉強找標準答案；聖經應許神在患難中作我們隨時的幫助（詩 46:1），你願意的話，我們安靜陪你一起禱告。」", "Gentle reply: 'The Psalmists cried that exact question to God. We don't need a forced formula today—Scripture promises God stays near as our present help in trouble (Ps 46:1). If you'd like, let's pray quietly with you.'", "Đáp dịu dàng: 'Đó cũng là tiếng kêu thật lòng trong Thi Thiên. Hôm nay không cần ép tìm công thức giải thích; Kinh Thánh hứa Chúa ở cùng làm sự giúp đỡ sẵn có trong gian truân (Thi 46:1). Nếu bạn bằng lòng, chúng ta cùng cầu nguyện với bạn.'", "Respons lembut: 'Pemazmur pun pernah berseru jujur seperti itu kepada Tuhan. Kita tak perlu memaksakan rumus jawaban hari ini; Alkitab berjanji Allah hadir menolong dalam kesesakan (Mzm 46:2). Mari kita berdoa mendampingimu.'"),
                },
                {
                    "q": q("卡點 B：「演化論跟創造論到底哪個對？地球只有幾千年嗎？」", "Point B: 'Evolution vs. creationism—which is right, and how old is the Earth?'", "Điểm B: 'Thuyết tiến hóa và sáng tạo bên nào đúng? Trái đất bao nhiêu tuổi?'", "Kendala B: 'Evolusi atau kreasionisme yang benar? Berapa usia bumi?'"),
                    "a": q("降壓話術：「信經這一句最核心的是『誰造了萬有』以及『你不是偶然的』。至於神創造的過程與年代，愛主的基督徒之間也有不同研究角度；有興趣我們課後可以一起看資料，不在課堂辯論。」", "Gentle reply: 'The Creed focuses on Who made all things and why your life has purpose, not a lab timeline. Faithful Christians hold varied views on how long God took—happy to explore resources together after class without debating here.'", "Đáp dịu dàng: 'Trọng tâm câu tín điều này là Ai đã dựng nên muôn vật và bạn quý giá dường nào, chứ không phải tranh luận niên đại. Giữa các Cơ Đốc nhân yêu Chúa cũng có góc nhìn khác nhau; sau giờ học mình có thể tìm đọc thêm.'", "Respons lembut: 'Inti pengakuan iman ini adalah Siapa yang mencipta dan betapa berharganya hidupmu. Soal proses dan rentang waktunya, orang Kristen yang setia pun punya kajian beragam; kita bisa berdiskusi santai seusai kelas.'"),
                },
                {
                    "q": q("卡點 C：「我和父親關係很痛，聽到『全能的父』反而覺得害怕。」", "Point C: 'My relationship with my dad hurt deeply—hearing Almighty Father feels scary.'", "Điểm C: 'Mối quan hệ với cha ruột làm tôi đau lắm—nghe chữ Cha Toàn Năng tôi thấy sợ.'", "Kendala C: 'Hubunganku dengan ayah kandung menyakitkan—mendengar Bapa Mahakuasa terasa menakutkan.'"),
                    "a": q("降壓話術：「謝謝你願意說出來。第 2 步手勢像抱嬰孩的慈父——神的能力從不用來傷害你，而是保護你。你可以先稱祂『神』或『主』，按你的步調慢慢認識祂。」", "Gentle reply: 'Thank you for sharing that honestly. Step 2 pictures cradling arms—God's strength is used to protect, never to abuse. Feel completely free to call Him God or Lord at your own pace.'", "Đáp dịu dàng: 'Cảm ơn bạn đã tin tưởng nói ra. Động tác Bước 2 giống vòng tay ôm con thơ—quyền năng Chúa chỉ để che chở chứ không bao giờ làm hại bạn. Bạn cứ gọi Ngài là Đức Chúa Trời hay Chúa theo nhịp của mình.'", "Respons lembut: 'Terima kasih sudah jujur berbagi. Gerakan Langkah 2 seperti dekapan lembut—kuasa Allah dipakai untuk melindungi, bukan melukai. Silakan sapa Dia Allah atau Tuhan sesuai kenyamananmu.'"),
                },
            ],
            "excuses": [
                {
                    "q": q("1. 「宇宙這麼大，神哪有空管我這種小人物？」", "1. 'The universe is huge—why would God care about someone as small as me?'", "1. 'Vũ trụ bao la thế này, Chúa đâu rảnh lo cho người nhỏ bé như tôi?'", "1. 'Alam semesta begitu luas, mana mungkin Allah peduli orang kecil sepertiku?'"),
                    "a": q("造月亮星宿的神同時數過你的頭髮（詩 8:3–4；太 10:30）——正因祂全能無限，看顧全宇宙也絲毫不減對你個人的愛。", "The Maker of moon and stars also numbers every hair on your head (Ps 8:3–4; Matt 10:30)—because He is infinite, ruling galaxies never diminishes His personal care for you.", "Đấng dựng nên trăng sao cũng đếm từng sợi tóc trên đầu bạn (Thi 8:3–4; Mat 10:30)—chính vì Ngài vô hạn nên cai quản vũ trụ chẳng làm vơi chút nào tình yêu dành riêng cho bạn.", "Pencipta bulan dan bintang juga menghitung tiap helai rambutmu (Mzm 8:4–5; Mat 10:30)—karena Dia tak terbatas, mengurus semesta tak mengurangi perhatian pribadi-Nya padamu."),
                },
                {
                    "q": q("2. 「我自己努力打拚就好，不需要靠創造主。」", "2. 'I earn my own living by hard work—I don't need a Creator.'", "2. 'Tôi tự lực làm ăn là đủ, đâu cần nương dựa Đấng Tạo Hóa.'", "2. 'Aku bekerja keras sendiri, tidak butuh bergantung pada Pencipta.'"),
                    "a": q("努力工作的體力、呼吸的空氣與思考的智慧，每一秒都是祂白白賞賜的（徒 17:25；羅 11:36）。", "Even the breath in our lungs and strength to work each day are gifts sustained by Him (Acts 17:25; Rom 11:36).", "Ngay cả hơi thở, sức khỏe và trí óc để làm việc mỗi giây đều là ân ban Ngài đang gìn giữ (Công 17:25; Rô-ma 11:36).", "Napas, kesehatan, dan akal budi untuk bekerja setiap detik pun adalah pemberian yang ditopang oleh-Nya (Kis 17:25; Rm 11:36)."),
                },
            ],
            "do_not_use_redbox": q(
                "🛡️ 刻意不採用：① 不用教義口號堵住受苦與哀傷者的眼淚；② 不把初信課堂變成演化論與地球年齡辯論場；③ 不搬未核實字頻統計（如「出現 2500 多次」）；④ 不比較或貶低其他宗教與哲學傳統。",
                "🛡️ Do Not Use: (1) Never use doctrinal slogans to silence grief; (2) Do not turn new-believer groups into evolution/Earth-age debates; (3) Do not cite unverified word-count claims; (4) Never belittle other religions or philosophies.",
                "🛡️ Không dùng: (1) Không dùng khẩu hiệu giáo lý chặn ngang nỗi đau; (2) Không biến lớp tân tín hữu thành nơi tranh cãi thuyết tiến hóa/tuổi trái đất; (3) Không dẫn con số thống kê chưa kiểm chứng; (4) Không chê bai tôn giáo khác.",
                "🛡️ Jangan Gunakan: (1) Jangan membungkam duka dengan slogan doktrin; (2) Jangan jadikan kelas pemula ajang debat evolusi/usia bumi; (3) Jangan mengutip angka statistik tanpa sumber; (4) Jangan merendahkan agama lain.",
            ),
            **safety_appendix_common(),
        },
    }

    write_pack(UNIT_ID, pack)
    write_reading_i18n(UNIT_ID, _build_reading_i18n(verses), expected_sections=6)



def _delegated_main() -> None:
    from _fill_t3_l3_runtime import main as _runtime_main
    _runtime_main()

if __name__ == "__main__":
    _delegated_main()


# REBIND_RUNTIME_MAIN
def main() -> None:  # noqa: F811
    from _fill_t3_l3_runtime import main as _runtime_main
    _runtime_main()
