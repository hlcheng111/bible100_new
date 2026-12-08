/**
 * Bible100 · 課頁引經用「正式譯本」短表（非 AI）
 * 來源標記：cuv=和合本、kjv=KJV、vi1934=越文1934、id_ayt=印尼 AYT
 * 擴充：在 VERSES 加 key「書號:章:節」或「書號:章:節-節」
 * 書號與 bible_app 一致：43=約翰福音
 */
(function (global) {
  "use strict";

  var VERSES = {
    "43:3:16": {
      ref: { zh: "約 3:16", en: "Jn 3:16", vi: "Giăng 3:16", id: "Yoh 3:16" },
      cuv: "神愛世人，甚至將他的獨生子賜給他們，叫一切信他的，不至滅亡，反得永生。",
      kjv: "For God so loved the world, that he gave his only begotten Son, that whosoever believeth in him should not perish, but have everlasting life.",
      vi1934: "Vì Đức Chúa Trời yêu thương thế gian, đến nỗi đã ban Con một của Ngài, hầu cho hễ ai tin Con ấy không bị hư mất mà được sự sống đời đời.",
      id_ayt: "Karena begitu besar kasih Allah akan dunia ini, sehingga Ia telah mengaruniakan Anak-Nya yang tunggal, supaya setiap orang yang percaya kepada-Nya tidak binasa, melainkan beroleh hidup yang kekal.",
      source: { cuv: "CUV", kjv: "KJV", vi1934: "VI 1934", id_ayt: "ID AYT" },
    },
  };

  function get(key) {
    return VERSES[String(key || "").trim()] || null;
  }

  function pickText(row, prefer) {
    if (!row) return "";
    prefer = prefer || "cuv";
    if (prefer === "zh" || prefer === "zh-Hant" || prefer === "cn") prefer = "cuv";
    if (prefer === "en") prefer = "kjv";
    if (prefer === "vi") prefer = "vi1934";
    if (prefer === "id") prefer = "id_ayt";
    return row[prefer] || row.cuv || row.kjv || "";
  }

  function pickRef(row, locale) {
    if (!row || !row.ref) return "";
    locale = locale || "zh";
    if (locale === "zh-Hant" || locale === "cn") locale = "zh";
    return row.ref[locale] || row.ref.zh || "";
  }

  global.B100CanonVerses = {
    VERSES: VERSES,
    get: get,
    pickText: pickText,
    pickRef: pickRef,
  };
})(typeof window !== "undefined" ? window : this);
