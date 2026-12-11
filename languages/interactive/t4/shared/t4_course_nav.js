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
          title: q("L5 新生命與門徒", "L5 New Life & Discipleship", "L5 Đời sống mới & Môn đồ", "L5 Hidup Baru & Murid")
        },
        {
          id: "T4-T1-L6",
          href: "T4-T1-L6.html",
          n: 6,
          title: q("L6 傳揚與差遣", "L6 Witness & Sending", "L6 Chứng đạo & Sai đi", "L6 Kesaksian & Pengutusan")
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
