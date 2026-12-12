/* Bible100 T4 course nav SSOT (offline file://)
 * window.B100CourseNav — pillar lesson lists + chrome i18n for V2.2 sticky bar / footer.
 */
(function (global) {
  "use strict";

  function q(zh, en, vi, id) {
    return { "zh-Hant": zh, en: en, vi: vi, id: id };
  }

  var PILLARS = {
    t1: {
      id: "t1",
      homeHref: "../../t4_t1_landing.html",
      homeLabel: q("← 回 T1 過福音橋", "← Back to T1 Bridge", "← Về T1 Cầu Phúc Âm", "← Kembali ke Jembatan T1"),
      progressOf: q("第 {n}／6 課 ▾", "Lesson {n} / 6 ▾", "Bài {n}／6 ▾", "Pelajaran {n}／6 ▾"),
      lessons: [
        {
          id: "T4-T1-L1",
          href: "T4-T1-L1.html",
          n: 1,
          title: q("L1 約 3:16 動作版總覽", "L1 John 3:16 Gesture Overview", "L1 Tổng quan Giăng 3:16", "L1 Ringkasan Gestur Yoh 3:16")
        },
        {
          id: "T4-T1-L2",
          href: "T4-T1-L2.html",
          n: 2,
          title: q("L2 罪與悔改：隔離與歸回", "L2 Sin & Repentance", "L2 Tội lỗi & Ăn năn", "L2 Dosa & Pertobatan")
        },
        {
          id: "T4-T1-L3",
          href: "T4-T1-L3.html",
          n: 3,
          title: q("L3 獨生子與十字架", "L3 Only Son & the Cross", "L3 Con Một & Thập tự", "L3 Anak Tunggal & Salib")
        },
        {
          id: "T4-T1-L4",
          href: "T4-T1-L4.html",
          n: 4,
          title: q("L4 信而得永生", "L4 Believe & Eternal Life", "L4 Tin & Sự sống đời đời", "L4 Percaya & Hidup Kekal")
        },
        {
          id: "T4-T1-L5",
          href: "T4-T1-L5.html",
          n: 5,
          title: q("L5 佈道法精選／能講", "L5 Evangelism Essentials", "L5 Truyền đạo tinh tuyển", "L5 Pokok Penginjilan")
        },
        {
          id: "T4-T1-L6",
          href: "T4-T1-L6.html",
          n: 6,
          title: q("L6 新生活與門訓", "L6 New Life & Discipleship", "L6 Đời sống mới & Môn đồ", "L6 Hidup Baru & Pemuridan")
        }
      ],
      more: [
        { href: "../../t4_landing.html", title: q("💎 四寶總覽", "💎 Four Treasures", "💎 Bốn Báu", "💎 Empat Harta") },
        { href: "../../t4_t1_landing.html", title: q("T1 過福音橋", "T1 Gospel Bridge", "T1 Cầu Phúc Âm", "T1 Jembatan Injil") },
        { href: "../../t4_t2_landing.html", title: q("T2 禱告屋", "T2 Prayer House", "T2 Nhà Cầu Nguyện", "T2 Rumah Doa") },
        { href: "../../t4_t3_landing.html", title: q("T3 認信路", "T3 Confession Path", "T3 Lộ Trình Xưng Tín", "T3 Jalan Pengakuan") },
        { href: "../../t4_t4_landing.html", title: q("T4 穿戴架", "T4 Armor Rack", "T4 Giá Mặc Lấy", "T4 Rak Perlengkapan") },
        { href: "curriculum_table.html", title: q("📋 課綱表", "📋 Curriculum Table", "📋 Bảng Giáo trình", "📋 Tabel Kurikulum") },
        { href: "../radiant/t4_index.html", title: q("🧰 C 工具箱", "🧰 C Toolbox", "🧰 Hộp công cụ C", "🧰 Kotak Alat C") }
      ],
      chapterHrefByLesson: {
        "T4-T1-L1": "../../cn/T4/chapters/chapter1.html",
        "T4-T1-L2": "../../cn/T4/chapters/chapter2.html",
        "T4-T1-L3": "../../cn/T4/chapters/chapter3.html",
        "T4-T1-L4": "../../cn/T4/chapters/chapter4.html",
        "T4-T1-L5": "../../cn/T4/chapters/chapter5.html",
        "T4-T1-L6": "../../cn/T4/chapters/chapter6.html"
      },
      chapterLabel: q("舊版備查", "Legacy chapter", "Bản cũ tham khảo", "Bab lama")
    },
    t2: {
      id: "t2",
      homeHref: "../../t4_t2_landing.html",
      homeLabel: q("← 回 T2 禱告屋", "← Back to T2 Prayer House", "← Về T2 Nhà Cầu Nguyện", "← Kembali ke Rumah Doa T2"),
      progressOf: q("第 {n}／10 課 ▾", "Lesson {n} / 10 ▾", "Bài {n}／10 ▾", "Pelajaran {n}／10 ▾"),
      lessons: [
        {
          id: "T4-T2-L1",
          href: "T4-T2-L1.html",
          n: 1,
          title: q("L1 總覽＋天上的父", "L1 Overview & Our Father", "L1 Tổng quan & Cha trên trời", "L1 Ringkasan & Bapa di Surga")
        },
        {
          id: "T4-T2-L2",
          href: "T4-T2-L2.html",
          n: 2,
          title: q("L2 尊名為聖", "L2 Hallowed Be Your Name", "L2 Danh Ngài được tôn thánh", "L2 Dikuduskanlah Nama-Mu")
        },
        {
          id: "T4-T2-L3",
          href: "T4-T2-L3.html",
          n: 3,
          title: q("L3 國度降臨", "L3 Your Kingdom Come", "L3 Nước Ngài đến", "L3 Kerajaan-Mu datang")
        },
        {
          id: "T4-T2-L4",
          href: "T4-T2-L4.html",
          n: 4,
          title: q("L4 旨意成就", "L4 Your Will Be Done", "L4 Ý muốn Ngài được nên", "L4 Jadilah kehendak-Mu")
        },
        {
          id: "T4-T2-L5",
          href: "T4-T2-L5.html",
          n: 5,
          title: q("L5 日用的飲食", "L5 Daily Bread", "L5 Bánh mỗi ngày", "L5 Roti sehari-hari")
        },
        {
          id: "T4-T2-L6",
          href: "T4-T2-L6.html",
          n: 6,
          title: q("L6 免我們的債", "L6 Forgive Our Debts", "L6 Tha nợ chúng tôi", "L6 Ampunilah hutang kami")
        },
        {
          id: "T4-T2-L7",
          href: "T4-T2-L7.html",
          n: 7,
          title: q("L7 不叫我們遇見試探", "L7 Lead Us Not into Temptation", "L7 Đừng để chúng tôi bị cám dỗ", "L7 Jangan bawa kami ke pencobaan")
        },
        {
          id: "T4-T2-L8",
          href: "T4-T2-L8.html",
          n: 8,
          title: q("L8 救我們脫離兇惡", "L8 Deliver Us from Evil", "L8 Cứu chúng tôi khỏi điều ác", "L8 Lepaskan kami dari yang jahat")
        },
        {
          id: "T4-T2-L9",
          href: "T4-T2-L9.html",
          n: 9,
          title: q("L9 頌讚＋阿們", "L9 Doxology & Amen", "L9 Tôn vinh & A-men", "L9 Doksologi & Amin")
        },
        {
          id: "T4-T2-L10",
          href: "T4-T2-L10.html",
          n: 10,
          title: q("L10 禱告生活", "L10 Life of Prayer", "L10 Đời sống cầu nguyện", "L10 Hidup doa")
        }
      ],
      more: [
        { href: "../../t4_landing.html", title: q("💎 四寶總覽", "💎 Four Treasures", "💎 Bốn Báu", "💎 Empat Harta") },
        { href: "../../t4_t1_landing.html", title: q("T1 過福音橋", "T1 Gospel Bridge", "T1 Cầu Phúc Âm", "T1 Jembatan Injil") },
        { href: "../../t4_t2_landing.html", title: q("T2 禱告屋", "T2 Prayer House", "T2 Nhà Cầu Nguyện", "T2 Rumah Doa") },
        { href: "../../t4_t3_landing.html", title: q("T3 認信路", "T3 Confession Path", "T3 Lộ Trình Xưng Tín", "T3 Jalan Pengakuan") },
        { href: "../../t4_t4_landing.html", title: q("T4 穿戴架", "T4 Armor Rack", "T4 Giá Mặc Lấy", "T4 Rak Perlengkapan") },
        { href: "curriculum_table.html", title: q("📋 課綱表", "📋 Curriculum Table", "📋 Bảng Giáo trình", "📋 Tabel Kurikulum") },
        { href: "../radiant/t4_index.html", title: q("🧰 C 工具箱", "🧰 C Toolbox", "🧰 Hộp công cụ C", "🧰 Kotak Alat C") }
      ],
      chapterHrefByLesson: {
        "T4-T2-L1": "../../cn/T4/chapters/chapter5.html",
        "T4-T2-L2": "../../cn/T4/chapters/chapter5.html",
        "T4-T2-L3": "../../cn/T4/chapters/chapter5.html",
        "T4-T2-L4": "../../cn/T4/chapters/chapter5.html",
        "T4-T2-L5": "../../cn/T4/chapters/chapter6.html",
        "T4-T2-L6": "../../cn/T4/chapters/chapter6.html",
        "T4-T2-L7": "../../cn/T4/chapters/chapter7.html",
        "T4-T2-L8": "../../cn/T4/chapters/chapter7.html",
        "T4-T2-L9": "../../cn/T4/chapters/chapter8.html",
        "T4-T2-L10": "../../cn/T4/chapters/chapter8.html"
      },
      chapterLabel: q("舊版備查", "Legacy chapter", "Bản cũ tham khảo", "Bab lama")
    },
    t3: {
      id: "t3",
      homeHref: "../../t4_t3_landing.html",
      homeLabel: q("← 回 T3 認信路", "← Back to T3 Confession Path", "← Về T3 Lộ Trình Xưng Tín", "← Kembali ke Jalan Pengakuan T3"),
      progressOf: q("第 {n}／10 課 ▾", "Lesson {n} / 10 ▾", "Bài {n}／10 ▾", "Pelajaran {n}／10 ▾"),
      lessons: [
        {
          id: "T4-T3-L1",
          href: "T4-T3-L1.html",
          n: 1,
          title: q("L1 信經總覽＋動作版", "L1 Creed Overview & Action Version", "L1 Tổng quan Tín điều & Động tác", "L1 Ringkasan Pengakuan Iman & Gestur")
        },
        {
          id: "T4-T3-L2",
          href: "T4-T3-L2.html",
          n: 2,
          title: q("L2 我信上帝（全能的父）", "L2 God the Father Almighty", "L2 Đức Chúa Trời Cha Toàn Năng", "L2 Allah Bapa yang Mahakuasa")
        },
        {
          id: "T4-T3-L3",
          href: "T4-T3-L3.html",
          n: 3,
          title: q("L3 信子：降生到十架", "L3 The Son: Birth to the Cross", "L3 Chúa Con: Giáng sinh đến Thập tự", "L3 Sang Anak: Kelahiran hingga Salib")
        },
        {
          id: "T4-T3-L4",
          href: "T4-T3-L4.html",
          n: 4,
          title: q("L4 信子：復活升天再來", "L4 The Son: Risen, Ascended, Returning", "L4 Chúa Con: Phục sinh, Thăng thiên, Tái lâm", "L4 Sang Anak: Bangkit, Naik, Datang Kembali")
        },
        {
          id: "T4-T3-L5",
          href: "T4-T3-L5.html",
          n: 5,
          title: q("L5 我信聖靈", "L5 I Believe in the Holy Spirit", "L5 Tôi tin Đức Thánh Linh", "L5 Aku Percaya kepada Roh Kudus")
        },
        {
          id: "T4-T3-L6",
          href: "T4-T3-L6.html",
          n: 6,
          title: q("L6 三位一體：同一位神", "L6 The Trinity: One True God", "L6 Ba Ngôi: Một Đức Chúa Trời", "L6 Tritunggal: Satu Allah yang Benar")
        },
        {
          id: "T4-T3-L7",
          href: "T4-T3-L7.html",
          n: 7,
          title: q("L7 聖而公之教會", "L7 The Holy Catholic Church", "L7 Hội Thánh Phổ thông", "L7 Gereja yang Kudus dan Am")
        },
        {
          id: "T4-T3-L8",
          href: "T4-T3-L8.html",
          n: 8,
          title: q("L8 聖徒相通＋罪得赦免", "L8 Communion of Saints & Forgiveness", "L8 Thánh đồ thông công & Tha tội", "L8 Persekutuan Orang Kudus & Pengampunan")
        },
        {
          id: "T4-T3-L9",
          href: "T4-T3-L9.html",
          n: 9,
          title: q("L9 身體復活＋永生", "L9 Resurrection of the Body & Life Everlasting", "L9 Thân thể sống lại & Sự sống đời đời", "L9 Kebangkitan Tubuh & Hidup yang Kekal")
        },
        {
          id: "T4-T3-L10",
          href: "T4-T3-L10.html",
          n: 10,
          title: q("L10 守住核心：全篇複習", "L10 Holding the Core: Full Review", "L10 Giữ vững cốt lõi: Ôn toàn bài", "L10 Memegang Inti: Ulasan Lengkap")
        }
      ],
      more: [
        { href: "../../t4_landing.html", title: q("💎 四寶總覽", "💎 Four Treasures", "💎 Bốn Báu", "💎 Empat Harta") },
        { href: "../../t4_t1_landing.html", title: q("T1 過福音橋", "T1 Gospel Bridge", "T1 Cầu Phúc Âm", "T1 Jembatan Injil") },
        { href: "../../t4_t2_landing.html", title: q("T2 禱告屋", "T2 Prayer House", "T2 Nhà Cầu Nguyện", "T2 Rumah Doa") },
        { href: "../../t4_t3_landing.html", title: q("T3 認信路", "T3 Confession Path", "T3 Lộ Trình Xưng Tín", "T3 Jalan Pengakuan") },
        { href: "../../t4_t4_landing.html", title: q("T4 穿戴架", "T4 Armor Rack", "T4 Giá Mặc Lấy", "T4 Rak Perlengkapan") },
        { href: "curriculum_table.html", title: q("📋 課綱表", "📋 Curriculum Table", "📋 Bảng Giáo trình", "📋 Tabel Kurikulum") },
        { href: "../radiant/t4_index.html", title: q("🧰 C 工具箱", "🧰 C Toolbox", "🧰 Hộp công cụ C", "🧰 Kotak Alat C") }
      ],
      chapterHrefByLesson: {
        "T4-T3-L1": "../../cn/T4/chapters/chapter9.html",
        "T4-T3-L2": "../../cn/T4/chapters/chapter9.html",
        "T4-T3-L3": "../../cn/T4/chapters/chapter10.html",
        "T4-T3-L4": "../../cn/T4/chapters/chapter10.html",
        "T4-T3-L5": "../../cn/T4/chapters/chapter11.html",
        "T4-T3-L6": "../../cn/T4/chapters/chapter11.html",
        "T4-T3-L7": "../../cn/T4/chapters/chapter11.html",
        "T4-T3-L8": "../../cn/T4/chapters/chapter12.html",
        "T4-T3-L9": "../../cn/T4/chapters/chapter12.html",
        "T4-T3-L10": "../../cn/T4/chapters/chapter12.html"
      },
      chapterLabel: q("舊版備查", "Legacy chapter", "Bản cũ tham khảo", "Bab lama")
    }
  };

  var CHROME_UI = {
    prev: q("← 上一課", "← Prev", "← Trước", "← Sebelumnya"),
    next: q("下一課 →", "Next →", "Sau →", "Berikutnya →"),
    more: q("⋯ 更多 ▾", "⋯ More ▾", "⋯ Thêm ▾", "⋯ Lainnya ▾"),
    footerHome: q("← 回本柱", "← Pillar home", "← Về trụ này", "← Beranda pilar"),
    footerTop: q("↑ 回到頂端", "↑ Back to top", "↑ Về đầu trang", "↑ Ke atas"),
    bridge: q("雙語橋", "Bridge", "Song ngữ", "Dwibahasa")
  };

  function tObj(obj, lang) {
    if (!obj) return "";
    if (typeof obj === "string") return obj;
    return obj[lang] || obj["zh-Hant"] || obj.en || obj.vi || obj.id || "";
  }

  function getPillar(pillarId) {
    return PILLARS[String(pillarId || "t1").toLowerCase()] || PILLARS.t1;
  }

  function findLesson(pillarId, lessonId) {
    var p = getPillar(pillarId);
    for (var i = 0; i < p.lessons.length; i++) {
      if (p.lessons[i].id === lessonId) return { pillar: p, lesson: p.lessons[i], index: i };
    }
    return { pillar: p, lesson: p.lessons[0], index: 0 };
  }

  function neighbors(pillarId, lessonId) {
    var hit = findLesson(pillarId, lessonId);
    var list = hit.pillar.lessons;
    return {
      prev: hit.index > 0 ? list[hit.index - 1] : null,
      next: hit.index < list.length - 1 ? list[hit.index + 1] : null,
      current: hit.lesson,
      pillar: hit.pillar
    };
  }

  global.B100CourseNav = {
    version: "2.2.0",
    PILLARS: PILLARS,
    CHROME_UI: CHROME_UI,
    tObj: tObj,
    getPillar: getPillar,
    findLesson: findLesson,
    neighbors: neighbors
  };
})(typeof window !== "undefined" ? window : globalThis);
