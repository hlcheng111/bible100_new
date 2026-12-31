/**
 * 十五鏡小白名（2 字分類）— 與 landing / 工作台 / gate_hub 共用
 * 資料檔 disciplines_index 仍可保留舊 lens 字串；顯示一律經此轉換。
 */
(function (global) {
  var BY_ID = {
    "00": { short: "總論", en: "Overview", legacy: ["總論", "綜合實務"] },
    "01": { short: "讀譜", en: "Score", legacy: ["讀它", "讀音"] },
    "02": { short: "歌唱", en: "Singing", legacy: ["唱它"] },
    "03": { short: "編曲", en: "Arrange", legacy: ["編它"] },
    "04": { short: "賞詞", en: "Poetry", legacy: ["賞它"] },
    "05": { short: "修辭", en: "Rhetoric", legacy: ["析它"] },
    "06": { short: "譯詞", en: "Translate", legacy: ["譯它"] },
    "07": { short: "溯經", en: "Scripture", legacy: ["溯它"] },
    "08": { short: "神學", en: "Theology", legacy: ["想它"] },
    "09": { short: "禱告", en: "Prayer", legacy: ["禱它"] },
    "10": { short: "崇拜", en: "Worship", legacy: ["拜它"] },
    "11": { short: "事奉", en: "Ministry", legacy: ["用它"] },
    "12": { short: "傳揚", en: "Witness", legacy: ["傳它"] },
    "13": { short: "溯史", en: "History", legacy: ["追它"] },
    "14": { short: "聽貌", en: "Tradition", legacy: ["聽它"] },
    "15": { short: "生活", en: "Life", legacy: ["活它"] }
  };

  /** 舊二字 → 新二字（含 綜合實務→實務） */
  var LEGACY_TO_SHORT = {
    總論: "總論",
    綜合實務: "實務",
    讀它: "讀譜",
    讀音: "讀譜",
    唱它: "歌唱",
    編它: "編曲",
    賞它: "賞詞",
    析它: "修辭",
    譯它: "譯詞",
    溯它: "溯經",
    想它: "神學",
    禱它: "禱告",
    拜它: "崇拜",
    用它: "事奉",
    傳它: "傳揚",
    追它: "溯史",
    聽它: "聽貌",
    活它: "生活"
  };

  function parseLens(lens) {
    var s = String(lens || "").trim();
    var m = s.match(/^(\d{2})\.\s*(.+)$/);
    if (!m) return { id: "", raw: s, legacy: s, short: s || "課題", en: "" };
    var id = m[1];
    var legacy = m[2];
    var meta = BY_ID[id];
    var short =
      LEGACY_TO_SHORT[legacy] ||
      (meta && meta.short) ||
      legacy;
    // 00. 綜合實務 → 實務（與總論區分）
    if (id === "00" && legacy === "綜合實務") short = "實務";
    return {
      id: id,
      raw: s,
      legacy: legacy,
      short: short,
      en: (meta && meta.en) || ""
    };
  }

  function shortFor(lens) {
    return parseLens(lens).short;
  }

  function groupLabel(lens) {
    var p = parseLens(lens);
    if (!p.id) return p.short || "課題";
    return p.id + ". " + p.short;
  }

  /** 十五鏡清單（給 gate_hub / 說明用） */
  function listFifteen() {
    var out = [];
    for (var i = 1; i <= 15; i++) {
      var id = i < 10 ? "0" + i : String(i);
      var meta = BY_ID[id];
      out.push({
        id: id,
        short: meta.short,
        en: meta.en,
        legacy: (meta.legacy && meta.legacy[0]) || ""
      });
    }
    return out;
  }

  global.PhLensLabels = {
    BY_ID: BY_ID,
    parse: parseLens,
    shortFor: shortFor,
    groupLabel: groupLabel,
    listFifteen: listFifteen
  };
})(typeof window !== "undefined" ? window : globalThis);
