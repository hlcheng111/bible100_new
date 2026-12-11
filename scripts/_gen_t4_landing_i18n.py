# -*- coding: utf-8 -*-
"""Generate languages/interactive/t4/shared/t4_landing_i18n.js (offline 4-lang landing copy)."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "languages/interactive/t4/shared/t4_landing_i18n.js"

# Compact packs: each string field is [zh-Hant, en, vi, id]
DATA = {
    "common": {
        "aiNote": [
            "",
            "AI draft · pending human review",
            "Bản dịch AI tạm · chờ người duyệt",
            "Draf AI · menunggu tinjauan manusia",
        ],
        "readingTitleZh": [
            "📖 本柱導讀長文",
            "📖 本柱導讀長文",
            "📖 本柱導讀長文",
            "📖 本柱導讀長文",
        ],
        "readingTitleForeign": [
            "📖 中文原稿導讀（可展開參考）",
            "📖 Chinese source reading (expand for reference)",
            "📖 Bản gốc tiếng Trung (mở để tham khảo)",
            "📖 Bacaan sumber Tionghoa (buka untuk referensi)",
        ],
    },
    "hub": {
        "k": ["信仰四寶 · 推介", "Four Treasures · Intro", "Bốn Báu · Giới thiệu", "Empat Harta · Pengantar"],
        "h1": [
            "一條完整的門徒塑造軸線",
            "A complete disciple-making pathway",
            "Một lộ trình môn đồ hoàn chỉnh",
            "Jalur pemuridan yang utuh",
        ],
        "lead": [
            "剛踏入信仰世界時，最怕把基督教看成一堆零散的規矩或難懂的名詞。信仰四寶不是彼此孤立的四本小冊子，而是一套有呼吸、有次序的成長路徑：先被愛與救恩接住，再學會向天父說話；接著在群體裡說出自己信什麼；最後在日常風浪中靠主站立得住。",
            "When you first enter the life of faith, Christianity can feel like scattered rules or hard words. The Four Treasures are not four isolated booklets, but an ordered growth path: first receive love and salvation, then learn to speak with the Father; then confess what you believe with the church; finally stand firm with the Lord in daily storms.",
            "Khi mới bước vào đức tin, Cơ Đốc giáo dễ giống luật lệ rời rạc. Bốn Báu không phải bốn quyển rời, mà là lộ trình lớn lên có thứ tự: trước hết được tình yêu và sự cứu rỗi đón lấy, rồi học nói với Cha; rồi cùng hội thánh xưng điều mình tin; cuối cùng đứng vững trong Chúa giữa sóng gió đời thường.",
            "Saat baru masuk iman, Kekristenan bisa terasa seperti aturan tercerai-berai. Empat Harta bukan empat buku terpisah, melainkan jalur pertumbuhan berurutan: lebih dulu diterima kasih dan keselamatan, lalu belajar berbicara dengan Bapa; lalu mengaku iman bersama jemaat; akhirnya berdiri teguh di dalam Tuhan di tengah badai sehari-hari.",
        ],
        "formula": [
            "領受救恩（T1 過福音橋） → 回應天父（T2 進禱告屋） → 告白信仰（T3 經認信路） → 日常站立（T4 榮美軍裝）",
            "Receive salvation (T1 Gospel Bridge) → Respond to the Father (T2 Prayer House) → Confess the faith (T3 Creed Path) → Stand daily (T4 Armor Rack)",
            "Nhận sự cứu rỗi (T1 Cầu Phúc Âm) → Đáp lại Cha (T2 Nhà Cầu Nguyện) → Xưng đức tin (T3 Đường Tín Điều) → Đứng vững mỗi ngày (T4 Giá Áo Giáp)",
            "Menerima keselamatan (T1 Jembatan Injil) → Menanggapi Bapa (T2 Rumah Doa) → Mengaku iman (T3 Jalur Pengakuan) → Berdiri setiap hari (T4 Rak Perlengkapan)",
        ],
        "panoramaCap": [
            "過福音橋 → 禱告屋 → 認信路 → 穿戴架",
            "Gospel Bridge → Prayer House → Creed Path → Armor Rack",
            "Cầu Phúc Âm → Nhà Cầu Nguyện → Đường Tín Điều → Giá Áo Giáp",
            "Jembatan Injil → Rumah Doa → Jalur Pengakuan → Rak Perlengkapan",
        ],
        "axisHint": [
            "四支點說明（預設全開，可單點收合）",
            "Four pillars explained (open by default; click to collapse)",
            "Giải thích bốn trụ (mặc định mở; bấm để thu)",
            "Empat pilar dijelaskan (default terbuka; klik untuk tutup)",
        ],
        "pillarsToggleOpen": ["全部收合", "Collapse all", "Thu tất cả", "Tutup semua"],
        "pillarsToggleClosed": ["全部展開", "Expand all", "Mở tất cả", "Buka semua"],
        "tipsTitle": [
            "初信者怎麼挑起點？3 個建議",
            "New believer? 3 starter tips",
            "Tân tín hữu? 3 gợi ý bắt đầu",
            "Baru percaya? 3 saran mulai",
        ],
        "tips": [
            [
                "不用一次全看完——先挑今天最需要的一步。可先走完 T1 再建骨架，再 T2→T3→T4；禱告常卡住也可先從 T2 開始。",
                "You don’t need to finish everything at once—pick today’s one need. Finish T1 first, then T2→T3→T4; if prayer is stuck, start at T2.",
                "Không cần xem hết một lúc—chọn bước cần nhất hôm nay. Có thể xong T1 rồi T2→T3→T4; nếu cầu nguyện bí, bắt đầu từ T2.",
                "Tidak perlu selesai sekaligus—pilih satu langkah yang dibutuhkan hari ini. Selesaikan T1 dulu, lalu T2→T3→T4; jika doa macet, mulai dari T2.",
            ],
            [
                "每課抓「1 個畫面＋1 個生活行動」——能用自己的話講重點、並做一件小事，就算有收穫。",
                "Each lesson: keep 1 picture + 1 life action. If you can say the point in your words and do one small thing, that counts.",
                "Mỗi bài: giữ 1 hình ảnh + 1 hành động đời sống. Nói được bằng lời mình và làm một việc nhỏ là đã có ích.",
                "Tiap pelajaran: 1 gambar + 1 tindakan hidup. Bisa mengatakannya dengan kata sendiri dan melakukan satu hal kecil sudah berarti.",
            ],
            [
                "情緒困擾、創傷或心理壓力——尋求專業與牧養陪伴；信仰操練帶來盼望，卻不取代專業協助。",
                "For trauma or mental-health pressure—seek pastoral care and professional help. Faith practice gives hope, but does not replace professional care.",
                "Khi tổn thương hay áp lực tâm lý—tìm chăm sóc mục vụ và chuyên môn. Thực hành đức tin mang hy vọng, nhưng không thay thế trợ giúp chuyên môn.",
                "Untuk trauma atau tekanan mental—cari pendampingan penggembalaan dan bantuan profesional. Latihan iman memberi pengharapan, tetapi tidak menggantikan bantuan profesional.",
            ],
        ],
        "guard": [
            "護欄：身心創傷與精神健康議題，請同時尋求牧養與專業協助。",
            "Guardrail: for trauma and mental-health needs, seek both pastoral and professional help.",
            "Lan can: với tổn thương và sức khỏe tâm thần, hãy tìm cả mục vụ lẫn chuyên môn.",
            "Pagar pengaman: untuk trauma dan kesehatan mental, cari pendampingan penggembalaan dan profesional.",
        ],
        "pulseK": ["信仰四寶 · 總樞紐", "Four Treasures · Hub", "Bốn Báu · Trung tâm", "Empat Harta · Pusat"],
        "pulseH2": [
            "今天心裡最需要的是：講得清、禱告通、信得明，還是站得穩？",
            "What does your heart need today: speak clearly, pray openly, believe clearly, or stand firm?",
            "Hôm nay lòng bạn cần gì: nói rõ, cầu nguyện thông, tin rõ, hay đứng vững?",
            "Apa yang hati Anda butuhkan hari ini: berbicara jelas, berdoa lancar, percaya jelas, atau berdiri teguh?",
        ],
        "pulseP": [
            "四寶是四種不同的門徒動作——領受救恩、回應天父、告白信仰、日常站立。先挑一把今天順手的鑰匙，不是做程度測驗。",
            "The Four Treasures are four disciple actions—receive salvation, respond to the Father, confess the faith, stand daily. Pick today’s handy key; this is not a level test.",
            "Bốn Báu là bốn hành động môn đồ—nhận cứu rỗi, đáp lại Cha, xưng đức tin, đứng vững mỗi ngày. Chọn chìa khóa hôm nay; không phải bài kiểm tra cấp độ.",
            "Empat Harta adalah empat tindakan murid—menerima keselamatan, menanggapi Bapa, mengaku iman, berdiri setiap hari. Pilih kunci yang dibutuhkan hari ini; ini bukan ujian level.",
        ],
        "minute": [
            ["⏱ 今天 3 分鐘：只選一扇門", "⏱ 3 minutes today: choose one door", "⏱ 3 phút hôm nay: chọn một cửa", "⏱ 3 menit hari ini: pilih satu pintu"],
            ["小白：看生活句", "Beginner: read the life line", "Người mới: xem câu đời sống", "Pemula: baca kalimat hidup"],
            ["進深／帶組：看門上「神學軸」", "Deeper / leaders: see the theology axis on each door", "Đi sâu / dẫn nhóm: xem trục thần học trên cửa", "Mendalam / pemimpin: lihat poros teologi di tiap pintu"],
        ],
        "actionSum": [
            "📋 四寶行動版動作全景總表 （點此展開）",
            "📋 Four Treasures action panorama (click to expand)",
            "📋 Toàn cảnh động tác Bốn Báu (bấm để mở)",
            "📋 Panorama aksi Empat Harta (klik untuk buka)",
        ],
        "theaterH3": [
            "真實小劇場 · 對號入座再選門",
            "Real-life scenes · find yourself, then pick a door",
            "Tiểu kịch đời thường · nhận ra mình rồi chọn cửa",
            "Adegan nyata · kenali diri, lalu pilih pintu",
        ],
        "howH3": [
            "第一次來，怎麼走才不暈？",
            "First visit: how to start without overwhelm?",
            "Lần đầu đến: đi thế nào cho không chóng mặt?",
            "Kunjungan pertama: mulai tanpa pusing?",
        ],
        "axis": [
            {
                "n": ["支點 1 · T1 · 6課", "Pillar 1 · T1 · 6 lessons", "Trụ 1 · T1 · 6 bài", "Pilar 1 · T1 · 6 pelajaran"],
                "strong": ["領受救恩", "Receive salvation", "Nhận sự cứu rỗi", "Menerima keselamatan"],
                "span": ["約 3:16", "John 3:16", "Giăng 3:16", "Yohanes 3:16"],
            },
            {
                "n": ["支點 2 · T2 · 10課", "Pillar 2 · T2 · 10 lessons", "Trụ 2 · T2 · 10 bài", "Pilar 2 · T2 · 10 pelajaran"],
                "strong": ["回應天父", "Respond to the Father", "Đáp lại Cha", "Menanggapi Bapa"],
                "span": ["主禱文", "Lord's Prayer", "Lời Cầu Nguyện Chung", "Doa Bapa Kami"],
            },
            {
                "n": ["支點 3 · T3 · 10課", "Pillar 3 · T3 · 10 lessons", "Trụ 3 · T3 · 10 bài", "Pilar 3 · T3 · 10 pelajaran"],
                "strong": ["告白信仰", "Confess the faith", "Xưng đức tin", "Mengaku iman"],
                "span": ["使徒信經", "Apostles' Creed", "Kinh Tin Kính", "Pengakuan Rasuli"],
            },
            {
                "n": ["支點 4 · T4 · 10課", "Pillar 4 · T4 · 10 lessons", "Trụ 4 · T4 · 10 bài", "Pilar 4 · T4 · 10 pelajaran"],
                "strong": ["日常站立", "Stand daily", "Đứng vững mỗi ngày", "Berdiri setiap hari"],
                "span": ["屬靈軍裝", "Spiritual armor", "Áo giáp thuộc linh", "Perlengkapan rohani"],
            },
        ],
        "doors": [
            {
                "meta": ["T1 · 6 課 · 支點一", "T1 · 6 lessons · Pillar 1", "T1 · 6 bài · Trụ 1", "T1 · 6 pelajaran · Pilar 1"],
                "h3": ["領受救恩", "Receive salvation", "Nhận sự cứu rỗi", "Menerima keselamatan"],
                "sub": ["約 3:16 · 把福音路指清楚", "John 3:16 · Point the gospel path clearly", "Giăng 3:16 · Chỉ rõ đường Phúc Âm", "Yohanes 3:16 · Tunjukkan jalan Injil dengan jelas"],
                "need": [
                    "朋友問福音時詞窮？先學把一條清楚的路指給人看——不必先變口才高手。",
                    "Tongue-tied when a friend asks about the gospel? First learn to point a clear path—no need to become a polished speaker first.",
                    "Khi bạn bè hỏi về Phúc Âm mà bí lời? Hãy học chỉ một con đường rõ—không cần thành diễn giả trước.",
                    "Bingung saat teman bertanya tentang Injil? Belajar tunjukkan satu jalan yang jelas—tidak perlu jadi orator dulu.",
                ],
                "axis": [
                    "神學軸：約 3:16 救恩核心 · 罪→十架→信→永生 · 門訓銜接",
                    "Theology axis: John 3:16 core · sin→cross→faith→eternal life · discipleship link",
                    "Trục thần học: Giăng 3:16 · tội→thập tự→đức tin→sự sống đời đời",
                    "Poros teologi: Yohanes 3:16 · dosa→salib→iman→hidup kekal",
                ],
                "go": ["進入 T1 導覽 →", "Enter T1 guide →", "Vào hướng dẫn T1 →", "Masuk panduan T1 →"],
            },
            {
                "meta": ["T2 · 10 課 · 支點二", "T2 · 10 lessons · Pillar 2", "T2 · 10 bài · Trụ 2", "T2 · 10 pelajaran · Pilar 2"],
                "h3": ["回應天父", "Respond to the Father", "Đáp lại Cha", "Menanggapi Bapa"],
                "sub": ["主禱文 · 回家向父說話", "Lord's Prayer · Come home and speak to the Father", "Lời Cầu Nguyện Chung · Về nhà nói với Cha", "Doa Bapa Kami · Pulang berbicara dengan Bapa"],
                "need": [
                    "禱告只剩列清單？很常見——先回到「我們的父」，再談需要。",
                    "Is prayer only a shopping list? Common—return to “Our Father,” then bring needs.",
                    "Cầu nguyện chỉ còn liệt kê? Rất thường gặp—hãy trở lại “Cha chúng tôi,” rồi mới nói nhu cầu.",
                    "Doa tinggal daftar belanja? Sangat umum—kembali ke “Bapa kami,” baru bawa kebutuhan.",
                ],
                "axis": [
                    "神學軸：太 6 ·「你的」三願 →「我們的」四求 → 頌讚收束",
                    "Theology axis: Matt 6 · Your three petitions → our four requests → doxology",
                    "Trục thần học: Mat 6 · ba lời nguyện “của Ngài” → bốn lời cầu “của chúng tôi”",
                    "Poros teologi: Mat 6 · tiga permohonan “Milik-Mu” → empat permintaan “kami”",
                ],
                "go": ["進入 T2 導覽 →", "Enter T2 guide →", "Vào hướng dẫn T2 →", "Masuk panduan T2 →"],
            },
            {
                "meta": ["T3 · 10 課 · 支點三", "T3 · 10 lessons · Pillar 3", "T3 · 10 bài · Trụ 3", "T3 · 10 pelajaran · Pilar 3"],
                "h3": ["告白信仰", "Confess the faith", "Xưng đức tin", "Mengaku iman"],
                "sub": ["使徒信經 · 清楚說出我信什麼", "Apostles' Creed · Say clearly what I believe", "Kinh Tin Kính · Nói rõ tôi tin điều gì", "Pengakuan Rasuli · Katakan dengan jelas apa yang saya percaya"],
                "need": [
                    "主日念信經像背書？讓你知道自己站在誰那邊——不是神學辯論賽。",
                    "Does Sunday creed feel like rote memorizing? Know where you stand—this is not a debate contest.",
                    "Chủ nhật đọc tín điều như học thuộc? Hãy biết mình đứng với ai—không phải cuộc tranh luận thần học.",
                    "Pengakuan hari Minggu terasa hafalan? Ketahui di pihak siapa Anda berdiri—bukan lomba debat teologi.",
                ],
                "axis": [
                    "神學軸：三一認信 · 父／子／靈與教會／盼望 · 牧養界線",
                    "Theology axis: Trinity confession · Father/Son/Spirit & church/hope · pastoral boundaries",
                    "Trục thần học: Ba Ngôi · Cha/Con/Thánh Linh & hội thánh/hy vọng",
                    "Poros teologi: Tritunggal · Bapa/Anak/Roh & gereja/pengharapan",
                ],
                "go": ["進入 T3 導覽 →", "Enter T3 guide →", "Vào hướng dẫn T3 →", "Masuk panduan T3 →"],
            },
            {
                "meta": ["T4 · 10 課 · 支點四", "T4 · 10 lessons · Pillar 4", "T4 · 10 bài · Trụ 4", "T4 · 10 pelajaran · Pilar 4"],
                "h3": ["日常站立", "Stand daily", "Đứng vững mỗi ngày", "Berdiri setiap hari"],
                "sub": ["屬靈軍裝 · 靠主站穩、一件件穿上", "Spiritual armor · Stand in the Lord, put on piece by piece", "Áo giáp thuộc linh · Đứng trong Chúa, mặc từng món", "Perlengkapan rohani · Berdiri di Tuhan, kenakan sepotong demi sepotong"],
                "need": [
                    "壓力大、心浮氣躁？學靠主站穩與可檢查的日常穿戴——不是獵巫恐嚇。",
                    "Stressed and restless? Learn to stand in the Lord with checkable daily armor—not fear tactics.",
                    "Áp lực lớn, lòng bối rối? Học đứng trong Chúa với trang bị có thể kiểm tra—không dùng sợ hãi.",
                    "Stres dan gelisah? Belajar berdiri di Tuhan dengan perlengkapan yang bisa dicek—bukan takut-takutan.",
                ],
                "axis": [
                    "神學軸：弗 6 收束 · 恩典群體之後的站立 · 六件＋SOP",
                    "Theology axis: Eph 6 close · standing after grace community · six pieces + SOP",
                    "Trục thần học: Eph 6 · đứng sau cộng đồng ân điển · sáu món + SOP",
                    "Poros teologi: Ef 6 · berdiri setelah komunitas anugerah · enam bagian + SOP",
                ],
                "go": ["進入 T4 導覽 →", "Enter T4 guide →", "Vào hướng dẫn T4 →", "Masuk panduan T4 →"],
            },
        ],
        "scenes": [
            {
                "tag": ["詞窮現場", "Tongue-tied", "Bí lời", "Kehabisan kata"],
                "p": [
                    "咖啡廳裡朋友忽然問：「你們信什麼啊？」腦中一片空白，只擠出「就是……信耶穌」。",
                    "A friend suddenly asks, “What do you believe?” Your mind blanks—only “uh… Jesus.”",
                    "Bạn hỏi chợt: “Anh chị tin gì?” Trong đầu trống—chỉ nói được “tin… Chúa Giê-xu.”",
                    "Teman tiba-tiba bertanya, “Kalian percaya apa?” Otak kosong—“ya… Yesus.”",
                ],
                "a": ["走 T1 領受救恩 →", "Take T1 →", "Đi T1 →", "Ke T1 →"],
            },
            {
                "tag": ["購物禱告", "Shopping-list prayer", "Cầu nguyện mua sắm", "Doa belanja"],
                "p": [
                    "一跪下來就開始列清單：考試、工作、健康……禱完才發現沒叫過「父」。",
                    "You kneel and list exams, work, health… then realize you never said “Father.”",
                    "Vừa quỳ đã liệt kê thi cử, việc, sức khỏe… xong mới nhớ chưa gọi “Cha.”",
                    "Berlutut lalu daftar ujian, kerja, kesehatan… baru sadar belum memanggil “Bapa.”",
                ],
                "a": ["走 T2 回應天父 →", "Take T2 →", "Đi T2 →", "Ke T2 →"],
            },
            {
                "tag": ["背書認信", "Rote confession", "Thuộc lòng tín điều", "Hafalan pengakuan"],
                "p": [
                    "崇拜一起念「我信……」，嘴在動，心在想午餐；被問教義時只會說「教會都這樣念」。",
                    "You recite “I believe…” while thinking of lunch; asked about doctrine you say “church just says so.”",
                    "Miệng đọc “Tôi tin…” mà lòng nghĩ bữa trưa; hỏi giáo lý chỉ biết “hội thánh vẫn đọc vậy.”",
                    "Mulut mengucap “Aku percaya…” sementara pikiran ke makan siang; ditanya doktrin hanya “gereja memang begitu.”",
                ],
                "a": ["走 T3 告白信仰 →", "Take T3 →", "Đi T3 →", "Ke T3 →"],
            },
            {
                "tag": ["心浮氣躁", "Restless week", "Lòng bối rối", "Hati gelisah"],
                "p": [
                    "一週被訊息與衝突追著跑，靈修變成自責或恐嚇自己「是不是被攻擊」。",
                    "Messages and conflict chase you all week; quiet time becomes self-blame or fear of “spiritual attack.”",
                    "Cả tuần bị tin nhắn và xung đột đuổi; giờ tĩnh nguyện thành tự trách hoặc sợ “bị tấn công.”",
                    "Seminggu dikejar pesan dan konflik; saat teduh jadi menyalahkan diri atau takut “diserang.”",
                ],
                "a": ["走 T4 日常站立 →", "Take T4 →", "Đi T4 →", "Ke T4 →"],
            },
        ],
        "pillarSummaries": [
            ["T1 領受救恩 · 約 3:16 — 一切門徒生命的起點", "T1 Receive salvation · John 3:16 — the starting point of discipleship", "T1 Nhận cứu rỗi · Giăng 3:16 — điểm khởi đầu đời sống môn đồ", "T1 Menerima keselamatan · Yohanes 3:16 — titik awal kehidupan murid"],
            ["T2 回應天父 · 主禱文 — 回家向父說話", "T2 Respond to the Father · Lord's Prayer — come home and speak", "T2 Đáp lại Cha · Lời Cầu Nguyện Chung — về nhà nói với Cha", "T2 Menanggapi Bapa · Doa Bapa Kami — pulang berbicara dengan Bapa"],
            ["T3 告白信仰 · 使徒信經 — 清楚說出我信什麼", "T3 Confess the faith · Apostles' Creed — say clearly what I believe", "T3 Xưng đức tin · Kinh Tin Kính — nói rõ tôi tin điều gì", "T3 Mengaku iman · Pengakuan Rasuli — katakan dengan jelas apa yang saya percaya"],
            ["T4 日常站立 · 屬靈軍裝 — 靠主站穩、活得出來", "T4 Stand daily · Spiritual armor — stand in the Lord and live it out", "T4 Đứng vững mỗi ngày · Áo giáp thuộc linh — đứng trong Chúa và sống ra", "T4 Berdiri setiap hari · Perlengkapan rohani — berdiri di Tuhan dan menjalaninya"],
        ],
    },
}

# Shared axis 4 stops used on pillar pages
AXIS4 = [
    {
        "b": ["① 領受救恩", "① Receive salvation", "① Nhận sự cứu rỗi", "① Menerima keselamatan"],
        "s": ["T1 過福音橋 · 現在這裡", "T1 Gospel Bridge · you are here", "T1 Cầu Phúc Âm · bạn đang ở đây", "T1 Jembatan Injil · Anda di sini"],
        "sOther": ["T1 過福音橋", "T1 Gospel Bridge", "T1 Cầu Phúc Âm", "T1 Jembatan Injil"],
    },
    {
        "b": ["② 回應天父", "② Respond to the Father", "② Đáp lại Cha", "② Menanggapi Bapa"],
        "s": ["T2 禱告屋 · 現在這裡", "T2 Prayer House · you are here", "T2 Nhà Cầu Nguyện · bạn đang ở đây", "T2 Rumah Doa · Anda di sini"],
        "sOther": ["T2 禱告屋", "T2 Prayer House", "T2 Nhà Cầu Nguyện", "T2 Rumah Doa"],
    },
    {
        "b": ["③ 告白信仰", "③ Confess the faith", "③ Xưng đức tin", "③ Mengaku iman"],
        "s": ["T3 認信路 · 現在這裡", "T3 Creed Path · you are here", "T3 Đường Tín Điều · bạn đang ở đây", "T3 Jalur Pengakuan · Anda di sini"],
        "sOther": ["T3 認信路", "T3 Creed Path", "T3 Đường Tín Điều", "T3 Jalur Pengakuan"],
    },
    {
        "b": ["④ 日常站立", "④ Stand daily", "④ Đứng vững mỗi ngày", "④ Berdiri setiap hari"],
        "s": ["T4 穿戴架 · 現在這裡", "T4 Armor Rack · you are here", "T4 Giá Áo Giáp · bạn đang ở đây", "T4 Rak Perlengkapan · Anda di sini"],
        "sOther": ["T4 穿戴架", "T4 Armor Rack", "T4 Giá Áo Giáp", "T4 Rak Perlengkapan"],
    },
]

DATA["t1"] = {
    "k": ["支點 1 · 約 3:16 · 過福音橋（6 課）", "Pillar 1 · John 3:16 · Gospel Bridge (6 lessons)", "Trụ 1 · Giăng 3:16 · Cầu Phúc Âm (6 bài)", "Pilar 1 · Yohanes 3:16 · Jembatan Injil (6 pelajaran)"],
    "h1": [
        "不用急著變口才高手——先學把一座橋指給人看",
        "No need to become a polished speaker first—learn to point people to a bridge",
        "Không cần vội thành diễn giả—hãy học chỉ cho người một cây cầu",
        "Tidak perlu buru-buru jadi orator—belajar tunjukkan sebuah jembatan",
    ],
    "p": [
        "左邊是還在找路的岸，右邊是能把約 3:16 講清楚的岸。中間六個橋墩：先聽／先看動作，再用身體走過去。",
        "Left shore: still searching. Right shore: able to tell John 3:16 clearly. Six piers in between—listen/watch first, then walk it with your body.",
        "Bờ trái: còn tìm đường. Bờ phải: nói rõ Giăng 3:16. Giữa là sáu trụ cầu—nghe/xem trước, rồi đi bằng thân thể.",
        "Tepi kiri: masih mencari. Tepi kanan: bisa menjelaskan Yohanes 3:16. Enam pilar di tengah—dengar/lihat dulu, lalu jalani dengan tubuh.",
    ],
    "lens": [
        ["⏱ 今天 3 分鐘：橫滑看完六墩", "⏱ 3 minutes: swipe through six piers", "⏱ 3 phút: vuốt xem sáu trụ", "⏱ 3 menit: geser enam pilar"],
        ["小白：先跟演示，不強迫開口", "Beginner: follow the demo; no forced speaking", "Người mới: theo demo, không ép nói", "Pemula: ikuti demo; tidak dipaksa bicara"],
        ["進深／帶組：展開「學者備註」", "Deeper / leaders: open scholar notes", "Đi sâu / dẫn nhóm: mở ghi chú học giả", "Mendalam / pemimpin: buka catatan akademis"],
    ],
    "ctaMain": ["▶ 先聽／先看 L1 演示", "▶ Watch L1 demo first", "▶ Xem demo L1 trước", "▶ Tonton demo L1 dulu"],
    "ctaGhost": ["滑過橋面", "Swipe the bridge", "Vuốt mặt cầu", "Geser jembatan"],
    "axisK": ["門徒塑造軸線 · 你在第一站", "Disciple pathway · you are at station 1", "Trục môn đồ · bạn ở trạm 1", "Jalur murid · Anda di stasiun 1"],
    "axisWhy": [
        "為什麼 T1 排第一？先被神的好消息接住，才有力氣禱告、告白信仰、天天站立。",
        "Why T1 first? Be received by God’s good news first—then you have strength to pray, confess, and stand daily.",
        "Vì sao T1 đứng đầu? Trước hết được tin vui của Đức Chúa Trời đón lấy, rồi mới có sức cầu nguyện, xưng tín và đứng vững mỗi ngày.",
        "Mengapa T1 dulu? Lebih dulu diterima kabar baik Allah—baru ada kekuatan berdoa, mengaku iman, dan berdiri setiap hari.",
    ],
    "mapH2": [
        "過福音橋：迷路岸 → 六座橋墩 → 能講岸",
        "Gospel Bridge: Lost shore → six piers → Able-to-tell shore",
        "Cầu Phúc Âm: Bờ lạc lối → sáu trụ → Bờ biết nói",
        "Jembatan Injil: Tepi tersesat → enam pilar → Tepi bisa bercerita",
    ],
    "hint": [
        "點一座橋墩，下方會顯示「這站做什麼」和「今天怎麼走」，再按前往本課。手機可左右滑。",
        "Tap a pier to see “what this stop does” and “how to walk today,” then open the lesson. On phones, swipe sideways.",
        "Chạm một trụ để xem “trạm này làm gì” và “hôm nay đi thế nào,” rồi mở bài. Trên điện thoại, vuốt ngang.",
        "Ketuk sebuah pilar untuk melihat “apa yang dilakukan” dan “bagaimana berjalan hari ini,” lalu buka pelajaran. Di ponsel, geser ke samping.",
    ],
    "bankStart": ["迷路岸", "Lost shore", "Bờ lạc lối", "Tepi tersesat"],
    "bankStartSmall": ["尋找者\n還說不清", "Seekers\nstill unclear", "Người tìm\nchưa nói rõ", "Pencari\nmasih belum jelas"],
    "bankEnd": ["能講岸", "Able-to-tell shore", "Bờ biết nói", "Tepi bisa bercerita"],
    "bankEndSmall": ["見證者\n講得出一套", "Witnesses\ncan tell a set", "Nhân chứng\nnói được một bộ", "Saksi\nbisa menjelaskan satu rangkaian"],
    "piers": [
        {"lab": ["全劇", "Whole drama", "Toàn kịch", "Seluruh drama"], "em": ["看懂新生命劇", "See the new-life story", "Thấy câu chuyện sự sống mới", "Melihat kisah hidup baru"]},
        {"lab": ["轉向", "Turn", "Quay lại", "Berbalik"], "em": ["承認鴻溝", "Admit the gap", "Thừa nhận khoảng cách", "Mengakui jurang"]},
        {"lab": ["十架", "Cross", "Thập tự", "Salib"], "em": ["橋面鋪好", "Bridge deck laid", "Mặt cầu được trải", "Lantai jembatan terpasang"]},
        {"lab": ["信入", "Trust in", "Tin vào", "Percaya masuk"], "em": ["走過去", "Walk across", "Đi qua", "Berjalan menyeberang"]},
        {"lab": ["能講", "Able to tell", "Biết nói", "Bisa bercerita"], "em": ["帶人過橋", "Help others cross", "Đưa người qua cầu", "Membawa orang menyeberang"]},
        {"lab": ["新生活", "New life", "Đời sống mới", "Hidup baru"], "em": ["過橋後腳步", "Steps after crossing", "Bước sau khi qua cầu", "Langkah setelah menyeberang"]},
    ],
    "pierPanels": [
        [
            "L1 全劇 · 約3:16動作版總覽 · 第一次來建議從這裡開始",
            "L1 Whole drama · John 3:16 action overview · start here on first visit",
            "L1 Toàn kịch · tổng quan động tác Giăng 3:16 · lần đầu nên bắt đầu đây",
            "L1 Seluruh drama · ikhtisar aksi Yohanes 3:16 · kunjungan pertama mulai di sini",
        ],
        [
            "用十個手勢＋一句口訣，先看懂新生命劇的全貌。",
            "Ten gestures + one motto: first see the whole new-life drama.",
            "Mười cử chỉ + một khẩu hiệu: trước hết thấy toàn bộ kịch sự sống mới.",
            "Sepuluh gerakan + satu motto: lebih dulu melihat keseluruhan drama hidup baru.",
        ],
        [
            "跟著演示比一遍，不用背；挑一個最觸動你的畫面，向神說一句謝謝。",
            "Follow the demo once—no memorizing. Pick one scene that moves you and thank God in one sentence.",
            "Theo demo một lần—không cần thuộc. Chọn một cảnh chạm lòng và cảm ơn Chúa một câu.",
            "Ikuti demo sekali—tidak perlu hafal. Pilih satu adegan yang menyentuh dan ucapkan satu terima kasih kepada Tuhan.",
        ],
        [
            "L2 轉向 · 罪與悔改",
            "L2 Turn · sin and repentance",
            "L2 Quay lại · tội và ăn năn",
            "L2 Berbalik · dosa dan pertobatan",
        ],
        [
            "誠實看見人為什麼迷路、與神隔絕；悔改是轉身回頭，不是自我羞辱。",
            "Honestly see why people get lost and cut off from God; repentance is turning back, not self-shaming.",
            "Thành thật thấy vì sao người lạc lối và cách biệt với Đức Chúa Trời; ăn năn là quay lại, không phải tự sỉ nhục.",
            "Jujur melihat mengapa orang tersesat dan terpisah dari Allah; pertobatan adalah berbalik, bukan mempermalukan diri.",
        ],
        [
            "安靜一分鐘，對神說：「我願意轉向你。」",
            "Be still one minute and tell God: “I am willing to turn to You.”",
            "Yên lặng một phút và nói với Chúa: “Con sẵn sàng quay về với Ngài.”",
            "Diam satu menit dan katakan kepada Tuhan: “Aku bersedia berbalik kepada-Mu.”",
        ],
        [
            "L3 十架 · 獨生子與十字架",
            "L3 Cross · the only Son and the cross",
            "L3 Thập tự · Con Một và thập tự giá",
            "L3 Salib · Anak Tunggal dan salib",
        ],
        [
            "神差獨生子走進我們的破碎，在十字架上承擔代價，把兩岸接起來。",
            "God sent His only Son into our brokenness; on the cross He bore the cost and joined both shores.",
            "Đức Chúa Trời sai Con Một bước vào đổ vỡ của chúng ta; trên thập tự Ngài gánh giá và nối hai bờ.",
            "Allah mengutus Anak Tunggal-Nya masuk ke kehancuran kita; di salib Ia menanggung harga dan menghubungkan kedua tepi.",
        ],
        [
            "看著「十字架接起兩岸」的畫面，把今天卡住的一件事交給耶穌。",
            "Look at the cross joining both shores, and hand Jesus one stuck thing today.",
            "Nhìn cảnh thập tự nối hai bờ, và giao cho Chúa Giê-xu một việc đang kẹt hôm nay.",
            "Lihat gambar salib yang menyambung kedua tepi, dan serahkan kepada Yesus satu hal yang macet hari ini.",
        ],
        [
            "L4 信入 · 信而得永生",
            "L4 Trust in · believe and receive eternal life",
            "L4 Tin vào · tin mà được sự sống đời đời",
            "L4 Percaya masuk · percaya dan menerima hidup kekal",
        ],
        [
            "信不只是點頭同意，是把生命交託、跟隨；永生從今天就開始。",
            "Faith is more than nodding agreement—it is entrusting life and following; eternal life begins today.",
            "Đức tin không chỉ gật đầu đồng ý—là giao thác đời sống và theo Ngài; sự sống đời đời bắt đầu hôm nay.",
            "Iman lebih dari mengangguk setuju—menyerahkan hidup dan mengikuti; hidup kekal mulai hari ini.",
        ],
        [
            "分辨「我知道」和「我信入」，用自己的話寫下一句。",
            "Distinguish “I know” from “I trust in,” and write one sentence in your own words.",
            "Phân biệt “tôi biết” và “tôi tin vào,” rồi viết một câu bằng lời mình.",
            "Bedakan “saya tahu” dan “saya percaya masuk,” lalu tulis satu kalimat dengan kata sendiri.",
        ],
        [
            "L5 能講 · 佈道法精選",
            "L5 Able to tell · selected witness ways",
            "L5 Biết nói · phương pháp làm chứng chọn lọc",
            "L5 Bisa bercerita · cara kesaksian pilihan",
        ],
        [
            "用自然、尊重、有溫度的話分享好消息，不推銷、不強迫。",
            "Share the good news with natural, respectful, warm words—no sales pitch, no pressure.",
            "Chia sẻ tin vui bằng lời tự nhiên, tôn trọng, ấm áp—không bán hàng, không ép.",
            "Bagikan kabar baik dengan kata yang alami, hormat, dan hangat—bukan penjualan, bukan paksaan.",
        ],
        [
            "想一位朋友，練習用 1 分鐘講完主線。",
            "Think of one friend and practice telling the main line in one minute.",
            "Nghĩ đến một người bạn và luyện kể mạch chính trong một phút.",
            "Pikirkan satu teman dan latih menceritakan alur utama dalam satu menit.",
        ],
        [
            "L6 新生活 · 新生活與門訓",
            "L6 New life · new life and discipleship",
            "L6 Đời sống mới · đời sống mới và môn đồ hóa",
            "L6 Hidup baru · hidup baru dan pemuridan",
        ],
        [
            "得救是起點：讀經、禱告、團契與陪伴，讓新生命慢慢長大。",
            "Salvation is the starting line: Scripture, prayer, fellowship, and companionship help new life grow.",
            "Được cứu là điểm khởi: Kinh Thánh, cầu nguyện, tương giao và đồng hành giúp sự sống mới lớn dần.",
            "Keselamatan adalah titik awal: Alkitab, doa, persekutuan, dan pendampingan menumbuhkan hidup baru.",
        ],
        [
            "選一個本週做得到的小步，例如每天讀一節經文。",
            "Choose one doable step this week—e.g., read one verse each day.",
            "Chọn một bước nhỏ làm được tuần này—ví dụ mỗi ngày đọc một câu Kinh Thánh.",
            "Pilih satu langkah kecil yang bisa dilakukan minggu ini—misalnya baca satu ayat setiap hari.",
        ],
    ],
    "goLesson": ["前往本課 →", "Go to lesson →", "Đến bài học →", "Ke pelajaran →"],
    "walkLabel": ["小白今天怎麼走：", "Beginner walk today:", "Người mới hôm nay đi thế nào:", "Pemula hari ini berjalan:"],
    "checksH2": ["過關怎麼驗（可檢查）", "How to check progress", "Cách kiểm tra tiến độ", "Cara cek kemajuan"],
    "checks": [
        {"b": ["身體", "Body", "Thân thể", "Tubuh"], "p": ["不看講義，手勢走完「愛→賜→信→永生」，旁人看得出順序。", "Without notes, complete gestures Love→Gave→Believe→Eternal life so others can see the order.", "Không nhìn giáo trình, làm cử chỉ Yêu→Ban→Tin→Sự sống đời đời để người khác thấy thứ tự.", "Tanpa catatan, selesaikan gerakan Kasih→Memberi→Percaya→Hidup kekal sehingga urutannya terlihat."]},
        {"b": ["真心", "Heart", "Lòng thật", "Hati"], "p": ["能說：罪是鴻溝，十架是橋——不是「做個好人跳過去」。", "Can say: sin is the gap, the cross is the bridge—not “be good and jump across.”", "Nói được: tội là khoảng cách, thập tự là cầu—không phải “làm người tốt rồi nhảy qua.”", "Bisa berkata: dosa adalah jurang, salib adalah jembatan—bukan “jadi orang baik lalu melompat.”"]},
        {"b": ["出口", "Outlet", "Lối ra", "Keluar"], "p": ["能對一人講完主線（L5），並指出信之後本週一小步（L6）。", "Can tell one person the main line (L5) and name one small post-faith step this week (L6).", "Kể được mạch chính cho một người (L5) và nêu một bước nhỏ sau khi tin trong tuần (L6).", "Bisa menceritakan alur utama ke satu orang (L5) dan menyebut satu langkah kecil minggu ini setelah percaya (L6)."]},
    ],
}

DATA["t1"]["axis"] = AXIS4
DATA["t1"]["axisHere"] = 0

# Continue t2/t3/t4 in same file via second write append approach - keep in this script
DATA["t2"] = {
    "k": ["支點 2 · 主禱文 · 進禱告屋（10 課）", "Pillar 2 · Lord's Prayer · Prayer House (10 lessons)", "Trụ 2 · Lời Cầu Nguyện Chung · Nhà Cầu Nguyện (10 bài)", "Pilar 2 · Doa Bapa Kami · Rumah Doa (10 pelajaran)"],
    "h1": [
        "禱告卡住很正常——可能你一進門就急著拿清單",
        "Stuck in prayer is normal—maybe you rush the shopping list as soon as you enter",
        "Cầu nguyện bí là bình thường—có lẽ vừa vào đã vội lấy danh sách",
        "Doa macet itu biasa—mungkin baru masuk sudah buru-buru membawa daftar",
    ],
    "p": [
        "這柱把主禱文做成一間有四區的家：先在父的廳站穩，再進三願室對齊神的心意，才進四求室交託需要，最後從頌讚門廊走回日常。",
        "This pillar turns the Lord's Prayer into a four-room house: stand in the Father’s hall, align in the Three Petitions room, entrust needs in the Four Requests room, then return to daily life through the doxology porch.",
        "Trụ này biến Lời Cầu Nguyện Chung thành ngôi nhà bốn khu: đứng vững ở sảnh Cha, chỉnh hướng ở phòng Ba Lời Nguyện, giao thác nhu cầu ở phòng Bốn Lời Cầu, rồi về đời thường qua hiên ca ngợi.",
        "Pilar ini menjadikan Doa Bapa Kami sebagai rumah empat ruang: berdiri di aula Bapa, menyelaraskan di ruang Tiga Permohonan, mempercayakan kebutuhan di ruang Empat Permintaan, lalu kembali ke keseharian lewat serambi doxologi.",
    ],
    "motto": [
        "⛪ 祈禱就是敬拜；禱告生活就是敬拜生活。主禱文的流程，也正是主日敬拜的流程——學會這間禱告屋，就看得懂、也參與得了每一場主日聚會。",
        "⛪ Prayer is worship; a life of prayer is a life of worship. The Lord's Prayer flow mirrors Sunday worship—learn this prayer house and you can understand and join every Lord’s Day gathering.",
        "⛪ Cầu nguyện là thờ phượng; đời sống cầu nguyện là đời sống thờ phượng. Luồng Lời Cầu Nguyện Chung cũng là luồng thờ phượng Chúa Nhật—học nhà cầu nguyện này để hiểu và tham dự mọi buổi nhóm.",
        "⛪ Doa adalah ibadah; hidup doa adalah hidup ibadah. Alur Doa Bapa Kami juga alur ibadah hari Minggu—pelajari rumah doa ini agar mengerti dan ikut setiap peribadahan.",
    ],
    "lens": [
        ["⏱ 今天 3 分鐘：找出你卡在哪一間", "⏱ 3 minutes: find which room you’re stuck in", "⏱ 3 phút: tìm phòng bạn đang kẹt", "⏱ 3 menit: temukan ruang yang macet"],
        ["小白：對照「症狀」", "Beginner: match the “symptoms”", "Người mới: đối chiếu “triệu chứng”", "Pemula: cocokkan “gejala”"],
        ["進深／帶組：展開太 6 結構", "Deeper / leaders: open Matt 6 structure", "Đi sâu / dẫn nhóm: mở cấu trúc Mat 6", "Mendalam / pemimpin: buka struktur Mat 6"],
    ],
    "ctaMain": ["▶ 先按門鈴：L1 稱父", "▶ Ring the doorbell: L1 Our Father", "▶ Bấm chuông: L1 Xưng Cha", "▶ Tekan bel: L1 Bapa kami"],
    "ctaGhost": ["看屋內平面", "See the house plan", "Xem mặt bằng nhà", "Lihat denah rumah"],
    "mapH2": [
        "流動：玄關稱父 → 三願 → 四求 → 門廊頌讚",
        "Flow: Father hall → Three petitions → Four requests → Doxology porch",
        "Luồng: Sảnh Cha → Ba lời nguyện → Bốn lời cầu → Hiên ca ngợi",
        "Alur: Aula Bapa → Tiga permohonan → Empat permintaan → Serambi doxologi",
    ],
    "hint": [
        "下面是平面圖：厚牆＝房間邊界。點房間進課。",
        "Below is the floor plan: thick walls = room borders. Tap a room to open the lesson.",
        "Dưới đây là mặt bằng: tường dày = ranh giới phòng. Chạm phòng để vào bài.",
        "Di bawah adalah denah: dinding tebal = batas ruang. Ketuk ruang untuk membuka pelajaran.",
    ],
    "planTitle": ["⌂ 主禱文 · 禱告屋平面 PLAN", "⌂ Lord's Prayer · Prayer House PLAN", "⌂ Lời Cầu Nguyện Chung · Mặt bằng Nhà Cầu Nguyện", "⌂ Doa Bapa Kami · Denah Rumah Doa"],
    "rooms": [
        {
            "who": ["空間 ①", "Space ①", "Không gian ①", "Ruang ①"],
            "h3": ["父的廳", "Father’s hall", "Sảnh Cha", "Aula Bapa"],
            "job": ["先稱「我們在天上的父」。沒有關係，祈求就只剩購物。", "First say “Our Father in heaven.” Without relationship, requests become shopping.", "Trước hết xưng “Cha chúng tôi ở trên trời.” Không có mối quan hệ, lời cầu chỉ còn mua sắm.", "Lebih dulu ucapkan “Bapa kami yang di sorga.” Tanpa hubungan, permintaan jadi belanja."],
            "symptom": ["症狀：一開口就「求你給我…」", "Symptom: first words are “give me…”", "Triệu chứng: vừa mở miệng đã “xin cho con…”", "Gejala: baru bicara langsung “beri aku…”"],
            "worship": ["⛪ 主日：宣召、默禱", "⛪ Sunday: call to worship, silent prayer", "⛪ Chúa Nhật: kêu gọi thờ phượng, cầu nguyện thầm", "⛪ Minggu: panggilan ibadah, doa sunyi"],
            "lessons": ["課：L1", "Lessons: L1", "Bài: L1", "Pelajaran: L1"],
            "door": ["入口", "Entrance", "Lối vào", "Pintu masuk"],
        },
        {
            "who": ["空間 ②", "Space ②", "Không gian ②", "Ruang ②"],
            "h3": ["三願室", "Three Petitions room", "Phòng Ba Lời Nguyện", "Ruang Tiga Permohonan"],
            "job": ["尊名為聖 → 國度降臨 → 旨意成就。先對準「你的」。", "Hallowed be Your name → Your kingdom come → Your will be done. Aim at “Yours” first.", "Danh Ngài nên thánh → Nước Ngài đến → Ý Ngài được nên. Trước hết nhắm “của Ngài.”", "Dikuduskan nama-Mu → Datanglah kerajaan-Mu → Jadilah kehendak-Mu. Bidik “Milik-Mu” dulu."],
            "symptom": ["症狀：禱告很忙，卻很少想到神的名與國", "Symptom: busy prayers, little thought of God’s name and kingdom", "Triệu chứng: cầu nguyện bận rộn nhưng ít nghĩ đến danh và nước Đức Chúa Trời", "Gejala: doa sibuk, jarang memikirkan nama dan kerajaan Allah"],
            "worship": ["⛪ 主日：詩歌讚美、讀經、證道、奉獻回應", "⛪ Sunday: songs, Scripture, sermon, offering response", "⛪ Chúa Nhật: ca ngợi, đọc Kinh, giảng, dâng hiến", "⛪ Minggu: pujian, Alkitab, khotbah, persembahan"],
            "lessons": ["課：L2–L4", "Lessons: L2–L4", "Bài: L2–L4", "Pelajaran: L2–L4"],
            "door": ["", "", "", ""],
        },
        {
            "who": ["空間 ③", "Space ③", "Không gian ③", "Ruang ③"],
            "h3": ["四求室", "Four Requests room", "Phòng Bốn Lời Cầu", "Ruang Empat Permintaan"],
            "job": ["飲食、免債、不遇試探、脫離兇惡。把生活真實地帶到父面前。", "Bread, debts, temptation, evil—bring real life before the Father.", "Đồ ăn, nợ, cám dỗ, sự dữ—đem đời sống thật đến trước Cha.", "Roti, hutang, pencobaan, kejahatan—bawa hidup nyata ke hadapan Bapa."],
            "symptom": ["症狀：卡在苦毒、焦慮、或不敢求日用", "Symptom: stuck in bitterness, anxiety, or afraid to ask for daily needs", "Triệu chứng: kẹt trong cay đắng, lo âu, hoặc không dám xin nhu cầu hằng ngày", "Gejala: macet dalam kepahitan, kecemasan, atau takut meminta kebutuhan harian"],
            "worship": ["⛪ 主日：代禱、認罪省察", "⛪ Sunday: intercession, confession", "⛪ Chúa Nhật: cầu thay, xưng tội suy xét", "⛪ Minggu: doa syafaat, pengakuan dosa"],
            "lessons": ["課：L5–L8", "Lessons: L5–L8", "Bài: L5–L8", "Pelajaran: L5–L8"],
            "door": ["", "", "", ""],
        },
        {
            "who": ["空間 ④", "Space ④", "Không gian ④", "Ruang ④"],
            "h3": ["頌讚門廊", "Doxology porch", "Hiên ca ngợi", "Serambi doxologi"],
            "job": ["國度、權柄、榮耀——禱告的出口，也是帶回一週生活的門。", "Kingdom, power, glory—the exit of prayer and the door back into the week.", "Nước, quyền, vinh quang—lối ra của cầu nguyện và cửa trở lại tuần sống.", "Kerajaan, kuasa, kemuliaan—pintu keluar doa dan pintu kembali ke minggu ini."],
            "symptom": ["症狀：求完就走，很少停留讚美", "Symptom: leave right after asking; rarely linger in praise", "Triệu chứng: xin xong là đi, ít dừng lại ca ngợi", "Gejala: selesai minta langsung pergi, jarang tinggal memuji"],
            "worship": ["⛪ 主日：三一頌、祝福禱告、差遣", "⛪ Sunday: doxology, blessing, sending", "⛪ Chúa Nhật: ca Ba Ngôi, chúc phước, sai phái", "⛪ Minggu: doxologi, berkat, pengutusan"],
            "lessons": ["課：L9–L10", "Lessons: L9–L10", "Bài: L9–L10", "Pelajaran: L9–L10"],
            "door": ["出門", "Exit", "Ra cửa", "Keluar"],
        },
    ],
    "checksH2": ["過關怎麼驗", "How to check progress", "Cách kiểm tra tiến độ", "Cara cek kemajuan"],
    "checks": [
        {"b": ["開門", "Open the door", "Mở cửa", "Buka pintu"], "p": ["能做按胸→指天→雙手向天，自然說出「我們在天上的父」。", "Can do chest→sky→hands up and naturally say “Our Father in heaven.”", "Làm được ngực→trời→hai tay lên và tự nhiên nói “Cha chúng tôi ở trên trời.”", "Bisa dada→langit→tangan ke atas dan mengucapkan “Bapa kami yang di sorga.”"]},
        {"b": ["認房", "Know the room", "Nhận phòng", "Kenali ruang"], "p": ["能指出自己現在最常卡在哪一間（願／求／門廊）。", "Can name which room you’re most often stuck in (petitions / requests / porch).", "Chỉ được phòng mình hay kẹt nhất (nguyện / cầu / hiên).", "Bisa menunjuk ruang yang paling sering macet (permohonan / permintaan / serambi)."]},
        {"b": ["參與", "Join in", "Tham dự", "Berpartisipasi"], "p": ["能把自己教會的主日程序，對應到禱告屋的四個房間，並在代表禱告後真心說「阿們」。", "Can map your church’s Sunday flow to the four rooms and sincerely say Amen after corporate prayer.", "Ghép được chương trình Chúa Nhật của hội thánh với bốn phòng và thật lòng nói Amen sau lời cầu đại diện.", "Bisa memetakan alur Minggu gereja ke empat ruang dan sungguh mengucapkan Amin setelah doa bersama."]},
        {"b": ["帶回", "Bring home", "Mang về", "Bawa pulang"], "p": ["能寫下一週三個具體禱告點，並願意互禱一次。", "Can write three concrete prayer points for the week and pray with someone once.", "Viết được ba điểm cầu nguyện cụ thể trong tuần và sẵn sàng cầu nguyện cùng nhau một lần.", "Bisa menulis tiga pokok doa konkret minggu ini dan bersedia saling berdoa sekali."]},
    ],
}
DATA["t2"]["axis"] = AXIS4
DATA["t2"]["axisHere"] = 1
DATA["t2"]["axisK"] = ["門徒塑造軸線 · 你在第二站", "Disciple pathway · you are at station 2", "Trục môn đồ · bạn ở trạm 2", "Jalur murid · Anda di stasiun 2"]

DATA["t3"] = {
    "k": ["支點 3 · 使徒信經 · 經認信路（10 課）", "Pillar 3 · Apostles' Creed · Creed Path (10 lessons)", "Trụ 3 · Kinh Tin Kính · Đường Tín Điều (10 bài)", "Pilar 3 · Pengakuan Rasuli · Jalur Pengakuan (10 pelajaran)"],
    "h1": [
        "每走一站，重新說一次「我信」",
        "At each stop, say “I believe” again",
        "Mỗi trạm, nói lại “Tôi tin”",
        "Di tiap stasiun, ucapkan lagi “Aku percaya”",
    ],
    "p": [
        "認信不是考試卷，也不是神學辯論賽。這是一條朝聖小路：在風浪裡校準腳步——知道自己跟誰站在一起、主日說「我信」時心裡踏實。",
        "Confession is not an exam or a debate contest. It is a pilgrim path: recalibrate your steps in the storm—know whom you stand with, and say “I believe” on Sunday with a settled heart.",
        "Xưng tín không phải bài thi hay cuộc tranh luận. Đây là đường hành hương: chỉnh bước trong sóng gió—biết mình đứng với ai, và nói “Tôi tin” ngày Chúa Nhật với lòng vững.",
        "Pengakuan bukan ujian atau lomba debat. Ini jalur peziarah: menyelaraskan langkah di badai—tahu bersama siapa Anda berdiri, dan mengucap “Aku percaya” di hari Minggu dengan hati tenang.",
    ],
    "lens": [
        ["⏱ 10 課＋5 週濃縮版", "⏱ 10 lessons + 5-week condensed track", "⏱ 10 bài + lộ trình 5 tuần rút gọn", "⏱ 10 pelajaran + jalur 5 minggu ringkas"],
        ["小白：看左邊宣告", "Beginner: read the left confession", "Người mới: xem lời xưng bên trái", "Pemula: baca pengakuan di kiri"],
        ["進深／帶組：看右邊牧養界線", "Deeper / leaders: see pastoral boundaries on the right", "Đi sâu / dẫn nhóm: xem ranh giới mục vụ bên phải", "Mendalam / pemimpin: lihat batas penggembalaan di kanan"],
    ],
    "ctaMain": ["▶ 先看全路地圖 L1", "▶ See the full-path map L1", "▶ Xem bản đồ toàn đường L1", "▶ Lihat peta seluruh jalur L1"],
    "ctaGhost": ["沿階梯往下", "Walk down the steps", "Đi xuống theo bậc", "Turun mengikuti undakan"],
    "calm": [
        "看不懂教義名詞怎麼辦？沒關係。這條路不是要你變成辯論家，而是讓你一起說「我信」時，知道自己在說什麼。",
        "Don’t understand doctrinal words? It’s okay. This path is not to make you a debater, but so that when you say “I believe,” you know what you mean.",
        "Không hiểu thuật ngữ giáo lý? Không sao. Đường này không biến bạn thành người tranh luận, mà giúp khi nói “Tôi tin,” bạn biết mình đang nói gì.",
        "Tidak paham istilah doktrin? Tidak apa-apa. Jalur ini bukan untuk membuat Anda pendebat, tetapi agar saat berkata “Aku percaya,” Anda tahu artinya.",
    ],
    "mapH2": [
        "流動：10 站認信路 · 每站回聲「我信」",
        "Flow: 10-stop Creed Path · each stop echoes “I believe”",
        "Luồng: Đường Tín Điều 10 trạm · mỗi trạm vang “Tôi tin”",
        "Alur: Jalur Pengakuan 10 stasiun · tiap stasiun menggema “Aku percaya”",
    ],
    "hint": [
        "中央石軸貫穿；一側＝宣告，一側＝主日／牧養回聲。點宣告進課。",
        "A central stone spine runs through; one side = confession, one side = Sunday/pastoral echo. Tap confession to open the lesson.",
        "Trục đá giữa xuyên suốt; một bên = lời xưng, một bên = tiếng vọng Chúa Nhật/mục vụ. Chạm lời xưng để vào bài.",
        "Poros batu tengah menembus; satu sisi = pengakuan, satu sisi = gema Minggu/penggembalaan. Ketuk pengakuan untuk membuka pelajaran.",
    ],
    "stations": [
        {"i": ["站 1 · L1 全貌", "Stop 1 · L1 overview", "Trạm 1 · L1 toàn cảnh", "Stasiun 1 · L1 ikhtisar"], "strong": ["信經總覽＋動作版", "Creed overview + action version", "Tổng quan tín điều + bản động tác", "Ikhtisar pengakuan + versi aksi"], "p": ["八個「我信」、五個位置、22 個手勢——先看全路。", "Eight “I believe,” five positions, 22 gestures—see the whole path first.", "Tám “Tôi tin,” năm vị trí, 22 cử chỉ—xem toàn đường trước.", "Delapan “Aku percaya,” lima posisi, 22 gerakan—lihat seluruh jalur dulu."], "echoLab": ["牧養回聲", "Pastoral echo", "Tiếng vọng mục vụ", "Gema penggembalaan"], "echo": ["不考背誦；今天只求看過全貌。", "No memory test; today just see the whole picture.", "Không kiểm tra thuộc lòng; hôm nay chỉ cần thấy toàn cảnh.", "Bukan ujian hafalan; hari ini cukup melihat keseluruhan."]},
        {"i": ["站 2 · L2 位置 1", "Stop 2 · L2 position 1", "Trạm 2 · L2 vị trí 1", "Stasiun 2 · L2 posisi 1"], "strong": ["我信上帝，全能的父，創造天地的主", "I believe in God the Father Almighty, Maker of heaven and earth", "Tôi tin Đức Chúa Trời, Cha toàn năng, Đấng dựng nên trời đất", "Aku percaya kepada Allah, Bapa yang Mahakuasa, Khalik langit dan bumi"], "p": ["第 1–3 步：全能的父，也親手造了我。", "Steps 1–3: the Almighty Father also made me.", "Bước 1–3: Cha toàn năng cũng tạo nên tôi.", "Langkah 1–3: Bapa Mahakuasa juga menciptakan saya."], "echoLab": ["主日回聲", "Sunday echo", "Tiếng vọng Chúa Nhật", "Gema Minggu"], "echo": ["宣召與讚美。對父親經驗受傷者，可先稱「神」「主」。", "Call to worship and praise. Those wounded by father images may first say “God” or “Lord.”", "Kêu gọi thờ phượng và ca ngợi. Người tổn thương về hình ảnh cha có thể gọi “Đức Chúa Trời,” “Chúa” trước.", "Panggilan ibadah dan pujian. Yang terluka soal ayah boleh lebih dulu menyebut “Allah” atau “Tuhan.”"]},
        {"i": ["站 3 · L3 位置 2", "Stop 3 · L3 position 2", "Trạm 3 · L3 vị trí 2", "Stasiun 3 · L3 posisi 2"], "strong": ["我信我主耶穌基督：從降生到十架", "I believe in Jesus Christ our Lord: from birth to the cross", "Tôi tin Chúa Giê-xu Christ: từ giáng sinh đến thập tự", "Aku percaya kepada Yesus Kristus Tuhan kita: dari kelahiran sampai salib"], "p": ["第 4–9 步：祂為我來，也為我死。", "Steps 4–9: He came for me and died for me.", "Bước 4–9: Ngài đến vì tôi và chết vì tôi.", "Langkah 4–9: Ia datang bagiku dan mati bagiku."], "echoLab": ["主日回聲", "Sunday echo", "Tiếng vọng Chúa Nhật", "Gema Minggu"], "echo": ["聖餐。兒童班不細述酷刑，焦點是愛與拯救。", "Lord’s Supper. With children, skip graphic details; keep love and rescue central.", "Tiệc Thánh. Với trẻ em không mô tả cực hình; tập trung tình yêu và cứu chuộc.", "Perjamuan Kudus. Untuk anak, jangan detail penyiksaan; fokus kasih dan keselamatan."]},
        {"i": ["站 4 · L4 位置 2", "Stop 4 · L4 position 2", "Trạm 4 · L4 vị trí 2", "Stasiun 4 · L4 posisi 2"], "strong": ["復活、升天、再來與審判", "Resurrection, ascension, return and judgment", "Phục sinh, thăng thiên, tái lâm và phán xét", "Kebangkitan, kenaikan, kedatangan kembali dan penghakiman"], "p": ["第 10–15 步：祂復活了，祂還要再來。", "Steps 10–15: He rose; He will come again.", "Bước 10–15: Ngài đã sống lại; Ngài sẽ đến lại.", "Langkah 10–15: Ia bangkit; Ia akan datang kembali."], "echoLab": ["牧養界線", "Pastoral boundary", "Ranh giới mục vụ", "Batas penggembalaan"], "echo": ["主日就是復活的日子。再臨次序依所屬教會立場，不用末世恐嚇。", "Sunday is resurrection day. Timing of return follows your church’s stance—no end-times scare tactics.", "Chúa Nhật là ngày phục sinh. Thứ tự tái lâm theo lập trường hội thánh—không dùng sợ hãi tận thế.", "Hari Minggu adalah hari kebangkitan. Urutan kedatangan kembali mengikuti sikap gereja Anda—tanpa takut-takutan akhir zaman."]},
        {"i": ["站 5 · L5 位置 3", "Stop 5 · L5 position 3", "Trạm 5 · L5 vị trí 3", "Stasiun 5 · L5 posisi 3"], "strong": ["我信聖靈", "I believe in the Holy Spirit", "Tôi tin Đức Thánh Linh", "Aku percaya kepada Roh Kudus"], "p": ["第 16 步：同在、引導、結果子。", "Step 16: presence, guidance, fruit.", "Bước 16: hiện diện, dẫn dắt, kết quả.", "Langkah 16: hadir, menuntun, berbuah."], "echoLab": ["主日回聲", "Sunday echo", "Tiếng vọng Chúa Nhật", "Gema Minggu"], "echo": ["讀經前求光照。不設「必須有某種經歷」的門檻。", "Ask for light before Scripture. No gate that demands a certain experience.", "Trước khi đọc Kinh xin sự soi sáng. Không đặt ngưỡng “phải có trải nghiệm nào đó.”", "Minta terang sebelum membaca Alkitab. Tidak ada syarat “harus punya pengalaman tertentu.”"]},
        {"i": ["站 6 · L6 三角回顧", "Stop 6 · L6 Trinity review", "Trạm 6 · L6 ôn Ba Ngôi", "Stasiun 6 · L6 tinjauan Tritunggal"], "strong": ["三位一體：同一位神", "Trinity: one God", "Ba Ngôi: một Đức Chúa Trời", "Tritunggal: satu Allah"], "p": ["一位神，三個位格，同愛同工。", "One God, three persons, one love and work.", "Một Đức Chúa Trời, ba ngôi vị, cùng yêu cùng làm.", "Satu Allah, tiga pribadi, satu kasih dan pekerjaan."], "echoLab": ["牧養界線", "Pastoral boundary", "Ranh giới mục vụ", "Batas penggembalaan"], "echo": ["三一頌與祝福禱告。比喻都有限制；聽不懂不是信心小。", "Doxology and blessing. Analogies have limits; not understanding is not small faith.", "Ca Ba Ngôi và lời chúc phước. Ẩn dụ đều có giới hạn; không hiểu không phải đức tin nhỏ.", "Doxologi dan berkat. Analogi punya batas; tidak mengerti bukan iman kecil."]},
        {"i": ["站 7 · L7 位置 4", "Stop 7 · L7 position 4", "Trạm 7 · L7 vị trí 4", "Stasiun 7 · L7 posisi 4"], "strong": ["我信聖而公之教會", "I believe in the holy catholic church", "Tôi tin Hội Thánh thánh và công", "Aku percaya kepada gereja yang kudus dan am"], "p": ["第 17 步：教會是一家人，不是一棟樓。", "Step 17: the church is a family, not a building.", "Bước 17: hội thánh là một gia đình, không phải một tòa nhà.", "Langkah 17: gereja adalah keluarga, bukan gedung."], "echoLab": ["主日回聲", "Sunday echo", "Tiếng vọng Chúa Nhật", "Gema Minggu"], "echo": ["聚集、新人歡迎、洗禮。不排他，也不理想化。", "Gathering, welcome newcomers, baptism—neither exclusive nor idealized.", "Nhóm lại, chào người mới, báp têm—không loại trừ cũng không lý tưởng hóa.", "Berkumpul, sambut orang baru, baptisan—tidak eksklusif dan tidak diidealkan."]},
        {"i": ["站 8 · L8 位置 4", "Stop 8 · L8 position 4", "Trạm 8 · L8 vị trí 4", "Stasiun 8 · L8 posisi 4"], "strong": ["我信聖徒相通；我信罪得赦免", "I believe in the communion of saints; the forgiveness of sins", "Tôi tin sự thông công các thánh; tội được tha", "Aku percaya persekutuan orang kudus; pengampunan dosa"], "p": ["第 18–19 步：被接進群體，也被接進饒恕。", "Steps 18–19: welcomed into community and into forgiveness.", "Bước 18–19: được tiếp nhận vào cộng đồng và vào sự tha thứ.", "Langkah 18–19: diterima ke dalam komunitas dan ke dalam pengampunan."], "echoLab": ["牧養界線", "Pastoral boundary", "Ranh giới mục vụ", "Batas penggembalaan"], "echo": ["認罪與問安。饒恕不等於和好，安全優先。", "Confession and greeting. Forgiveness ≠ full reconciliation; safety first.", "Xưng tội và chào hỏi. Tha thứ không bằng hòa giải trọn; an toàn ưu tiên.", "Pengakuan dan salam. Pengampunan ≠ rekonsiliasi penuh; keamanan lebih dulu."]},
        {"i": ["站 9 · L9 位置 5", "Stop 9 · L9 position 5", "Trạm 9 · L9 vị trí 5", "Stasiun 9 · L9 posisi 5"], "strong": ["我信身體復活；我信永生。阿們", "I believe in the resurrection of the body; and the life everlasting. Amen", "Tôi tin sự sống lại của thân thể; sự sống đời đời. Amen", "Aku percaya kebangkitan tubuh; dan hidup yang kekal. Amin"], "p": ["第 20–22 步：盼望有身體、有將來。", "Steps 20–22: hope with a body and a future.", "Bước 20–22: hy vọng có thân thể và tương lai.", "Langkah 20–22: pengharapan dengan tubuh dan masa depan."], "echoLab": ["主日回聲", "Sunday echo", "Tiếng vọng Chúa Nhật", "Gema Minggu"], "echo": ["祝福與差遣。盼望不是逃離身體，而是更新受造。", "Blessing and sending. Hope is not escape from the body, but renewed creation.", "Chúc phước và sai phái. Hy vọng không phải trốn thân thể, mà là sự tạo nên được đổi mới.", "Berkat dan pengutusan. Pengharapan bukan melarikan diri dari tubuh, melainkan ciptaan yang dibarui."]},
        {"i": ["站 10 · L10 守住核心", "Stop 10 · L10 keep the core", "Trạm 10 · L10 giữ lõi", "Stasiun 10 · L10 jaga inti"], "strong": ["守住核心：可傳、可辯、可活", "Keep the core: pass on, explain, live", "Giữ lõi: truyền được, giải thích được, sống được", "Jaga inti: bisa diteruskan, dijelaskan, dijalani"], "p": ["把十站收成一生可跟做的認信節奏。", "Gather ten stops into a lifelong confessing rhythm you can follow.", "Gom mười trạm thành nhịp xưng tín cả đời có thể theo.", "Kumpulkan sepuluh stasiun menjadi ritme pengakuan seumur hidup yang bisa diikuti."], "echoLab": ["牧養回聲", "Pastoral echo", "Tiếng vọng mục vụ", "Gema penggembalaan"], "echo": ["不是辯論賽獎盃，是一起說「我信」的踏實。", "Not a debate trophy—steadiness in saying “I believe” together.", "Không phải cúp tranh luận—sự vững vàng khi cùng nói “Tôi tin.”", "Bukan piala debat—keteguhan saat bersama berkata “Aku percaya.”"]},
    ],
    "say": ["我信", "I believe", "Tôi tin", "Aku percaya"],
    "checksH2": ["過關怎麼驗", "How to check progress", "Cách kiểm tra tiến độ", "Cara cek kemajuan"],
    "checks": [
        {"b": ["全貌", "Overview", "Toàn cảnh", "Ikhtisar"], "p": ["能指出五個位置與「我信」的節奏，不必一次背完 22 步。", "Can point to five positions and the “I believe” rhythm—no need to memorize all 22 steps at once.", "Chỉ được năm vị trí và nhịp “Tôi tin”—không cần thuộc hết 22 bước một lần.", "Bisa menunjuk lima posisi dan ritme “Aku percaya”—tidak perlu hafal 22 langkah sekaligus."]},
        {"b": ["界線", "Boundary", "Ranh giới", "Batas"], "p": ["能說出至少兩條牧養界線（如不恐嚇、饒恕≠和好）。", "Can name at least two pastoral boundaries (e.g., no scare tactics; forgiveness ≠ full reconciliation).", "Nói được ít nhất hai ranh giới mục vụ (vd. không đe dọa; tha thứ ≠ hòa giải trọn).", "Bisa menyebut setidaknya dua batas penggembalaan (mis. tanpa takut-takutan; pengampunan ≠ rekonsiliasi penuh)."]},
        {"b": ["主日", "Sunday", "Chúa Nhật", "Minggu"], "p": ["能把「我信」連到主日敬拜的一環，而不是只在課堂背誦。", "Can connect “I believe” to one part of Sunday worship—not only classroom recital.", "Nối được “Tôi tin” với một phần thờ phượng Chúa Nhật—không chỉ học thuộc trong lớp.", "Bisa menghubungkan “Aku percaya” ke satu bagian ibadah Minggu—bukan hanya hafalan di kelas."]},
    ],
}
DATA["t3"]["axis"] = AXIS4
DATA["t3"]["axisHere"] = 2
DATA["t3"]["axisK"] = ["門徒塑造軸線 · 你在第三站", "Disciple pathway · you are at station 3", "Trục môn đồ · bạn ở trạm 3", "Jalur murid · Anda di stasiun 3"]

DATA["t4"] = {
    "k": ["支點 4 · 屬靈軍裝 · 榮美軍裝（10 課）", "Pillar 4 · Spiritual armor · Armor of glory (10 lessons)", "Trụ 4 · Áo giáp thuộc linh · Giáp vinh hiển (10 bài)", "Pilar 4 · Perlengkapan rohani · Perlengkapan kemuliaan (10 pelajaran)"],
    "h1": [
        "靠主站穩，穿上基督——像消防員一樣，站得住、救得了人",
        "Stand firm in the Lord, put on Christ—like firefighters: stand and rescue",
        "Đứng vững trong Chúa, mặc lấy Đấng Christ—như lính cứu hỏa: đứng được và cứu được người",
        "Berdiri teguh di Tuhan, kenakan Kristus—seperti petugas pemadam: berdiri dan menolong",
    ],
    "p": [
        "屬靈爭戰不是鬥人。這一柱做成穿戴架：先靠主站穩（L1）→ 照身體次序由頭到手穿上六件（L2–L7，五件守、一件攻）→ 收成一生的操練（L8–L10）。每件都走四層：部位 → 裝備 → 材料 → 基督。",
        "Spiritual warfare is not fighting people. This pillar is an armor rack: stand in the Lord first (L1) → put on six pieces head-to-hand (L2–L7; five defend, one attack) → form lifelong practice (L8–L10). Each piece has four layers: body part → gear → material → Christ.",
        "Chiến trận thuộc linh không phải đánh người. Trụ này là giá trang bị: đứng vững trong Chúa trước (L1) → mặc sáu món từ đầu đến tay (L2–L7; năm món giữ, một món tấn công) → thành luyện tập cả đời (L8–L10). Mỗi món có bốn lớp: bộ phận → trang bị → chất liệu → Đấng Christ.",
        "Peperangan rohani bukan bertarung dengan orang. Pilar ini adalah rak perlengkapan: berdiri di Tuhan dulu (L1) → kenakan enam bagian dari kepala ke tangan (L2–L7; lima menjaga, satu menyerang) → membentuk latihan seumur hidup (L8–L10). Tiap bagian empat lapisan: bagian tubuh → perlengkapan → bahan → Kristus.",
    ],
    "lens": [
        ["⏱ 今天 3 分鐘：看三段標題就夠", "⏱ 3 minutes: three section titles are enough", "⏱ 3 phút: chỉ cần xem ba tiêu đề đoạn", "⏱ 3 menit: cukup tiga judul bagian"],
        ["小白：每件的「今天怎麼檢查」", "Beginner: each piece’s “check today”", "Người mới: “hôm nay kiểm tra gì” của từng món", "Pemula: “cek hari ini” tiap bagian"],
        ["時間少：5 週濃縮版（見下方課文）", "Short on time: 5-week condensed track (below)", "Ít thời gian: lộ trình 5 tuần rút gọn (bên dưới)", "Waktu terbatas: jalur 5 minggu ringkas (di bawah)"],
    ],
    "ctaMain": ["▶ 先站穩：開 L1", "▶ Stand first: open L1", "▶ Đứng vững trước: mở L1", "▶ Berdiri dulu: buka L1"],
    "ctaGhost": ["看穿戴三段", "See three armor stages", "Xem ba đoạn trang bị", "Lihat tiga tahap perlengkapan"],
    "warn": [
        "門口護欄：精神疾病與創傷請轉介；兒童用「站穩、穿好、跟耶穌」——不用驚嚇取得順服。",
        "Doorway guardrail: refer mental illness and trauma; with children use “stand, put on, follow Jesus”—never scare into obedience.",
        "Lan can cửa: chuyển bệnh tâm thần và tổn thương; với trẻ dùng “đứng vững, mặc tốt, theo Chúa Giê-xu”—không dùng sợ hãi để vâng lời.",
        "Pagar pintu: rujuk penyakit mental dan trauma; untuk anak gunakan “berdiri, kenakan, ikut Yesus”—jangan menakut-nakuti agar taat.",
    ],
    "mapH2": [
        "流動：站穩 → 由頭到手 → 收成習慣",
        "Flow: stand firm → head to hand → lifelong habit",
        "Luồng: đứng vững → từ đầu đến tay → thành thói quen",
        "Alur: berdiri teguh → kepala ke tangan → kebiasaan seumur hidup",
    ],
    "hint": [
        "這不是過橋，也不是進屋子或爬階梯。這是消防員出勤前的裝備架。10 課都已開放，可依序走，也可用 5 週濃縮版。",
        "This is not a bridge, a house, or a stairway. It is a firefighter’s pre-call gear rack. All 10 lessons are open—go in order or use the 5-week track.",
        "Đây không phải cầu, nhà, hay bậc thang. Đây là giá trang bị trước khi lính cứu hỏa xuất phát. Cả 10 bài đã mở—đi theo thứ tự hoặc lộ trình 5 tuần.",
        "Ini bukan jembatan, rumah, atau tangga. Ini rak perlengkapan sebelum petugas pemadam berangkat. Ke-10 pelajaran sudah terbuka—urut atau jalur 5 minggu.",
    ],
    "stage1Num": ["第 1 段", "Stage 1", "Đoạn 1", "Bagian 1"],
    "stage1H3": ["底座：雙腳站穩", "Base: both feet stand firm", "Đế: hai chân đứng vững", "Dasar: kedua kaki berdiri teguh"],
    "stage1Pad": ["先靠主、倚賴祂的大能大力\n——爭戰的對象不是人", "First rely on the Lord and His mighty power\n—the fight is not against people", "Trước hết nương Chúa và quyền năng lớn của Ngài\n—đối tượng chiến trận không phải người", "Lebih dulu bersandar pada Tuhan dan kuasa-Nya yang besar\n—lawan perang bukan manusia"],
    "stage1A": ["開 L1 站穩／全套 7 步", "Open L1 stand / full 7 steps", "Mở L1 đứng vững / trọn 7 bước", "Buka L1 berdiri / 7 langkah penuh"],
    "stage2Num": ["第 2 段", "Stage 2", "Đoạn 2", "Bagian 2"],
    "stage2H3": ["穿戴架：由頭到手六件（五件守、一件攻）", "Armor rack: six pieces head to hand (five defend, one attack)", "Giá trang bị: sáu món từ đầu đến tay (năm giữ, một tấn công)", "Rak perlengkapan: enam bagian kepala ke tangan (lima menjaga, satu menyerang)"],
    "pieces": [
        {"n": ["L2 · 頭 · 第 1 步", "L2 · head · step 1", "L2 · đầu · bước 1", "L2 · kepala · langkah 1"], "strong": ["救恩頭盔", "Helmet of salvation", "Mũ cứu rỗi", "Ketopong keselamatan"], "where": ["守住：思想與身份", "Guard: mind and identity", "Giữ: tư tưởng và thân phận", "Jaga: pikiran dan identitas"], "chk": ["今天檢查：被比較時，記得「在基督裡我不再被定罪」嗎？", "Check today: when compared, remember “in Christ I am no longer condemned”?", "Hôm nay kiểm: khi bị so sánh, nhớ “trong Đấng Christ tôi không còn bị kết án”?", "Cek hari ini: saat dibandingkan, ingat “di dalam Kristus aku tidak lagi dihukum”?"]},
        {"n": ["L3 · 胸 · 第 2 步", "L3 · chest · step 2", "L3 · ngực · bước 2", "L3 · dada · langkah 2"], "strong": ["公義護心鏡", "Breastplate of righteousness", "Giáp che ngực công chính", "Baju zirah kebenaran"], "where": ["守住：心與良心", "Guard: heart and conscience", "Giữ: lòng và lương tâm", "Jaga: hati dan nurani"], "chk": ["今天檢查：被冤枉或自責時，靠基督的義還是靠表現？", "Check today: when wronged or self-blaming, rest on Christ’s righteousness or performance?", "Hôm nay kiểm: khi bị oan hoặc tự trách, dựa vào sự công chính của Đấng Christ hay thành tích?", "Cek hari ini: saat difitnah atau menyalahkan diri, bersandar pada kebenaran Kristus atau performa?"]},
        {"n": ["L4 · 腰 · 第 3 步", "L4 · waist · step 3", "L4 · lưng · bước 3", "L4 · pinggang · langkah 3"], "strong": ["真理腰帶", "Belt of truth", "Đai lẽ thật", "Ikat pinggang kebenaran"], "where": ["繫緊：整套裝備", "Tighten: the whole set", "Thắt chặt: cả bộ trang bị", "Kencangkan: seluruh set"], "chk": ["今天檢查：人情壓力下，有沒有一句話要說實話？", "Check today: under people-pressure, is there one sentence that needs truth?", "Hôm nay kiểm: dưới áp lực tình cảm, có câu nào cần nói thật?", "Cek hari ini: di bawah tekanan relasi, adakah satu kalimat yang perlu jujur?"]},
        {"n": ["L5 · 腳 · 第 4 步", "L5 · feet · step 4", "L5 · chân · bước 4", "L5 · kaki · langkah 4"], "strong": ["平安福音鞋", "Gospel shoes of peace", "Giày Phúc Âm bình an", "Kasut Injil damai"], "where": ["站穩：衝突中的腳步", "Stand: steps in conflict", "Đứng vững: bước chân trong xung đột", "Berdiri: langkah dalam konflik"], "chk": ["今天檢查：有沒有一個人要主動問安、和好？", "Check today: is there one person to greet or make peace with?", "Hôm nay kiểm: có ai cần chủ động chào hỏi, hòa giải?", "Cek hari ini: adakah satu orang untuk disapa atau didamaikan?"]},
        {"n": ["L6 · 左手 · 第 5 步", "L6 · left hand · step 5", "L6 · tay trái · bước 5", "L6 · tangan kiri · langkah 5"], "strong": ["信心盾牌", "Shield of faith", "Thuẫn đức tin", "Perisai iman"], "where": ["擋住：突然的打擊與謠言", "Block: sudden blows and rumors", "Chặn: đòn bất ngờ và tin đồn", "Tahan: pukulan tiba-tiba dan gosip"], "chk": ["今天檢查：手上有沒有一句應許可舉？", "Check today: do you have one promise ready to lift?", "Hôm nay kiểm: trong tay có lời hứa nào sẵn sàng giơ lên?", "Cek hari ini: adakah satu janji siap diangkat?"]},
        {"n": ["L7 · 右手 · 第 6 步", "L7 · right hand · step 6", "L7 · tay phải · bước 6", "L7 · tangan kanan · langkah 6"], "strong": ["聖靈寶劍", "Sword of the Spirit", "Gươm Thánh Linh", "Pedang Roh"], "where": ["回應：謊言與試探（不是人）", "Reply: lies and temptation (not people)", "Đáp: lời dối và cám dỗ (không phải người)", "Menjawab: dusta dan pencobaan (bukan orang)"], "chk": ["今天檢查：有沒有一句經文真的會用、用得溫柔？", "Check today: is there one verse you can truly use—gently?", "Hôm nay kiểm: có câu Kinh nào thật sự dùng được—một cách dịu dàng?", "Cek hari ini: adakah satu ayat yang benar-benar dipakai—dengan lembut?"]},
    ],
    "stage3Num": ["第 3 段", "Stage 3", "Đoạn 3", "Bagian 3"],
    "stage3H3": ["收成一生的操練：L8–L10", "Lifelong practice: L8–L10", "Luyện tập cả đời: L8–L10", "Latihan seumur hidup: L8–L10"],
    "pieces2": [
        {"n": ["L8 · 全套 · 經文次序", "L8 · full set · Scripture order", "L8 · cả bộ · thứ tự Kinh Thánh", "L8 · set penuh · urutan Alkitab"], "strong": ["互補與破口診斷", "Complement & breach diagnosis", "Bổ sung & chẩn đoán chỗ hở", "Saling melengkapi & diagnosis celah"], "where": ["補位：六件彼此扣住", "Cover: six pieces lock together", "Bù chỗ: sáu món khóa vào nhau", "Menutup: enam bagian saling mengunci"], "chk": ["今天檢查：六件破口診斷表裡，我最想補的是哪一件？", "Check today: which of the six breach items do I most want to mend?", "Hôm nay kiểm: trong bảng chẩn đoán sáu món, món nào tôi muốn vá nhất?", "Cek hari ini: di tabel diagnosis enam bagian, mana yang paling ingin saya perbaiki?"]},
        {"n": ["L9 · 雙手合十 · 第 7 步", "L9 · folded hands · step 7", "L9 · hai tay chắp · bước 7", "L9 · tangan terlipat · langkah 7"], "strong": ["靠聖靈禱告與群體軍裝", "Pray in the Spirit & corporate armor", "Cầu nguyện trong Thánh Linh & giáp cộng đồng", "Berdoa dalam Roh & perlengkapan bersama"], "where": ["同行：不再孤軍作戰", "Together: no lone-wolf fighting", "Đồng hành: không chiến đấu một mình", "Bersama: bukan berperang sendirian"], "chk": ["今天檢查：我為誰禱告了？誰可以扶我的手？", "Check today: whom did I pray for? Who can steady my hand?", "Hôm nay kiểm: tôi cầu nguyện cho ai? Ai có thể nâng tay tôi?", "Cek hari ini: untuk siapa saya berdoa? Siapa yang bisa menopang tangan saya?"]},
        {"n": ["L10 · 全套 · 一生", "L10 · full set · lifelong", "L10 · cả bộ · cả đời", "L10 · set penuh · seumur hidup"], "strong": ["一生的穿戴操練", "Lifelong putting-on practice", "Luyện mặc cả đời", "Latihan mengenakan seumur hidup"], "where": ["持守：斷了就回來", "Hold: if broken, return", "Giữ: đứt thì quay lại", "Bertahan: jika putus, kembali"], "chk": ["今天檢查：全套 7 步做了嗎？斷了就從第 0 步重新開始。", "Check today: did you do all 7 steps? If broken, restart from step 0.", "Hôm nay kiểm: đã làm đủ 7 bước? Đứt thì bắt đầu lại từ bước 0.", "Cek hari ini: sudah 7 langkah? Jika putus, mulai lagi dari langkah 0."]},
    ],
    "checksH2": ["過關怎麼驗", "How to check progress", "Cách kiểm tra tiến độ", "Cara cek kemajuan"],
    "checks": [
        {"b": ["順序", "Order", "Thứ tự", "Urutan"], "p": ["能照身體次序（頭、胸、腰、腳、左手、右手）做完 7 步，並說「先靠主站穩，再穿戴」。", "Can finish 7 steps in body order (head, chest, waist, feet, left hand, right hand) and say “stand in the Lord first, then put on.”", "Làm xong 7 bước theo thứ tự thân thể (đầu, ngực, lưng, chân, tay trái, tay phải) và nói “đứng vững trong Chúa trước, rồi mới mặc.”", "Bisa menyelesaikan 7 langkah sesuai urutan tubuh (kepala, dada, pinggang, kaki, tangan kiri, tangan kanan) dan berkata “berdiri di Tuhan dulu, baru kenakan.”"]},
        {"b": ["一件一用", "One piece, one use", "Một món một dụng", "Satu bagian, satu pakai"], "p": ["六件各能對應一個生活檢核，並說出它的材料與基督的關係。", "Each of the six maps to one life check, and you can name its material and link to Christ.", "Sáu món mỗi món một kiểm tra đời sống, và nói được chất liệu cùng liên hệ với Đấng Christ.", "Enam bagian masing-masing punya cek hidup, dan Anda bisa menyebut bahan serta kaitannya dengan Kristus."]},
        {"b": ["不鬥人", "Not fighting people", "Không đánh người", "Bukan bertarung dengan orang"], "p": ["能說出「五件守、一件攻；攻的是謊言，不是人」，並寫下早晨／遇壓力時的短流程，實際用一週。", "Can say “five defend, one attack; attack lies, not people,” write a morning/pressure micro-flow, and use it for a week.", "Nói được “năm món giữ, một món tấn công; tấn công lời dối, không phải người,” viết quy trình ngắn buổi sáng/khi áp lực, và dùng một tuần.", "Bisa berkata “lima menjaga, satu menyerang; serang dusta, bukan orang,” tulis alur pendek pagi/tekanan, dan pakai seminggu."]},
    ],
}
DATA["t4"]["axis"] = AXIS4
DATA["t4"]["axisHere"] = 3
DATA["t4"]["axisK"] = ["門徒塑造軸線 · 你在第四站", "Disciple pathway · you are at station 4", "Trục môn đồ · bạn ở trạm 4", "Jalur murid · Anda di stasiun 4"]

JS_HEAD = r'''/* Bible100 Four Treasures — offline landing i18n (zh-Hant/en/vi/id). AI draft for non-zh. Zero fetch. */
(function (global) {
  "use strict";
  var LANGS = ["zh-Hant", "en", "vi", "id"];
  var IDX = { "zh-Hant": 0, en: 1, vi: 2, id: 3 };
  var DATA = '''

JS_TAIL = r''';

  function li(lang) {
    return IDX[lang] != null ? IDX[lang] : 0;
  }

  function pick(arr, lang) {
    if (!arr) return "";
    if (typeof arr === "string") return arr;
    var i = li(lang);
    return arr[i] != null && arr[i] !== "" ? arr[i] : arr[0] || "";
  }

  function setText(el, text) {
    if (!el) return;
    el.textContent = text;
  }

  function setHtml(el, html) {
    if (!el) return;
    el.innerHTML = html;
  }

  function ensureAiNote(lang) {
    var note = pick(DATA.common.aiNote, lang);
    var bar = document.getElementById("b100LandingAiNote");
    if (!note) {
      if (bar) bar.hidden = true;
      return;
    }
    if (!bar) {
      bar = document.createElement("p");
      bar.id = "b100LandingAiNote";
      bar.style.cssText = "margin:0 0 10px;font-size:12px;font-weight:800;color:#9a3412;background:#fff7ed;border:1px solid #fdba74;border-radius:999px;padding:4px 10px;display:inline-block;";
      var host = document.getElementById("b100T4LandingChrome");
      if (host && host.parentNode) host.parentNode.insertBefore(bar, host.nextSibling);
      else (document.querySelector(".wrap") || document.body).insertBefore(bar, (document.querySelector(".wrap") || document.body).firstChild);
    }
    bar.hidden = false;
    bar.textContent = note;
  }

  function patchReadingSummary(lang) {
    var det = document.querySelector("details.b100-reading > summary");
    if (!det) return;
    var titleSpan = det.querySelector("span:not(.b100r-meta)");
    if (!titleSpan) return;
    if (!titleSpan.getAttribute("data-b100-zh")) {
      titleSpan.setAttribute("data-b100-zh", titleSpan.innerHTML);
    }
    if (lang === "zh-Hant") {
      titleSpan.innerHTML = titleSpan.getAttribute("data-b100-zh");
    } else {
      titleSpan.textContent = pick(DATA.common.readingTitleForeign, lang);
    }
  }

  function applyAxis(pack, lang) {
    var nav = document.querySelector("nav.axis");
    if (!nav || !pack.axis) return;
    var k = nav.querySelector(".axis-k");
    if (k && pack.axisK) setText(k, pick(pack.axisK, lang));
    var here = pack.axisHere != null ? pack.axisHere : -1;
    var items = nav.querySelectorAll("ol > li");
    for (var i = 0; i < items.length && i < pack.axis.length; i++) {
      var row = pack.axis[i];
      var b = items[i].querySelector("b");
      var s = items[i].querySelector("span");
      if (b) setText(b, pick(row.b, lang));
      if (s) setText(s, pick(i === here ? row.s : row.sOther, lang));
    }
    var why = nav.querySelector(".axis-why");
    if (why && pack.axisWhy) setText(why, pick(pack.axisWhy, lang));
  }

  function applyChecks(pack, lang) {
    if (!pack.checks) return;
    var h2s = document.querySelectorAll("h2");
    for (var h = 0; h < h2s.length; h++) {
      if (/過關|How to check|Cách kiểm|Cara cek|progress/i.test(h2s[h].textContent) || h2s[h].textContent.indexOf("過關") >= 0) {
        if (pack.checksH2) {
          var small = h2s[h].querySelector("small");
          setText(h2s[h], pick(pack.checksH2, lang));
          // drop nested small when fully replaced
        }
        break;
      }
    }
    // Prefer checks after B100-READING
    var blocks = document.querySelectorAll(".checks");
    var box = blocks.length ? blocks[blocks.length - 1] : null;
    if (!box) return;
    var arts = box.querySelectorAll("article");
    for (var i = 0; i < arts.length && i < pack.checks.length; i++) {
      var b = arts[i].querySelector("b");
      var p = arts[i].querySelector("p");
      if (b) setText(b, pick(pack.checks[i].b, lang));
      if (p) setText(p, pick(pack.checks[i].p, lang));
    }
  }

  function applyHub(lang) {
    var pack = DATA.hub;
    var intro = document.querySelector(".axis-intro");
    if (intro) {
      setText(intro.querySelector(".k"), pick(pack.k, lang));
      setText(intro.querySelector("h1"), pick(pack.h1, lang));
      setText(intro.querySelector(".lead"), pick(pack.lead, lang));
      setText(intro.querySelector(".formula"), pick(pack.formula, lang));
      var hint = intro.querySelector(".pillars-head .hint");
      if (hint) setText(hint, pick(pack.axisHint, lang));
      var btn = document.getElementById("pillarsToggle");
      if (btn) {
        var list = document.getElementById("pillarsList");
        var open = true;
        if (list) {
          var nodes = list.querySelectorAll("details");
          open = true;
          for (var i = 0; i < nodes.length; i++) if (!nodes[i].open) open = false;
        }
        setText(btn, pick(open ? pack.pillarsToggleOpen : pack.pillarsToggleClosed, lang));
      }
      var tips = intro.querySelector(".tips");
      if (tips) {
        setText(tips.querySelector("h3"), pick(pack.tipsTitle, lang));
        var lis = tips.querySelectorAll("ol > li");
        for (var t = 0; t < lis.length && t < pack.tips.length; t++) setText(lis[t], pick(pack.tips[t], lang));
        setText(tips.querySelector(".guard"), pick(pack.guard, lang));
      }
      var sums = intro.querySelectorAll("#pillarsList > details > summary");
      for (var s = 0; s < sums.length && s < pack.pillarSummaries.length; s++) {
        var tag = sums[s].querySelector(".tag");
        var tagHtml = tag ? tag.outerHTML + " " : "";
        sums[s].innerHTML = tagHtml + pick(pack.pillarSummaries[s], lang);
      }
    }
    var track = document.querySelectorAll(".axis-track a");
    for (var a = 0; a < track.length && a < pack.axis.length; a++) {
      var n = track[a].querySelector(".n");
      var strong = track[a].querySelector("strong");
      var span = track[a].querySelector("span:not(.n)");
      if (n) setText(n, pick(pack.axis[a].n, lang));
      if (strong) setText(strong, pick(pack.axis[a].strong, lang));
      if (span) setText(span, pick(pack.axis[a].span, lang));
    }
    var pulse = document.querySelector(".pulse");
    if (pulse) {
      setText(pulse.querySelector(".k"), pick(pack.pulseK, lang));
      setText(pulse.querySelector("h2"), pick(pack.pulseH2, lang));
      setText(pulse.querySelector("p"), pick(pack.pulseP, lang));
      var mins = pulse.querySelectorAll(".minute span");
      for (var m = 0; m < mins.length && m < pack.minute.length; m++) setText(mins[m], pick(pack.minute[m], lang));
    }
    var doors = document.querySelectorAll(".doors .door");
    for (var d = 0; d < doors.length && d < pack.doors.length; d++) {
      var body = doors[d].querySelector(".body");
      if (!body) continue;
      setText(body.querySelector(".meta"), pick(pack.doors[d].meta, lang));
      setText(body.querySelector("h3"), pick(pack.doors[d].h3, lang));
      setText(body.querySelector(".sub"), pick(pack.doors[d].sub, lang));
      setText(body.querySelector(".need"), pick(pack.doors[d].need, lang));
      setText(body.querySelector(".axis"), pick(pack.doors[d].axis, lang));
      setText(body.querySelector(".go"), pick(pack.doors[d].go, lang));
    }
    var ap = document.querySelector("details.action-panorama > summary");
    if (ap) setText(ap, pick(pack.actionSum, lang));
    var th = document.querySelector(".theater h3");
    if (th) setText(th, pick(pack.theaterH3, lang));
    var scenes = document.querySelectorAll(".theater .scene");
    for (var sc = 0; sc < scenes.length && sc < pack.scenes.length; sc++) {
      setText(scenes[sc].querySelector(".tag"), pick(pack.scenes[sc].tag, lang));
      setText(scenes[sc].querySelector("p"), pick(pack.scenes[sc].p, lang));
      setText(scenes[sc].querySelector("a"), pick(pack.scenes[sc].a, lang));
    }
    var how = document.querySelector(".how h3");
    if (how) setText(how, pick(pack.howH3, lang));
    var cap = document.querySelector("#t4OverviewSlot .cap, .b100-t4-panorama .cap");
    if (cap) setText(cap, pick(pack.panoramaCap, lang));
  }

  function applyT1(lang) {
    var pack = DATA.t1;
    var top = document.querySelector("header.top");
    if (top) {
      setText(top.querySelector(".k"), pick(pack.k, lang));
      setText(top.querySelector("h1"), pick(pack.h1, lang));
      setText(top.querySelector("p"), pick(pack.p, lang));
      var lens = top.querySelectorAll(".lens span");
      for (var i = 0; i < lens.length && i < pack.lens.length; i++) setText(lens[i], pick(pack.lens[i], lang));
      var main = top.querySelector(".cta .btn-main");
      var ghost = top.querySelector(".cta .btn-ghost");
      if (main) setText(main, pick(pack.ctaMain, lang));
      if (ghost) setText(ghost, pick(pack.ctaGhost, lang));
    }
    applyAxis(pack, lang);
    var hs = document.querySelectorAll("h2");
    for (var hi = 0; hi < hs.length; hi++) {
      if (/過福音橋|Gospel Bridge|Cầu Phúc Âm|Jembatan Injil/.test(hs[hi].textContent)) setText(hs[hi], pick(pack.mapH2, lang));
    }
    var hint = document.querySelector("p.hint");
    if (hint) setText(hint, pick(pack.hint, lang));
    var start = document.querySelector(".bank.start");
    if (start) {
      var small = start.querySelector("small");
      start.childNodes[0].textContent = pick(pack.bankStart, lang);
      if (small) small.innerHTML = pick(pack.bankStartSmall, lang).replace(/\n/g, "<br>");
    }
    var end = document.querySelector(".bank.end");
    if (end) {
      var small2 = end.querySelector("small");
      end.childNodes[0].textContent = pick(pack.bankEnd, lang);
      if (small2) small2.innerHTML = pick(pack.bankEndSmall, lang).replace(/\n/g, "<br>");
    }
    var piers = document.querySelectorAll("#bridge .pier");
    for (var p = 0; p < piers.length && p < pack.piers.length; p++) {
      setText(piers[p].querySelector("strong"), pick(pack.piers[p].lab, lang));
      setText(piers[p].querySelector("em"), pick(pack.piers[p].em, lang));
    }
    // pier panel: panels stored flat groups of 3
    var panels = [];
    for (var g = 0; g < pack.pierPanels.length; g += 3) {
      panels.push([pick(pack.pierPanels[g], lang), pick(pack.pierPanels[g + 1], lang), pick(pack.pierPanels[g + 2], lang)]);
    }
    global.__b100T1PierPanels = panels;
    var active = 0;
    piers.forEach(function (el, idx) { if (el.classList.contains("on")) active = idx; });
    var k = document.getElementById("ppK");
    var d = document.getElementById("ppDo");
    var w = document.getElementById("ppWalk");
    var go = document.getElementById("ppGo");
    if (panels[active]) {
      if (k) setText(k, panels[active][0]);
      if (d) setText(d, panels[active][1]);
      if (w) setText(w, panels[active][2]);
    }
    if (go) setText(go, pick(pack.goLesson, lang));
    var walkLab = document.querySelector(".pp-walk b");
    if (walkLab) setText(walkLab, pick(pack.walkLabel, lang));
    applyChecks(pack, lang);
  }

  function applyT2(lang) {
    var pack = DATA.t2;
    var top = document.querySelector("header.top");
    if (top) {
      setText(top.querySelector(".k"), pick(pack.k, lang));
      var h1 = top.querySelector("h1");
      if (h1) setText(h1, pick(pack.h1, lang));
      var ps = top.querySelectorAll("p");
      if (ps[0]) setText(ps[0], pick(pack.p, lang));
      var motto = top.querySelector(".motto");
      if (motto) setText(motto, pick(pack.motto, lang));
      var lens = top.querySelectorAll(".lens span");
      for (var i = 0; i < lens.length && i < pack.lens.length; i++) setText(lens[i], pick(pack.lens[i], lang));
      var main = top.querySelector(".cta .btn-main");
      var ghost = top.querySelector(".cta .btn-ghost");
      if (main) setText(main, pick(pack.ctaMain, lang));
      if (ghost) setText(ghost, pick(pack.ctaGhost, lang));
    }
    applyAxis(pack, lang);
    var hs = document.querySelectorAll("h2");
    for (var hi = 0; hi < hs.length; hi++) {
      if (/流動|Flow|Luồng|Alur/.test(hs[hi].textContent)) setText(hs[hi], pick(pack.mapH2, lang));
    }
    var hint = document.querySelector("p.hint");
    if (hint) setText(hint, pick(pack.hint, lang));
    var pt = document.querySelector(".plan .title");
    if (pt) setText(pt, pick(pack.planTitle, lang));
    var rooms = document.querySelectorAll(".plan .room");
    for (var r = 0; r < rooms.length && r < pack.rooms.length; r++) {
      var row = pack.rooms[r];
      setText(rooms[r].querySelector(".who"), pick(row.who, lang));
      var h3 = rooms[r].querySelector("h3");
      if (h3) setText(h3, pick(row.h3, lang));
      setText(rooms[r].querySelector(".job"), pick(row.job, lang));
      setText(rooms[r].querySelector(".symptom"), pick(row.symptom, lang));
      setText(rooms[r].querySelector(".worship"), pick(row.worship, lang));
      setText(rooms[r].querySelector(".lessons"), pick(row.lessons, lang));
      var dw = rooms[r].querySelector(".doorway");
      if (dw && pick(row.door, lang)) setText(dw, pick(row.door, lang));
    }
    applyChecks(pack, lang);
  }

  function applyT3(lang) {
    var pack = DATA.t3;
    var top = document.querySelector("header.top");
    if (top) {
      setText(top.querySelector(".k"), pick(pack.k, lang));
      setText(top.querySelector("h1"), pick(pack.h1, lang));
      setText(top.querySelector("p"), pick(pack.p, lang));
      var lens = top.querySelectorAll(".lens span");
      for (var i = 0; i < lens.length && i < pack.lens.length; i++) setText(lens[i], pick(pack.lens[i], lang));
      var main = top.querySelector(".cta .btn-main");
      var ghost = top.querySelector(".cta .btn-ghost");
      if (main) setText(main, pick(pack.ctaMain, lang));
      if (ghost) setText(ghost, pick(pack.ctaGhost, lang));
    }
    applyAxis(pack, lang);
    var calm = document.querySelector("p.calm");
    if (calm) setText(calm, pick(pack.calm, lang));
    var hs = document.querySelectorAll("h2");
    for (var hi = 0; hi < hs.length; hi++) {
      if (/流動|Flow|Luồng|Alur|認信路|Creed Path/.test(hs[hi].textContent)) setText(hs[hi], pick(pack.mapH2, lang));
    }
    var hint = document.querySelector("p.hint");
    if (hint) setText(hint, pick(pack.hint, lang));
    var stations = document.querySelectorAll(".spine .station");
    for (var s = 0; s < stations.length && s < pack.stations.length; s++) {
      var st = pack.stations[s];
      var credo = stations[s].querySelector(".credo");
      var echo = stations[s].querySelector(".echo");
      if (credo) {
        setText(credo.querySelector(".i"), pick(st.i, lang));
        setText(credo.querySelector("strong"), pick(st.strong, lang));
        setText(credo.querySelector(".say"), pick(pack.say, lang));
        setText(credo.querySelector("p"), pick(st.p, lang));
      }
      if (echo) {
        setText(echo.querySelector(".lab"), pick(st.echoLab, lang));
        setText(echo.querySelector("p"), pick(st.echo, lang));
      }
    }
    applyChecks(pack, lang);
  }

  function applyT4(lang) {
    var pack = DATA.t4;
    var top = document.querySelector("header.top");
    if (top) {
      setText(top.querySelector(".k"), pick(pack.k, lang));
      setText(top.querySelector("h1"), pick(pack.h1, lang));
      setText(top.querySelector("p"), pick(pack.p, lang));
      var lens = top.querySelectorAll(".lens span");
      for (var i = 0; i < lens.length && i < pack.lens.length; i++) setText(lens[i], pick(pack.lens[i], lang));
      var main = top.querySelector(".cta .btn-main");
      var ghost = top.querySelector(".cta .btn-ghost");
      if (main) setText(main, pick(pack.ctaMain, lang));
      if (ghost) setText(ghost, pick(pack.ctaGhost, lang));
    }
    applyAxis(pack, lang);
    var warn = document.querySelector("p.warn");
    if (warn) setText(warn, pick(pack.warn, lang));
    var hs = document.querySelectorAll("h2");
    for (var hi = 0; hi < hs.length; hi++) {
      if (/流動|Flow|Luồng|Alur|站穩/.test(hs[hi].textContent)) setText(hs[hi], pick(pack.mapH2, lang));
    }
    var hint = document.querySelector("p.hint");
    if (hint) setText(hint, pick(pack.hint, lang));
    var stages = document.querySelectorAll("#stages .stage");
    if (stages[0]) {
      setText(stages[0].querySelector(".num"), pick(pack.stage1Num, lang));
      setText(stages[0].querySelector("h3"), pick(pack.stage1H3, lang));
      setHtml(stages[0].querySelector(".pad"), pick(pack.stage1Pad, lang).replace(/\n/g, "<br>"));
      setText(stages[0].querySelector("a"), pick(pack.stage1A, lang));
    }
    if (stages[1]) {
      setText(stages[1].querySelector(".num"), pick(pack.stage2Num, lang));
      setText(stages[1].querySelector("h3"), pick(pack.stage2H3, lang));
      var pcs = stages[1].querySelectorAll(".piece");
      for (var p = 0; p < pcs.length && p < pack.pieces.length; p++) {
        setText(pcs[p].querySelector(".n"), pick(pack.pieces[p].n, lang));
        setText(pcs[p].querySelector("strong"), pick(pack.pieces[p].strong, lang));
        setText(pcs[p].querySelector(".where"), pick(pack.pieces[p].where, lang));
        setText(pcs[p].querySelector(".chk"), pick(pack.pieces[p].chk, lang));
      }
    }
    if (stages[2]) {
      setText(stages[2].querySelector(".num"), pick(pack.stage3Num, lang));
      setText(stages[2].querySelector("h3"), pick(pack.stage3H3, lang));
      var pcs2 = stages[2].querySelectorAll(".piece");
      for (var q = 0; q < pcs2.length && q < pack.pieces2.length; q++) {
        setText(pcs2[q].querySelector(".n"), pick(pack.pieces2[q].n, lang));
        setText(pcs2[q].querySelector("strong"), pick(pack.pieces2[q].strong, lang));
        setText(pcs2[q].querySelector(".where"), pick(pack.pieces2[q].where, lang));
        setText(pcs2[q].querySelector(".chk"), pick(pack.pieces2[q].chk, lang));
      }
    }
    applyChecks(pack, lang);
  }

  function apply(pillar, lang) {
    lang = LANGS.indexOf(lang) >= 0 ? lang : "zh-Hant";
    ensureAiNote(lang);
    patchReadingSummary(lang);
    if (pillar === "hub") applyHub(lang);
    else if (pillar === "t1") applyT1(lang);
    else if (pillar === "t2") applyT2(lang);
    else if (pillar === "t3") applyT3(lang);
    else if (pillar === "t4") applyT4(lang);
    try {
      document.dispatchEvent(new CustomEvent("b100-landing-i18n", { detail: { pillar: pillar, lang: lang } }));
    } catch (e) {}
  }

  function getT1PierPanels(lang) {
    var pack = DATA.t1;
    var panels = [];
    for (var g = 0; g < pack.pierPanels.length; g += 3) {
      panels.push([pick(pack.pierPanels[g], lang), pick(pack.pierPanels[g + 1], lang), pick(pack.pierPanels[g + 2], lang)]);
    }
    return panels;
  }

  global.B100T4LandingI18n = {
    DATA: DATA,
    pick: pick,
    apply: apply,
    getT1PierPanels: getT1PierPanels
  };
})(typeof window !== "undefined" ? window : globalThis);
'''

payload = json.dumps(DATA, ensure_ascii=False)
OUT.write_text(JS_HEAD + payload + JS_TAIL, encoding="utf-8")
print("Wrote", OUT, "bytes", OUT.stat().st_size)
