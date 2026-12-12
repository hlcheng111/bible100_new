# -*- coding: utf-8 -*-
"""Build T4-T2-L6 study pack (forgive us our debts). Run: python scripts/build_t2_l6_study_pack.py"""
from __future__ import annotations

from _t2_three_wills_common import (
    base_pack_shell,
    load_canon_verses,
    q,
    safety_appendix_common,
    scripture_from_key,
    write_pack,
)

UNIT_ID = "T4-T2-L6"
HERO = "assets/t2/T4-T2-L6_hero_notext.webp"
CHILD = "assets/t2/kids/T4-T2-L6_child_story.webp"
KEYS = ("40:6:12", "62:1:9", "49:4:32", "51:3:13")


def main() -> None:
    verses = load_canon_verses()
    for k in KEYS:
        if k not in verses:
            raise KeyError(k)
    pack = base_pack_shell(
        unit_id=UNIT_ID,
        title=q("免我們的債，如同我們免了人的債", "Forgive Us Our Debts as We Forgive", "Xin tha nợ chúng tôi như chúng tôi cũng tha kẻ mắc nợ", "Ampunilah Utang Kami seperti Kami juga Mengampuni"),
        hero=HERO,
        child=CHILD,
        gallery=[
            "../../images/t4/t2/v3/v3_s025_steps_5_8.jpg",
            "../../images/t4/t2/v3/v3_s119_forgive_takes_time.jpg",
        ],
        scripture_primary=scripture_from_key(verses, "40:6:12"),
        memory_keys=list(KEYS),
        can_do=q(
            "能區分饒恕與縱容／立刻和好，並在神面前慢慢放手；主日認罪省察領受赦免。",
            "Distinguish forgiveness from enabling harm or instant reconciliation, release slowly before God, and receive pardon in Sunday confession.",
            "Phân biệt tha thứ với dung túng / hòa ngay, buông dần trước Chúa, và nhận ơn tha trong xưng tội Chúa Nhật.",
            "Membedakan pengampunan dari membiarkan bahaya atau rekonsiliasi instan, melepaskan perlahan di hadapan Allah, dan menerima pengampunan dalam pengakuan Minggu.",
        ),
        hymn_refs=[
            q("《奇異恩典》", "Amazing Grace", "Ân Điển Lạ Lùng", "Anugerah yang Mengagumkan"),
            q("《主啊我來就你》", "Just As I Am", "Con đến cùng Chúa", "Sebagaimana Adanya Aku"),
            q("《赦免之歌》", "Forgiveness Song", "Bài ca tha thứ", "Nyanyian Pengampunan"),
        ],
        rag_boundary=q(
            "不強迫受害者立刻原諒或面對加害者；饒恕≠縱容傷害≠立刻恢復信任；安全優先。",
            "Never force victims to forgive instantly or face abusers; forgiveness ≠ enabling harm ≠ instant restored trust; safety first.",
            "Không ép nạn nhân tha ngay hoặc đối diện kẻ hại; tha thứ ≠ dung túng ≠ tin lại ngay; an toàn trước.",
            "Jangan paksa korban mengampuni seketika atau menghadapi pelaku; pengampunan ≠ membiarkan bahaya ≠ kepercayaan langsung pulih; keselamatan dulu.",
        ),
    )
    pack["slides"] = [
        {"slide_no": 1, "layout": "hero", "title": q("領受赦免・學習放手", "Receive grace · learn to release", "Nhận ơn tha · học buông", "Terima anugerah · belajar melepaskan"),
         "bullets": {"zh-Hant": ["神先饒恕", "我們才有力量"], "en": ["God forgives first", "Then we have strength"], "vi": ["Chúa tha trước", "Rồi ta có sức"], "id": ["Allah mengampuni dulu", "Baru kita berdaya"]},
         "speaker_note": q("恩典先到，不是用饒恕換救恩。", "Grace first—not earning salvation by forgiving.", "Ân điển đến trước—không đổi cứu rỗi bằng tha thứ.", "Anugerah dulu—bukan membeli keselamatan dengan mengampuni.")},
        {"slide_no": 2, "layout": "content", "title": q("第 6 步手勢", "Step 6 gesture", "Động tác bước 6", "Gestur langkah 6"),
         "bullets": {"zh-Hant": ["交叉按胸＝債", "雙甩＝免我・免人"], "en": ["Crossed chest = debt", "Two swings = forgive me · them"], "vi": ["Chéo ngực = nợ", "Hai vung = tha tôi · tha người"], "id": ["Silang dada = utang", "Dua ayunan = ampuniku · mereka"]},
         "speaker_note": q("先神免我，再我免人。", "God frees me first, then I release others.", "Chúa tha tôi trước, rồi tôi tha người.", "Allah membebaskanku dulu, lalu aku melepaskan orang.")},
        {"slide_no": 3, "layout": "content", "title": q("主日認罪省察", "Sunday confession", "Xưng tội suy xét", "Pengakuan Minggu"),
         "bullets": {"zh-Hant": ["誠實蒙赦", "聖餐前省察"], "en": ["Honest pardon", "Examine before Communion"], "vi": ["Thật lòng được tha", "Suy xét trước Tiệc Thánh"], "id": ["Jujur diampuni", "Periksa sebelum Perjamuan"]},
         "speaker_note": q("依教會程序；不恐嚇。", "Follow church order; no scare tactics.", "Theo hội thánh; không dọa.", "Ikuti tata gereja; tanpa menakut-nakuti.")},
        {"slide_no": 4, "layout": "content", "title": q("饒恕≠和好≠無界線", "Forgive ≠ reconcile ≠ no boundary", "Tha ≠ hòa ≠ không ranh giới", "Ampuni ≠ rekonsiliasi ≠ tanpa batas"),
         "bullets": {"zh-Hant": ["可單方面放手", "安全優先"], "en": ["May release unilaterally", "Safety first"], "vi": ["Có thể buông một phía", "An toàn trước"], "id": ["Boleh melepaskan sepihak", "Keselamatan dulu"]},
         "speaker_note": q("受虐關係不要求回到危險。", "Abuse cases: never require return to danger.", "Bạo hành: không bắt trở lại nguy hiểm.", "Kasus kekerasan: jangan wajibkan kembali ke bahaya.")},
        {"slide_no": 5, "layout": "content", "title": q("求赦三步・饒恕過程", "Confess 3 · forgive process", "Xin tha 3 bước · quá trình", "Mengaku 3 · proses ampun"),
         "bullets": {"zh-Hant": ["光照・承認・接受", "願意可以慢慢來"], "en": ["Light · confess · receive", "Willingness may be slow"], "vi": ["Soi · nhận · nhận lãnh", "Sẵn lòng có thể chậm"], "id": ["Terang · mengaku · menerima", "Kesediaan boleh pelan"]},
         "speaker_note": q("約壹 1:9；真正饒恕需要時間。", "1 Jn 1:9; true forgiveness takes time.", "1 Giăng 1:9; tha thứ thật cần thời gian.", "1 Yoh 1:9; pengampunan sejati butuh waktu.")},
    ]
    pack["flashcards"] = [
        {"id": "t2l6-fc-1", "verse_key": "40:6:12", "front": q("第二求是什麼？", "What is the second ask?", "Cầu thứ hai?", "Permintaan kedua?"), "back": q("免我們的債，如同我們免了人的債。", "Forgive us our debts, as we forgive our debtors.", "Xin tha nợ chúng tôi như chúng tôi cũng tha kẻ mắc nợ.", "Ampunilah utang kami seperti kami juga mengampuni orang yang berutang kepada kami.")},
        {"id": "t2l6-fc-2", "verse_key": "62:1:9", "front": q("認罪之後神怎樣？", "After confession, God…?", "Sau khi nhận tội, Chúa…?", "Setelah mengaku, Allah…?"), "back": q("必要赦免我們的罪，洗淨一切不義。", "He is faithful… to forgive us our sins, and to cleanse us from all unrighteousness.", "Ngài sẽ tha tội và làm sạch mọi sự không công bình.", "Ia akan mengampuni dosa kita dan menyucikan kita dari segala ketidakbenaran.")},
        {"id": "t2l6-fc-3", "verse_key": "49:4:32", "front": q("彼此饒恕的根據？", "Basis for forgiving one another?", "Nền tảng tha lẫn nhau?", "Dasar saling mengampuni?"), "back": q("正如神在基督裡饒恕了你們一樣。", "Even as God for Christ's sake hath forgiven you.", "Như Đức Chúa Trời đã tha thứ anh em trong Đấng Christ.", "Sebagaimana Allah di dalam Kristus telah mengampuni kamu.")},
        {"id": "t2l6-fc-4", "verse_key": "51:3:13", "front": q("主怎樣饒恕，我們？", "As the Lord forgave, we…?", "Chúa tha thế nào, chúng ta…?", "Seperti Tuhan mengampuni, kita…?"), "back": q("你們也要怎樣饒恕人。", "Even as Christ forgave you, so also do ye.", "Thì anh em cũng hãy tha thứ lẫn nhau thể ấy.", "Demikian juga kamu harus saling mengampuni.")},
    ]
    pack["quiz"] = [
        {"id": "t2l6-q1", "verse_key": "40:6:12",
         "question": q("饒恕主要是？", "Forgiveness mainly is?", "Tha thứ chủ yếu là?", "Pengampunan terutama adalah?"),
         "options": {"zh-Hant": ["在神面前放下怨恨報復，把審判交神", "假裝沒發生並包庇惡行", "立刻恢復信任與同住", "用饒恕換取救恩積分"], "en": ["Releasing hatred/revenge before God, leaving judgment to Him", "Pretending nothing happened and covering evil", "Instantly restoring trust and cohabitation", "Earning salvation points by forgiving"], "vi": ["Buông hận thù trả thù trước Chúa, giao phán xét cho Ngài", "Giả vờ không xảy ra và bao che ác", "Tin lại và ở chung ngay", "Đổi điểm cứu rỗi bằng tha thứ"], "id": ["Melepaskan kebencian/balas dendam di hadapan Allah, menyerahkan penghakiman kepada-Nya", "Pura-pura tidak terjadi dan menutupi kejahatan", "Langsung memulihkan kepercayaan dan tinggal bersama", "Mengumpulkan poin keselamatan dengan mengampuni"]},
         "answer_index": 0, "explanation": q("饒恕不是縱容，也不是免去該負的責任。", "Forgiveness is not enabling, nor removing due responsibility.", "Tha thứ không dung túng, cũng không bỏ trách nhiệm đáng có.", "Pengampunan bukan membiarkan, juga bukan menghapus tanggung jawab yang seharusnya.")},
        {"id": "t2l6-q2", "verse_key": "49:4:32",
         "question": q("饒恕與和好？", "Forgiveness and reconciliation?", "Tha thứ và hòa giải?", "Pengampunan dan rekonsiliasi?"),
         "options": {"zh-Hant": ["饒恕可單方面；和好需雙方且安全優先", "一定要立刻面對面才算屬靈", "受害者必須先去找加害者", "不設任何界線才叫饒恕"], "en": ["Forgiveness may be unilateral; reconciliation needs both sides and safety first", "Must face instantly to be spiritual", "Victims must approach abusers first", "No boundaries equals forgiveness"], "vi": ["Tha có thể một phía; hòa cần hai phía và an toàn trước", "Phải đối diện ngay mới thuộc linh", "Nạn nhân phải tìm kẻ hại trước", "Không ranh giới mới là tha"], "id": ["Pengampunan boleh sepihak; rekonsiliasi butuh kedua pihak dan keselamatan dulu", "Harus bertatap muka seketika baru rohani", "Korban harus mendatangi pelaku lebih dulu", "Tanpa batas = pengampunan"]},
         "answer_index": 0, "explanation": q("受虐關係不要求回到危險。", "Abuse: never require return to danger.", "Bạo hành: không bắt trở lại nguy hiểm.", "Kekerasan: jangan wajibkan kembali ke bahaya.")},
        {"id": "t2l6-q3", "verse_key": "62:1:9",
         "question": q("求赦免三步？", "Three steps to seek pardon?", "Ba bước xin tha?", "Tiga langkah mohon pengampunan?"),
         "options": {"zh-Hant": ["光照→承認→憑信心接受", "比較誰更可憐→公開羞辱→忘記一切", "假裝沒事→壓抑→爆發", "立刻找對方對質→勝利才罷休"], "en": ["Light → confess → receive by faith", "Compare misery → public shame → forget all", "Pretend → suppress → explode", "Confront instantly → win then stop"], "vi": ["Soi → nhận → nhận lãnh bằng đức tin", "So khổ → làm nhục công khai → quên hết", "Giả → nén → bùng", "Đối chất ngay → thắng mới thôi"], "id": ["Terang → mengaku → terima oleh iman", "Bandingkan penderitaan → malu publik → lupakan semua", "Pura-pura → tekan → meledak", "Konfrontasi seketika → menang baru berhenti"]},
         "answer_index": 0, "explanation": q("約壹 1:9。", "1 Jn 1:9.", "1 Giăng 1:9.", "1 Yoh 1:9.")},
        {"id": "t2l6-q4", "verse_key": "51:3:13",
         "question": q("牧養上應避免？", "Pastorally avoid?", "Nên tránh?", "Hindari?"),
         "options": {"zh-Hant": ["用「不原諒就不屬靈」施壓", "給時間與陪伴", "先在神面前處理", "危機先接住再轉介"], "en": ["Pressuring with 'unforgiving = unspiritual'", "Giving time and companionship", "Processing first before God", "Receiving crisis then referring"], "vi": ["Ép bằng 'không tha là không thuộc linh'", "Cho thời gian và đồng hành", "Xử trước mặt Chúa trước", "Đón khủng hoảng rồi chuyển"], "id": ["Menekan dengan 'tidak mengampuni = tidak rohani'", "Memberi waktu dan dampingan", "Mengolah dulu di hadapan Allah", "Menerima krisis lalu merujuk"]},
         "answer_index": 0, "explanation": q("饒恕可以慢慢來，安全優先。", "Forgiveness may be slow; safety first.", "Tha thứ có thể chậm; an toàn trước.", "Pengampunan boleh pelan; keselamatan dulu.")},
    ]
    pack["proto_content"] = {
        "hero_lead": q("第二求：免我們的債——神先赦免，我們才學習放手；饒恕≠縱容傷害≠立刻恢復信任。", "Second ask: forgive our debts—God pardons first, then we learn to release; forgiveness ≠ enabling harm ≠ instant restored trust.", "Cầu hai: tha nợ—Chúa tha trước, rồi ta học buông; tha ≠ dung túng ≠ tin lại ngay.", "Permintaan kedua: ampuni utang kami—Allah mengampuni dulu, lalu kita belajar melepaskan; pengampunan ≠ membiarkan bahaya ≠ kepercayaan langsung pulih."),
        "worship_bridge": q("⛪ 主日對應：認罪省察／聖餐前安靜——領受白白赦免。（依所屬教會程序）", "⛪ Sunday: confession / quiet before Communion—receive free pardon. (Follow your church's order.)", "⛪ Chúa Nhật: xưng tội / yên lặng trước Tiệc Thánh—nhận ơn tha. (Theo hội thánh.)", "⛪ Minggu: pengakuan / hening sebelum Perjamuan—terima pengampunan cuma-cuma. (Ikuti tata gereja.)"),
        "take_home": q("睡前第 6 步：謝謝赦免；若還卡著誰，求醫治與慢慢放手。", "At bedtime Step 6: thank for pardon; if someone still sticks, ask healing and slow release.", "Trước ngủ bước 6: cảm ơn ơn tha; nếu còn kẹt ai, xin chữa và buông dần.", "Sebelum tidur langkah 6: syukuri pengampunan; jika masih tersangkut seseorang, mohon kesembuhan dan pelepasan pelan."),
        "micro_theater": q("🤲 第 6 步：交叉按胸→一手甩出（免我）→另一手甩出（免人）。", "🤲 Step 6: crossed chest → one hand swings out (forgive me) → other swings (forgive them).", "🤲 Bước 6: chéo ngực → một tay vung (tha tôi) → tay kia vung (tha người).", "🤲 Langkah 6: silang dada → satu tangan ayun (ampuniku) → tangan lain ayun (ampuni mereka)."),
        "one_action": q("這週睡前一次第 6 步禱告；主日省察一分鐘把需赦免的事交給神。", "This week one bedtime Step 6 prayer; Sunday one quiet minute to hand a need for pardon to God.", "Tuần này một lần bước 6 trước ngủ; Chúa Nhật một phút yên giao việc cần tha cho Chúa.", "Minggu ini satu doa langkah 6 sebelum tidur; Minggu satu menit hening menyerahkan perihal yang perlu diampuni kepada Allah."),
        "prayer_std": q("天上的父，免我們的債，如同我們免了人的債。謝謝你在基督裡饒恕我們；求你醫治受傷的心，幫助我們慢慢放手，也保守安全。阿們。", "Father in heaven, forgive us our debts, as we forgive. Thank You for pardoning us in Christ; heal wounded hearts, help us release slowly, and keep us safe. Amen.", "Cha trên trời, xin tha nợ chúng tôi như chúng tôi cũng tha. Cảm ơn Ngài tha trong Đấng Christ; xin chữa lòng tổn thương, giúp buông dần, và giữ an toàn. A-men.", "Bapa di surga, ampunilah utang kami seperti kami juga mengampuni. Terima kasih Engkau mengampuni kami dalam Kristus; sembuhkan hati yang terluka, tolong kami melepaskan pelan, dan jagalah kami aman. Amin."),
        "prayer_short": q("天上的父，謝謝你赦免我；求你幫我慢慢放手。阿們。", "Father in heaven, thank You for forgiving me; help me release slowly. Amen.", "Cha trên trời, cảm ơn Ngài tha con; xin giúp con buông dần. A-men.", "Bapa di surga, terima kasih Engkau mengampuni aku; tolong aku melepaskan pelan. Amin."),
        "forgive_cards": {
            "intro": q("點選：饒恕是什麼／不是什麼；饒恕≠和好≠無界線。", "Tap: what forgiveness is / is not; forgive ≠ reconcile ≠ no boundary.", "Chạm: tha thứ là gì / không phải gì; tha ≠ hòa ≠ không ranh giới.", "Ketuk: apa pengampunan / bukan apa; ampuni ≠ rekonsiliasi ≠ tanpa batas."),
            "items": [
                {"id": "is", "front": q("饒恕是…", "Forgiveness is…", "Tha thứ là…", "Pengampunan adalah…"), "back": q("放下怨恨報復，把審判交公義慈愛的神。", "Releasing hatred/revenge; leaving judgment to the just and loving God.", "Buông hận thù trả thù; giao phán xét cho Đức Chúa Trời công bình yêu thương.", "Melepaskan kebencian/balas dendam; menyerahkan penghakiman kepada Allah yang adil dan mengasihi.")},
                {"id": "not", "front": q("饒恕不是…", "Forgiveness is not…", "Tha thứ không phải…", "Pengampunan bukan…"), "back": q("假裝沒發生、包庇惡行、免除該負責任。", "Pretending nothing happened, covering evil, or removing due responsibility.", "Giả không xảy ra, bao che ác, bỏ trách nhiệm đáng có.", "Pura-pura tidak terjadi, menutupi kejahatan, atau menghapus tanggung jawab yang seharusnya.")},
                {"id": "reconcile", "front": q("和好需要…", "Reconciliation needs…", "Hòa giải cần…", "Rekonsiliasi membutuhkan…"), "back": q("雙方願意；必要時成熟第三者陪同；安全優先。", "Both willing; mature third party if needed; safety first.", "Hai bên sẵn lòng; người thứ ba chín chắn nếu cần; an toàn trước.", "Kedua pihak bersedia; pihak ketiga matang bila perlu; keselamatan dulu.")},
                {"id": "boundary", "front": q("界線", "Boundaries", "Ranh giới", "Batas"), "back": q("受虐／危險關係：不要求回到危險裡。", "Abuse/danger: never require returning to danger.", "Bạo hành/nguy hiểm: không bắt trở lại chỗ nguy.", "Kekerasan/bahaya: jangan wajibkan kembali ke bahaya.")},
            ],
        },
        "process_steps": {
            "intro": q("求赦免三步＋饒恕過程精選：怒氣→預備→和好評估→醫治的話。", "Confess three steps + forgive process: anger → prepare → assess reconcile → healing words.", "Xin tha ba bước + quá trình: giận → chuẩn bị → đánh giá hòa → lời chữa lành.", "Mengaku tiga langkah + proses: marah → siap → nilai rekonsiliasi → kata penyembuh."),
            "items": [
                {"id": "light", "front": q("① 光照", "1) Light", "1) Soi sáng", "1) Terang"), "back": q("求聖靈光照（約壹 1:9 之路）。", "Ask the Spirit to shine (path of 1 Jn 1:9).", "Xin Thánh Linh soi (đường 1 Giăng 1:9).", "Mohon Roh menyinari (jalan 1 Yoh 1:9).")},
                {"id": "confess", "front": q("② 承認", "2) Confess", "2) Nhận", "2) Mengaku"), "back": q("誠實承認，不自我定罪循環。", "Honest confession—not endless self-condemnation.", "Nhận thật—không vòng tự kết tội.", "Pengakuan jujur—bukan lingkaran menghukum diri.")},
                {"id": "receive", "front": q("③ 接受赦免", "3) Receive", "3) Nhận lãnh", "3) Menerima"), "back": q("憑信心接受洗淨。", "Receive cleansing by faith.", "Nhận lãnh sự làm sạch bằng đức tin.", "Terima penyucian oleh iman.")},
                {"id": "slow", "front": q("④ 願意可慢", "4) Willing slowly", "4) Sẵn lòng chậm", "4) Bersedia pelan"), "back": q("情緒未到，可先說「我願意」；給時間。", "If feelings lag, say 'I am willing' first; give time.", "Nếu cảm xúc chưa tới, nói 'con sẵn lòng' trước; cho thời gian.", "Jika perasaan belum sampai, bilang 'aku bersedia' dulu; beri waktu.")},
            ],
        },
        "prayer_card": {
            "storage_key": "b100_t2_l6_prayer",
            "title": q("🕊️ 放手小卡（本機）", "🕊️ Release card (local)", "🕊️ Thẻ buông (cục bộ)", "🕊️ Kartu melepas (lokal)"),
            "prompt": q("若心裡還卡著誰，寫一句求醫治與慢慢放手（不必點名）：", "If someone still sticks, write one line asking healing and slow release (no need to name):", "Nếu còn kẹt ai, viết một câu xin chữa và buông dần (không cần nêu tên):", "Jika masih tersangkut seseorang, tulis satu kalimat mohon kesembuhan dan pelepasan pelan (tak perlu menyebut nama):"),
            "placeholder": q("天上的父，謝謝你赦免我；求你先醫治我，幫我慢慢放手。", "Father in heaven, thank You for forgiving me; heal me first and help me release slowly.", "Cha trên trời, cảm ơn Ngài tha con; xin chữa con trước và giúp buông dần.", "Bapa di surga, terima kasih Engkau mengampuni aku; sembuhkan aku lebih dulu dan tolong aku melepaskan pelan."),
            "save_hint": q("只存在本機；可不寫名字。", "Saved only locally; names optional.", "Chỉ lưu cục bộ; không bắt buộc tên.", "Hanya lokal; nama opsional."),
            "care_note": q("受害者不必先找加害者；安全優先；不強迫立刻原諒。", "Victims need not approach abusers first; safety first; no forced instant forgiveness.", "Nạn nhân không phải tìm kẻ hại trước; an toàn trước; không ép tha ngay.", "Korban tidak harus mendatangi pelaku dulu; keselamatan dulu; tanpa paksaan mengampuni seketika."),
        },
        "action48": {
            "storage_key": "b100_t2_l6_action48",
            "label": q("48 小時行動打卡", "48-hour check-in", "Đánh dấu 48 giờ", "Centang 48 jam"),
            "done": q("已完成：睡前做過第 6 步放手禱告", "Done: bedtime Step 6 release prayer", "Đã xong: đã làm bước 6 buông trước ngủ", "Selesai: sudah doa langkah 6 melepas sebelum tidur"),
            "todo": q("尚未打卡——今晚睡前做一次即可", "Not yet—once tonight at bedtime", "Chưa—tối nay trước ngủ một lần", "Belum—sekali malam ini sebelum tidur"),
        },
        "highlight_cards": [
            {"title": q("恩典先到", "Grace first", "Ân điển trước", "Anugerah dulu"), "body": q("神在基督裡先饒恕；饒恕人是蒙赦標記，不是換救恩。", "God forgave first in Christ; forgiving others marks received mercy—not earning salvation.", "Chúa tha trước trong Đấng Christ; tha người là dấu đã được tha—không đổi cứu rỗi.", "Allah mengampuni dulu dalam Kristus; mengampuni orang menandai belas kasihan diterima—bukan membeli keselamatan.")},
            {"title": q("三不等於", "Three ≠", "Ba ≠", "Tiga ≠"), "body": q("饒恕 ≠ 和好 ≠ 不設界線；安全優先。", "Forgive ≠ reconcile ≠ no boundaries; safety first.", "Tha ≠ hòa ≠ không ranh giới; an toàn trước.", "Ampuni ≠ rekonsiliasi ≠ tanpa batas; keselamatan dulu.")},
            {"title": q("需要時間", "Takes time", "Cần thời gian", "Butuh waktu"), "body": q("真正的饒恕需要時間；願意可以慢慢來。", "True forgiveness takes time; willingness may come slowly.", "Tha thứ thật cần thời gian; sẵn lòng có thể đến chậm.", "Pengampunan sejati butuh waktu; kesediaan boleh datang pelan.")},
        ],
        "gestures": [
            {"step": 1, "title": q("1. 罪債（交叉按胸）", "1. Debt (crossed chest)", "1. Nợ (chéo ngực)", "1. Utang (silang dada)"), "cue": q("雙手交叉按在胸前", "Hands crossed on the chest", "Hai tay chéo trước ngực", "Kedua tangan bersilang di dada"), "desc": q("承認虧欠與傷害的重量。", "Admit the weight of debt and hurt.", "Nhận trọng lượng nợ và tổn thương.", "Akui berat utang dan luka.")},
            {"step": 2, "title": q("2. 免我債", "2. Forgive my debt", "2. Tha nợ tôi", "2. Ampuni utangku"), "cue": q("一手向外甩", "One hand swings outward", "Một tay vung ra ngoài", "Satu tangan mengayun keluar"), "desc": q("領受神的赦免。", "Receive God's pardon.", "Nhận ơn tha của Chúa.", "Terima pengampunan Allah.")},
            {"step": 3, "title": q("3. 免人債", "3. Forgive others", "3. Tha nợ người", "3. Ampuni orang"), "cue": q("另一手向外甩", "The other hand swings outward", "Tay kia vung ra ngoài", "Tangan lain mengayun keluar"), "desc": q("把怨恨交託，慢慢放手。", "Entrust resentment; release slowly.", "Giao hận thù; buông dần.", "Serahkan dendam; lepaskan pelan.")},
        ],
        "child": {
            "parent_tip": q("👨‍👩‍👧 用「重石頭鬆開」比喻；強調天父先原諒我們。不強迫孩子立刻說原諒傷害者。", "👨‍👩‍👧 Use heavy-stone release; stress Father forgives us first. Never force kids to say 'I forgive' to harmers instantly.", "👨‍👩‍👧 Dùng 'hòn đá nặng buông'; nhấn Cha tha trước. Không ép trẻ nói tha kẻ hại ngay.", "👨‍👩‍👧 Pakai melepas batu berat; tekankan Bapa mengampuni kita dulu. Jangan paksa anak bilang 'aku mengampuni' kepada pelaku seketika."),
            "goals": {
                "story": q("🎯 知道天父願意赦免，也幫助我們慢慢放手。", "🎯 Know Father forgives and helps us release slowly.", "🎯 Biết Cha sẵn tha và giúp buông dần.", "🎯 Tahu Bapa mengampuni dan menolong kita melepaskan pelan."),
                "climb": q("🎯 分辨：饒恕不是假裝沒事或繼續受傷。", "🎯 Tell forgiveness is not pretending or staying in harm.", "🎯 Phân biệt: tha không phải giả không sao hoặc tiếp tục bị hại.", "🎯 Bedakan: mengampuni bukan pura-pura baik atau tetap dalam bahaya."),
                "match": q("🎯 配對：免我債／免人債／需要時間／安全。", "🎯 Match: forgive me / them / takes time / safety.", "🎯 Ghép: tha tôi / tha người / cần thời gian / an toàn.", "🎯 Cocokkan: ampuniku / mereka / butuh waktu / aman."),
            },
            "story_frames": [
                q("1. 手裡握著又重又刺的石頭，會刺痛自己。", "1. Holding a heavy, sharp stone hurts your own hand.", "1. Cầm hòn đá nặng sắc sẽ đâm đau tay mình.", "1. Memegang batu berat dan tajam menyakiti tangan sendiri."),
                q("2. 天父輕輕幫我們鬆開手——祂先赦免我們。", "2. Father gently helps us open our hand—He forgives us first.", "2. Cha nhẹ giúp mở tay—Ngài tha chúng ta trước.", "2. Bapa lembut menolong membuka tangan—Ia mengampuni kita lebih dulu."),
                q("3. 我們也可以求祂幫忙慢慢放下怨恨。", "3. We can ask Him to help us put resentment down slowly.", "3. Chúng ta cũng xin Ngài giúp đặt xuống hận dần.", "3. Kita juga bisa meminta-Nya menolong meletakkan dendam pelan-pelan."),
                q("4. 若有人一直傷害你，要告訴可信的大人，安全最重要。", "4. If someone keeps hurting you, tell a trusted adult—safety first.", "4. Nếu ai cứ làm đau bạn, hãy nói với người lớn đáng tin—an toàn trước.", "4. Jika seseorang terus menyakitimu, bilang kepada orang dewasa yang dipercaya—keselamatan dulu."),
            ],
            "activities": [
                q("🤲 第 6 步：交叉→甩→甩。", "🤲 Step 6: cross → swing → swing.", "🤲 Bước 6: chéo → vung → vung.", "🤲 Langkah 6: silang → ayun → ayun."),
                q("🗣️ 齊聲：謝謝你赦免我！", "🗣️ Together: Thank You for forgiving me!", "🗣️ Đồng thanh: Cảm ơn Ngài tha con!", "🗣️ Bersama: Terima kasih Engkau mengampuni aku!"),
                q("🪨 「放下石頭」遊戲：想像放下，說「主，幫我」。", "🪨 Put-down-the-stone game: imagine releasing, say 'Lord, help me'.", "🪨 Trò đặt đá xuống: tưởng tượng buông, nói 'Chúa ơi giúp con'.", "🪨 Permainan meletakkan batu: bayangkan melepas, bilang 'Tuhan, tolong aku'."),
            ],
            "climb_qs": [
                {"q": q("1. 饒恕等於假裝傷害沒發生嗎？", "1. Does forgiveness mean pretending harm never happened?", "1. Tha thứ là giả vờ không bị hại sao?", "1. Apakah mengampuni berarti pura-pura tidak ada luka?"), "ans": False},
                {"q": q("2. 天父願意赦免我們的罪嗎？", "2. Is Father willing to forgive our sins?", "2. Cha có sẵn tha tội chúng ta không?", "2. Apakah Bapa bersedia mengampuni dosa kita?"), "ans": True},
                {"q": q("3. 若有人一直傷害你，可以告訴可信的大人嗎？", "3. If someone keeps hurting you, may you tell a trusted adult?", "3. Nếu ai cứ làm đau, bạn có được nói với người lớn đáng tin không?", "3. Jika seseorang terus menyakiti, bolehkah kamu bilang kepada orang dewasa yang dipercaya?"), "ans": True},
                {"q": q("4. 一定要立刻說「我原諒你」才算屬靈嗎？", "4. Must you instantly say 'I forgive you' to be spiritual?", "4. Phải nói 'con tha' ngay mới thuộc linh sao?", "4. Haruskah segera bilang 'aku mengampuni' baru disebut rohani?"), "ans": False},
            ],
            "match_pairs": [
                {"id": "a", "left": q("免我債", "Forgive me", "Tha tôi", "Ampuniku"), "right": q("神先赦免", "God first", "Chúa tha trước", "Allah lebih dulu")},
                {"id": "b", "left": q("免人債", "Forgive them", "Tha người", "Ampuni mereka"), "right": q("慢慢放手", "Release slowly", "Buông dần", "Lepaskan pelan")},
                {"id": "c", "left": q("需要時間", "Takes time", "Cần thời gian", "Butuh waktu"), "right": q("願意可以慢", "Willingness may be slow", "Sẵn lòng chậm", "Kesediaan boleh pelan")},
                {"id": "d", "left": q("安全", "Safety", "An toàn", "Aman"), "right": q("告訴可信大人", "Tell trusted adult", "Nói người lớn đáng tin", "Bilang dewasa dipercaya")},
            ],
            "action": q("今晚睡前做第 6 步，說謝謝天父赦免我。", "Tonight at bedtime do Step 6 and thank Father for forgiving you.", "Tối nay trước ngủ làm bước 6 và cảm ơn Cha tha con.", "Malam ini sebelum tidur lakukan langkah 6 dan ucapkan terima kasih kepada Bapa yang mengampuni."),
            "reassurance": q("💛 天父的愛很穩；你可以慢慢學放手，安全最重要。", "💛 Father's love is steady; you may learn release slowly—safety matters most.", "💛 Tình yêu Cha vững; bạn có thể học buông chậm—an toàn quan trọng nhất.", "💛 Kasih Bapa teguh; kamu boleh belajar melepas pelan—keselamatan paling penting."),
        },
        "advance": {
            "context": q("太 6:14–15 警告怨恨紮根；弗 4:32、西 3:13 以基督的饒恕為範式。太 5:23–24 主要對得罪人的一方。饒恕單方面可能；和好需雙方。", "Matt 6:14–15 warns against rooted resentment; Eph 4:32 and Col 3:13 pattern after Christ's pardon. Matt 5:23–24 mainly addresses the offender. Forgiveness may be unilateral; reconciliation needs both.", "Mat 6:14–15 cảnh báo hận bám rễ; Eph 4:32 và Cô 3:13 theo mẫu ơn tha của Đấng Christ. Mat 5:23–24 chủ yếu nói với bên gây tổn thương. Tha có thể một phía; hòa cần hai phía.", "Mat 6:14–15 memperingatkan dendam yang berakar; Ef 4:32 dan Kol 3:13 meneladani pengampunan Kristus. Mat 5:23–24 terutama berbicara kepada pihak yang bersalah. Pengampunan boleh sepihak; rekonsiliasi butuh kedua pihak."),
            "ext_guard": q("外部詞條僅背景；創傷個案走教牧／專業轉介，不在課堂逼細節。", "External links background only; trauma cases go pastoral/professional referral—no probing details in class.", "Liên kết ngoài chỉ nền; tổn thương đi chuyển mục vụ/chuyên môn—không ép chi tiết trong lớp.", "Tautan luar hanya latar; kasus trauma ke rujukan pastoral/profesional—jangan mengorek rincian di kelas."),
            "word_study": [
                {"term": q("ὀφείλημα／債", "ὀφείλημα / debts", "ὀφείλημα / nợ", "ὀφείλημα / utang"), "gloss": q("債；比喻罪的虧欠", "debt; metaphor for sin's owing", "nợ; ẩn dụ sự thiếu của tội", "utang; metafora kekurangan dosa"), "note": q("路 11:4 用「罪」並行說明。", "Luke 11:4 uses 'sins' in parallel.", "Lu 11:4 dùng 'tội' song song.", "Luk 11:4 memakai 'dosa' secara paralel."), "links": [{"href": "https://www.blueletterbible.org/lexicon/g3783/kjv/tr/0-1/", "title": q("BLB｜G3783", "BLB | G3783", "BLB | G3783", "BLB | G3783")}]},
            ],
            "tensions": [
                {"title": q("饒恕 vs 和好 vs 界線", "Forgive vs reconcile vs boundary", "Tha vs hòa vs ranh giới", "Ampuni vs rekonsiliasi vs batas"), "body": q("三者不同；安全優先於表演式和好。", "They differ; safety outranks performative reconciliation.", "Khác nhau; an toàn hơn hòa mang tính trình diễn.", "Berbeda; keselamatan di atas rekonsiliasi yang dipentaskan.")},
                {"title": q("白白赦免 vs 怨恨警告", "Free grace vs resentment warning", "Ơn tha vs cảnh báo hận", "Anugerah cuma-cuma vs peringatan dendam"), "body": q("饒恕人是蒙赦標記，不是換救恩；也不讓怨恨紮根。", "Forgiving marks mercy received—not earning salvation; yet do not root resentment.", "Tha người là dấu đã được tha—không đổi cứu rỗi; cũng đừng để hận bám rễ.", "Mengampuni menandai belas kasihan—bukan membeli keselamatan; namun jangan biarkan dendam berakar.")},
            ],
            "reflect": [
                q("你需要先領受哪一句「神已赦免」？", "Which 'God has forgiven' line do you need to receive first?", "Bạn cần nhận câu 'Chúa đã tha' nào trước?", "Kalimat 'Allah telah mengampuni' mana yang perlu kamu terima lebih dulu?"),
                q("在安全前提下，下一步「願意」可以有多小？", "Safely, how small can your next 'I am willing' step be?", "Trong an toàn, bước 'sẵn lòng' kế tiếp có thể nhỏ đến đâu?", "Dalam keamanan, seberapa kecil langkah 'aku bersedia' berikutnya?"),
            ],
        },
        "appendix": {
            "schedule": [
                q("① 第 6 步手勢 6 分", "1) Step 6 · 6 min", "1) Bước 6 · 6 phút", "1) Langkah 6 · 6 mnt"),
                q("② 饒恕卡＋過程 12 分", "2) Forgive cards + process · 12 min", "2) Thẻ tha + quá trình · 12 phút", "2) Kartu ampun + proses · 12 mnt"),
                q("③ 共讀 8–10 分", "3) Shared reading · 8–10 min", "3) Đọc chung · 8–10 phút", "3) Baca bersama · 8–10 mnt"),
                q("④ 主日認罪／聖餐對照 5 分", "4) Confession/Communion map · 5 min", "4) Đối chiếu xưng tội/Tiệc · 5 phút", "4) Peta pengakuan/Perjamuan · 5 mnt"),
                q("⑤ 放手小卡＋安全叮嚀 8 分", "5) Release card + safety · 8 min", "5) Thẻ buông + an toàn · 8 phút", "5) Kartu melepas + aman · 8 mnt"),
            ],
            "worship_notes": q("本課對應認罪省察／聖餐。不恐嚇；受虐者不要求公開細節。依所屬教會程序。", "Maps to confession/Communion. No scare; abuse survivors not asked for public details. Follow your church.", "Ứng xưng tội/Tiệc Thánh. Không dọa; người từng bị hại không bị hỏi chi tiết công khai. Theo hội thánh.", "Sejajar pengakuan/Perjamuan. Tanpa menakut-nakuti; penyintas kekerasan tidak diminta rincian publik. Ikuti gereja."),
            "props": [q("饒恕三不等於卡", "Three-≠ cards", "Thẻ ba ≠", "Kartu tiga ≠"), q("石頭象徵物（可選）", "Stone symbol (optional)", "Biểu tượng đá (tuỳ)", "Simbol batu (opsional)")],
            "sticking_points": [
                {"q": q("卡點 A：有人用「不屬靈」逼立刻原諒。", "Point A: someone pressures instant forgiveness as 'spiritual'.", "Điểm A: ép tha ngay bằng 'thuộc linh'.", "Kendala A: menekan pengampunan seketika sebagai 'rohani'."), "a": q("溫柔制止；引用「需要時間／安全優先」。", "Gently stop it; cite 'takes time / safety first'.", "Nhẹ nhàng chặn; dẫn 'cần thời gian / an toàn trước'.", "Hentikan lembut; kutip 'butuh waktu / keselamatan dulu'.")},
                {"q": q("卡點 B：受害者在場談到受虐。", "Point B: survivor discloses abuse.", "Điểm B: nạn nhân nói về bạo hành.", "Kendala B: penyintas mengungkapkan kekerasan."), "a": q("先接住、不追問；會後轉介；危機不等會後。", "Receive, do not probe; refer after; crisis does not wait.", "Đón, không gặng; chuyển sau; khủng hoảng không chờ.", "Terima, jangan mengorek; rujuk setelah; krisis tidak menunggu.")},
            ],
            "excuses": [
                {"q": q("1. 我還沒感覺原諒，所以我很失敗。", "1. I don't feel forgiveness yet, so I failed.", "1. Tôi chưa thấy tha nên thất bại.", "1. Aku belum merasakan pengampunan jadi gagal."), "a": q("可以先說「我願意」；過程需要時間。", "You may first say 'I am willing'; process takes time.", "Có thể nói 'con sẵn lòng' trước; quá trình cần thời gian.", "Boleh bilang 'aku bersedia' dulu; proses butuh waktu.")},
                {"q": q("2. 饒恕＝必須立刻見面和好。", "2. Forgiveness = must meet and reconcile now.", "2. Tha = phải gặp hòa ngay.", "2. Mengampuni = harus bertemu dan berdamai sekarang."), "a": q("兩者不同；危險關係安全優先。", "They differ; danger cases put safety first.", "Khác nhau; quan hệ nguy hiểm thì an toàn trước.", "Berbeda; hubungan berbahaya mengutamakan keselamatan.")},
            ],
            "do_not_use_redbox": q("🛡️ 刻意不採用：① 「不原諒＝不屬靈」施壓；② 逼受害者見加害者；③ 把饒恕說成縱容或免刑責；④ 課堂追問創傷細節。", "🛡️ Do Not Use: (1) 'unforgiving=unspiritual' pressure; (2) forcing victims to meet abusers; (3) equating forgiveness with enabling or dropping due justice; (4) probing trauma details in class.", "🛡️ Không dùng: (1) ép 'không tha=không thuộc linh'; (2) ép nạn nhân gặp kẻ hại; (3) đồng hóa tha với dung túng/bỏ trách nhiệm; (4) gặng hỏi chi tiết tổn thương trong lớp.", "🛡️ Jangan: (1) tekanan 'tidak mengampuni=tidak rohani'; (2) memaksa korban bertemu pelaku; (3) menyamakan pengampunan dengan membiarkan atau menghapus tanggung jawab; (4) mengorek rincian trauma di kelas."),
            **safety_appendix_common(),
            "child_lead": q("兒童：石頭比喻→手勢→謝謝赦免；強調告訴可信大人。", "Kids: stone metaphor → gesture → thanks for pardon; stress telling a trusted adult.", "Thiếu nhi: ẩn dụ đá → động tác → cảm ơn ơn tha; nhấn nói người lớn đáng tin.", "Anak: metafora batu → gestur → syukur pengampunan; tekankan bilang kepada dewasa dipercaya."),
        },
    }
    write_pack(UNIT_ID, pack)


if __name__ == "__main__":
    main()
