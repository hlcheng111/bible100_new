import fs from 'node:fs';
import path from 'node:path';

const slug = process.argv[2] || 'lesson-01';
const weekNum = parseInt(slug.replace('lesson-', ''), 10);
const htmlPath = path.join(process.cwd(), 'lessons', `${slug}.html`);
const distHtmlPath = path.join(process.cwd(), 'dist', 'lessons', `${slug}.html`);
const html = fs.readFileSync(htmlPath, 'utf8');
const distHtml = fs.readFileSync(distHtmlPath, 'utf8');

const expectedBadge =
  slug === 'lesson-01' ||
  slug === 'lesson-02' ||
  slug === 'lesson-03' ||
  slug === 'lesson-04' ||
  slug === 'lesson-05' ||
  slug === 'lesson-06' ||
  slug === 'lesson-07' ||
  slug === 'lesson-08' ||
  slug === 'lesson-09' ||
  slug === 'lesson-10' ||
  slug === 'lesson-11' ||
  slug === 'lesson-12'
    ? '校對狀態：已依原譜轉錄旋律'
    : '校對狀態：尚未匯入完整譜檔，僅提供參考音高';

function tokenBeats(tok) {
  const clean = tok.replace(/[()]/g, '');
  const parts = clean.match(/[\^_=]?[A-Ga-gz]\d*\.?\/?\d*/g) || [];
  let sum = 0;
  for (const p of parts) {
    const m = p.match(/^[\^_=]?[A-Ga-gz](\d*\.?\/?\d*)?/);
    const dur = (m && m[1]) || '';
    if (dur === '/' || dur === '/2') sum += 0.5;
    else if (dur === '2') sum += 2;
    else if (dur === '2.') sum += 3;
    else if (dur === '3') sum += 3;
    else if (dur === '4') sum += 4;
    else sum += 1;
  }
  return sum;
}

function checkAbcNoteLyricCounts(abcStr, requireFourBeats = true) {
  const rawLines = abcStr.split(/\r?\n/);
  const phraseSyllables = [];
  const barBeats = [];
  let carryBeats = 0;
  let pickupBeats = 0;
  let isFirstPhrase = true;

  for (let i = 0; i < rawLines.length; i++) {
    const line = rawLines[i].trim();
    if (!line || /^[A-Za-z]:/.test(line) || line.startsWith('%')) continue;
    const nextLine = (rawLines[i + 1] || '').trim();
    if (!nextLine.startsWith('w:')) return { ok: false, reason: `Missing w: for ${line}` };
    i++;

    const lyricTokens = nextLine.slice(2).trim().split(/\s+/).filter(Boolean);
    const endsWithBar = /(?:\||\|\]|\|\||\|:)\s*$/.test(line);
    const bars = line.replace(/\|\]|\|\||\|:/g, '|').split('|').map((b) => b.trim()).filter(Boolean);

    let sungNotes = 0;
    bars.forEach((bar, bIdx) => {
      let bSum = 0;
      for (const tok of bar.split(/\s+/)) {
        bSum += tokenBeats(tok);
        const clean = tok.replace(/[()]/g, '');
        const subNotes = clean.match(/[\^_=]?[A-Ga-gz]\d*\.?\/?\d*/g) || [];
        for (const sn of subNotes) {
          if (!sn.startsWith('z')) sungNotes++;
        }
      }
      if (isFirstPhrase && bIdx === 0) {
        pickupBeats = bSum;
      } else if (carryBeats > 0 && bIdx === 0) {
        barBeats.push(carryBeats + bSum);
        carryBeats = 0;
      } else if (!endsWithBar && bIdx === bars.length - 1) {
        carryBeats = bSum;
      } else if (i >= rawLines.length - 1 && bIdx === bars.length - 1) {
        barBeats.push(bSum + pickupBeats);
      } else {
        barBeats.push(bSum);
      }
    });
    isFirstPhrase = false;

    if (sungNotes !== lyricTokens.length) {
      return { ok: false, reason: `Note/lyric mismatch (${sungNotes} vs ${lyricTokens.length}) on ${line}` };
    }
    const charCount = lyricTokens.filter((t) => t !== '*').length;
    phraseSyllables.push(charCount);
  }
  const allBarsFour = barBeats.length > 0 && barBeats.every((b) => Math.abs(b - 4) < 0.001);
  return {
    ok: phraseSyllables.length > 0 && (!requireFourBeats || (phraseSyllables.length === 9 && allBarsFour)),
    phraseSyllables,
    allBarsFour,
  };
}

let lessonSpecificOk = true;
if (slug === 'lesson-01') {
  const efb = JSON.parse(fs.readFileSync(path.join(process.cwd(), 'scores', 'ein-feste-burg.json'), 'utf8'));
  const l01 = JSON.parse(fs.readFileSync(path.join(process.cwd(), 'content', 'lesson-01.json'), 'utf8'));
  const abcCheck = checkAbcNoteLyricCounts(efb.abc);
  const expectedMeter = [8, 7, 8, 7, 6, 6, 6, 6, 7];
  const meterMatch = JSON.stringify(abcCheck.phraseSyllables) === JSON.stringify(expectedMeter);
  const stanzas2to4Ok =
    Array.isArray(l01.stanzas2to4) &&
    l01.stanzas2to4.length === 3 &&
    l01.stanzas2to4.every(
      (stanza) =>
        Array.isArray(stanza) &&
        stanza.length === 9 &&
        stanza.every((line, idx) => {
          const cjkCount = (line.match(/[\u4e00-\u9fff]/g) || []).length;
          return cjkCount === expectedMeter[idx] && html.includes(line);
        })
    );
  const l01GlossaryOk =
    Array.isArray(l01.glossary) &&
    l01.glossary.length >= 12 &&
    l01.glossary.every((g) => Boolean(g.termEn && g.definitionEn));
  lessonSpecificOk =
    efb.measures.length === 24 &&
    abcCheck.ok &&
    meterMatch &&
    stanzas2to4Ok &&
    l01GlossaryOk &&
    !html.split('id="study-body"')[1].split('id="extended-ref-hymns"')[0].includes('&lt;small') &&
    !html.includes('工作區沙盒') &&
    !html.includes('HTML 原檔') &&
    html.includes('C4–D5') &&
    !html.includes('C4–C5') &&
    html.includes('8.7.8.7.6.6.6.6.7') &&
    !html.includes('8.7.8.7.6.6.6.7') &&
    html.includes('上主是我堅固保障') &&
    html.includes('莊嚴雄峻永堅強') &&
    html.includes('陰險絕世惡無雙') &&
    !html.includes('永屹立') &&
    html.includes('看第 2–4 節') &&
    html.includes('A₁ 起句') &&
    html.includes('A₂ 重複') &&
    html.includes('B 展開') &&
    !html.includes('上帝是我堅固保障') &&
    !html.includes('世上無可匹敵') &&
    !html.includes('實在令人驚懼戰慄') &&
    !html.includes('聖靈運行歌') &&
    html.includes('趙紫宸 <small class="en-inline">T. C. Chao</small>《清晨歌》') &&
    html.includes('四維深析：《堅固保障》') &&
    html.includes('Four-Dimensional Analysis: A Mighty Fortress') &&
    html.includes('一、教義維度：經文—教義對照與神學把關') &&
    html.includes('二、牧養維度：真安慰 vs. 廉價安慰與牧養處境') &&
    html.includes('三、格律維度：音節結構與中譯音韻校準') &&
    html.includes('四、音樂結構維度：巴爾形式與會眾適唱度') &&
    html.includes('./lesson-06.html') &&
    !html.includes('class="report-banner"') &&
    !html.includes('class="dim-weight-tag"') &&
    html.includes('看詩本原譜') &&
    html.includes('本課詩歌：') &&
    !html.includes('這首詩先唱：') &&
    html.includes('本課導言') &&
    html.includes('使用說明') &&
    html.includes('進階視唱提示') &&
    html.includes('href="#sec-1"') &&
    html.includes('href="#sec-3"') &&
    html.includes('href="#sec-4"') &&
    html.includes('href="#sec-5"') &&
    html.includes('href="#score-section">去唱譜 →</a>') &&
    html.includes('href="#four-dimensions">去深析 →</a>') &&
    html.includes('href="#appendix-ai-checklist">看 AI 審校清單 →</a>') &&
    html.includes('https://bible100.lovestoblog.com/hymn_management/practical_hymnology/disciplines/0-1-what-is-practical-hymnology.html') &&
    html.includes('https://bible100.lovestoblog.com/hymn_management/practical_hymnology/disciplines/0-2-learning-map-15-lenses.html') &&
    html.includes('https://bible100.lovestoblog.com/hymn_management/practical_hymnology/disciplines/F01-one-song-many-disciplines-workshop.html') &&
    html.indexOf('id="study-body"') < html.indexOf('id="takeaway-three"') &&
    html.indexOf('id="takeaway-three"') < html.indexOf('id="original-score"') &&
    html.indexOf('id="original-score"') < html.indexOf('id="sing-first"') &&
    html.indexOf('id="sing-first"') < html.indexOf('id="score-section"') &&
    html.indexOf('id="score-section"') < html.indexOf('id="extended-ref-hymns"') &&
    html.indexOf('id="extended-ref-hymns"') < html.indexOf('id="four-dimensions"') &&
    html.includes('../assets/hymnal-scores/l01-ein-feste-burg-a.png') &&
    html.includes('../assets/hymnal-scores/l01-ein-feste-burg-b.png') &&
    distHtml.includes('../../assets/hymnal-scores/l01-ein-feste-burg-a.png') &&
    distHtml.includes('../../assets/hymnal-scores/l01-ein-feste-burg-b.png') &&
    html.includes('© 1976 Paragon Associates，僅供本機教學試用。') &&
    html.includes('data-hymn-keyboard') &&
    html.includes('HymnKeyboard') &&
    html.includes('"useOfflineSynth":true') &&
    html.includes('"hideProgramSelect":true') &&
    html.includes('Philipp Wackernagel') &&
    html.includes('John Julian') &&
    html.includes('Louis F. Benson') &&
    html.includes('Erik Routley') &&
    !html.includes('博物館中的標本') &&
    html.includes('特別教訓：神學的主要綱目') &&
    html.includes('特別教訓：真安慰與廉價安慰') &&
    html.includes('特別教訓：怎樣讀格律數字') &&
    html.includes('特別教訓：改編前的三個問題') &&
    html.includes('特別教訓：AI 產出要先審再用') &&
    html.includes('可試用工具') &&
    html.includes('https://audiveris.github.io/audiveris/') &&
    html.includes('版本演變卡') &&
    html.includes('人工審校範例（教學示例）') &&
    html.includes('延伸參考聖詩') &&
    html.includes('../reference-hymns.html#week-1') &&
    distHtml.includes('../../reference-hymns.html#week-1') &&
    html.includes('從第 5 節任選一個工具，開啟並試用一次') &&
    html.includes('容易聽成「豬」') &&
    html.includes('容易聽成「礙神」') &&
    html.includes('福哉主愛聖徒') &&
    html.includes('並簡述試用過的一個工具') &&
    html.includes('一般認為最早刊於 1529 年') &&
    !html.includes('課前完成 AI 工具環境測試') &&
    !html.includes('四種現場應用');
} else if (slug === 'lesson-02') {
  const l02 = JSON.parse(fs.readFileSync(path.join(process.cwd(), 'content', 'lesson-02.json'), 'utf8'));
  const l02GlossaryOk =
    Array.isArray(l02.glossary) &&
    l02.glossary.length >= 13 &&
    l02.glossary.every((g) => Boolean(g.termEn && g.definitionEn));
  const dm = JSON.parse(fs.readFileSync(path.join(process.cwd(), 'scores', 'divinum-mysterium.json'), 'utf8'));
  const abcCheck = checkAbcNoteLyricCounts(dm.abc, false);
  const expectedPhrases = [8, 7, 8, 7, 8, 7, 7, 2];
  const meterMatch = JSON.stringify(abcCheck.phraseSyllables) === JSON.stringify(expectedPhrases);
  lessonSpecificOk =
    dm.measures.length === 8 &&
    abcCheck.ok &&
    meterMatch &&
    l02GlossaryOk &&
    !html.split('id="study-body"')[1].split('id="extended-ref-hymns"')[0].includes('&lt;small') &&
    !html.includes('哥羅西書') &&
    !html.includes('見詩庫 0078 頁') &&
    !html.includes('會眾友善音域') &&
    !html.includes('由 C4 五度上跳至 G4') &&
    html.includes('由 C4 上行，經 E4 跳至 G4，再落回 C4') &&
    html.includes('上帝所愛，父獨生子') &&
    html.includes('看第 2–3 節') &&
    html.includes('萬眾同尊基督君王') &&
    html.includes('來向基督、天父、聖靈') &&
    !html.includes('遠在創世以前有') &&
    !html.includes('迦克墩信經') &&
    html.includes('譚子舜牧師') &&
    html.includes('1854') &&
    html.includes('Alpha et Ω cognominatus') &&
    html.includes('特別教訓：怎樣分辨三種經文轉化') &&
    html.includes('特別教訓：尼西亞信經裡的「受生而非被造」') &&
    html.includes('特別教訓：怎樣帶會眾唱素歌') &&
    html.includes('特別教訓：經文—教義對照表的四個欄位') &&
    html.includes('延伸參考聖詩') &&
    html.includes('以馬內利，懇求降臨') &&
    html.includes('復活良辰') &&
    html.includes('凡有血氣皆當靜默') &&
    html.includes('../reference-hymns.html#week-2') &&
    distHtml.includes('../../reference-hymns.html#week-2') &&
    html.includes('Audiveris') &&
    html.includes('ChatGPT') &&
    !html.includes('ACE Studio') &&
    html.includes('../assets/hymnal-scores/l02-divinum-mysterium-a.png') &&
    html.includes('../assets/hymnal-scores/l02-divinum-mysterium-b.png') &&
    distHtml.includes('../../assets/hymnal-scores/l02-divinum-mysterium-a.png') &&
    distHtml.includes('../../assets/hymnal-scores/l02-divinum-mysterium-b.png') &&
    !html.includes('初學提示');
} else if (slug === 'lesson-03') {
  const l03 = JSON.parse(fs.readFileSync(path.join(process.cwd(), 'content', 'lesson-03.json'), 'utf8'));
  const sa = JSON.parse(fs.readFileSync(path.join(process.cwd(), 'scores', 'st-anne.json'), 'utf8'));
  const abcCheck = checkAbcNoteLyricCounts(sa.abc, false);
  const expectedMeter = [8, 6, 8, 6];
  const meterMatch = JSON.stringify(abcCheck.phraseSyllables) === JSON.stringify(expectedMeter);
  const stanzas2to6Ok =
    Array.isArray(l03.stanzas2to4) &&
    l03.stanzas2to4.length === 5 &&
    l03.stanzas2to4.every(
      (stanza) =>
        Array.isArray(stanza) &&
        stanza.length === 4 &&
        stanza.every((line, idx) => {
          const cjkCount = (line.match(/[\u4e00-\u9fff]/g) || []).length;
          return cjkCount === expectedMeter[idx] && html.includes(line);
        })
    );
  const l03GlossaryOk =
    Array.isArray(l03.glossary) &&
    l03.glossary.length >= 8 &&
    l03.glossary.every((g) => Boolean(g.termEn && g.definitionEn));
  lessonSpecificOk =
    sa.measures.length === 9 &&
    abcCheck.ok &&
    meterMatch &&
    stanzas2to6Ok &&
    l03GlossaryOk &&
    !html.split('id="study-body"')[1].split('id="extended-ref-hymns"')[0].includes('&lt;small') &&
    !html.includes('&lt;code') &&
    html.includes('上帝是人千古保障') &&
    html.includes('看第 2–6 節') &&
    html.includes('版本演變卡') &&
    html.includes('第 1–3 課格律小結') &&
    html.includes('氣質錯位審校示例') &&
    !html.includes('尚未匯入完整譜檔') &&
    !html.includes('尚缺中文詩本原譜圖') &&
    !html.includes('先唱 ST. ANNE 參考音高') &&
    html.includes('../assets/hymnal-scores/l03-st-anne.png') &&
    distHtml.includes('../../assets/hymnal-scores/l03-st-anne.png');
} else if (slug === 'lesson-04') {
  const l04 = JSON.parse(fs.readFileSync(path.join(process.cwd(), 'content', 'lesson-04.json'), 'utf8'));
  const ni = JSON.parse(fs.readFileSync(path.join(process.cwd(), 'scores', 'nicaea.json'), 'utf8'));
  const abcCheck = checkAbcNoteLyricCounts(ni.abc, false);
  const expectedMeter = [11, 12, 12, 10];
  const meterMatch = JSON.stringify(abcCheck.phraseSyllables) === JSON.stringify(expectedMeter);
  const stanzas2to4Ok =
    Array.isArray(l04.stanzas2to4) &&
    l04.stanzas2to4.length === 3 &&
    l04.stanzas2to4.every(
      (stanza) =>
        Array.isArray(stanza) &&
        stanza.length === 4 &&
        stanza.every((line, idx) => {
          const cjkCount = (line.match(/[\u4e00-\u9fff]/g) || []).length;
          return cjkCount === expectedMeter[idx] && html.includes(line);
        })
    );
  const l04GlossaryOk =
    Array.isArray(l04.glossary) &&
    l04.glossary.length >= 8 &&
    l04.glossary.every((g) => Boolean(g.termEn && g.definitionEn));
  lessonSpecificOk =
    ni.measures.length === 16 &&
    abcCheck.ok &&
    meterMatch &&
    stanzas2to4Ok &&
    l04GlossaryOk &&
    !html.split('id="study-body"')[1].split('id="extended-ref-hymns"')[0].includes('&lt;small') &&
    html.includes('聖哉，聖哉，聖哉！全權大主宰！') &&
    html.includes('看第 2–4 節') &&
    html.includes('版本演變卡') &&
    html.includes('音域／音區過高審校示例') &&
    html.includes('漏讀升記號或附點審校示例') &&
    html.includes('平行五八度或過度重配審校示例') &&
    html.includes('作業 4-A') &&
    html.includes('作業 4-B') &&
    !html.includes('作業 5-A') &&
    !html.includes('一詩多學（四）') &&
    !html.includes('待終校') &&
    !html.includes('移調對照') &&
    html.includes('../assets/hymnal-scores/l04-nicaea-a.png') &&
    html.includes('../assets/hymnal-scores/l04-nicaea-b.png') &&
    distHtml.includes('../../assets/hymnal-scores/l04-nicaea-a.png') &&
    distHtml.includes('../../assets/hymnal-scores/l04-nicaea-b.png');
} else if (slug === 'lesson-05') {
  const l05 = JSON.parse(fs.readFileSync(path.join(process.cwd(), 'content', 'lesson-05.json'), 'utf8'));
  const cv = JSON.parse(fs.readFileSync(path.join(process.cwd(), 'scores', 'converse.json'), 'utf8'));
  const abcCheck = checkAbcNoteLyricCounts(cv.abc, false);
  const expectedMeter = [15, 15, 15, 15];
  const meterMatch = JSON.stringify(abcCheck.phraseSyllables) === JSON.stringify(expectedMeter);
  const stanzas2to3Ok =
    Array.isArray(l05.stanzas2to4) &&
    l05.stanzas2to4.length === 2 &&
    l05.stanzas2to4.every((stanza) => Array.isArray(stanza) && stanza.length === 8 && stanza.every((line) => html.includes(line)));
  const l05GlossaryOk =
    Array.isArray(l05.glossary) &&
    l05.glossary.length >= 8 &&
    l05.glossary.every((g) => Boolean(g.termEn && g.definitionEn));
  lessonSpecificOk =
    cv.measures.length === 16 &&
    abcCheck.ok &&
    meterMatch &&
    stanzas2to3Ok &&
    l05GlossaryOk &&
    !html.split('id="study-body"')[1].split('id="extended-ref-hymns"')[0].includes('&lt;small') &&
    html.includes('耶穌是我親愛朋友，') &&
    html.includes('看第 2–3 節') &&
    html.includes('版本演變卡') &&
    html.includes('把恩典寫成交易') &&
    html.includes('作業 5-A') &&
    !html.split('id="sing-first"')[1].split('id="score-section"')[0].includes('耶穌是我至好朋友') &&
    !html.includes('尚未匯入完整譜檔') &&
    !html.includes('第 8 課「向下扎根」') &&
    html.includes('../assets/hymnal-scores/l05-converse.png') &&
    distHtml.includes('../../assets/hymnal-scores/l05-converse.png');
} else if (slug === 'lesson-06') {
  const l06 = JSON.parse(fs.readFileSync(path.join(process.cwd(), 'content', 'lesson-06.json'), 'utf8'));
  const nb = JSON.parse(fs.readFileSync(path.join(process.cwd(), 'scores', 'new-britain.json'), 'utf8'));
  const abcCheck = checkAbcNoteLyricCounts(nb.abc, false);
  const expectedMeter = [9, 6, 8, 5];
  const meterMatch = JSON.stringify(abcCheck.phraseSyllables) === JSON.stringify(expectedMeter);
  const stanzas2to5Ok =
    Array.isArray(l06.stanzas2to4) &&
    l06.stanzas2to4.length === 4 &&
    l06.stanzas2to4.every((stanza) => Array.isArray(stanza) && stanza.length === 4 && stanza.every((line) => html.includes(line)));
  const l06GlossaryOk =
    Array.isArray(l06.glossary) &&
    l06.glossary.length >= 8 &&
    l06.glossary.every((g) => Boolean(g.termEn && g.definitionEn));
  const studyToSingHtml = html.split('id="study-body"')[1].split('id="score-section"')[0];
  lessonSpecificOk =
    nb.measures.length === 17 &&
    abcCheck.ok &&
    meterMatch &&
    stanzas2to5Ok &&
    l06GlossaryOk &&
    !html.split('id="study-body"')[1].split('id="extended-ref-hymns"')[0].includes('&lt;small') &&
    html.includes('G 大調') &&
    html.includes('3/4') &&
    html.includes('第 75 首') &&
    html.includes('前我失喪，今被尋回') &&
    html.includes('看第 2–5 節') &&
    html.includes('版本演變卡') &&
    html.includes('去基督化稀釋') &&
    html.includes('三種深淺說明卡') &&
    html.includes('選詩四格檢查表') &&
    !html.includes('尚未匯入完整譜檔') &&
    !studyToSingHtml.includes('我曾失喪') &&
    !studyToSingHtml.includes('在那裡千萬年') &&
    html.includes('../assets/hymnal-scores/l06-new-britain.png') &&
    distHtml.includes('../../assets/hymnal-scores/l06-new-britain.png');
} else if (slug === 'lesson-07') {
  const l07 = JSON.parse(fs.readFileSync(path.join(process.cwd(), 'content', 'lesson-07.json'), 'utf8'));
  const lf = JSON.parse(fs.readFileSync(path.join(process.cwd(), 'scores', 'llanfair.json'), 'utf8'));
  const abcCheck = checkAbcNoteLyricCounts(lf.abc, false);
  const expectedMeter = [11, 11, 11, 11];
  const meterMatch = JSON.stringify(abcCheck.phraseSyllables) === JSON.stringify(expectedMeter);
  const stanzas2to3Ok =
    Array.isArray(l07.stanzas2to4) &&
    l07.stanzas2to4.length === 2 &&
    l07.stanzas2to4.every((stanza) => Array.isArray(stanza) && stanza.length === 4 && stanza.every((line) => html.includes(line)));
  const l07GlossaryOk =
    Array.isArray(l07.glossary) &&
    l07.glossary.length >= 8 &&
    l07.glossary.every((g) => Boolean(g.termEn && g.definitionEn));
  const studyToSingHtml = html.split('id="study-body"')[1].split('id="score-section"')[0];
  lessonSpecificOk =
    lf.measures.length === 16 &&
    abcCheck.ok &&
    meterMatch &&
    stanzas2to3Ok &&
    l07GlossaryOk &&
    !html.split('id="study-body"')[1].split('id="extended-ref-hymns"')[0].includes('&lt;small') &&
    html.includes('讚美上主大榮耀') &&
    html.includes('Praise the Lord, His Glories Show') &&
    html.includes('LLANFAIR') &&
    html.includes('第 266 首') &&
    html.includes('F 大調') &&
    html.includes('4/4') &&
    html.includes('同享主愛同歡樂，哈利路亞！') &&
    html.includes('讚美歌聲永不休，哈利路亞！') &&
    html.includes('救贖大工今完成，哈利路亞！') &&
    html.includes('三節合唱織體') &&
    html.includes('看第 2–3 節') &&
    html.includes('版本演變卡') &&
    html.includes('審校示例 1') &&
    html.includes('審校示例 2') &&
    html.includes('審校示例 3') &&
    html.includes('作業 7-A') &&
    html.includes('已依原譜轉錄旋律') &&
    !html.includes('尚未匯入完整譜檔') &&
    !html.includes('第 4 句待補') &&
    !html.includes('僅前 3 句') &&
    !html.includes('約 1834') &&
    !html.includes('四節合唱織體') &&
    !html.includes('此頁曲調不符，待換正確譜') &&
    !studyToSingHtml.includes('LOBE DEN HERREN') &&
    !studyToSingHtml.includes('凡有氣息') &&
    html.includes('../assets/hymnal-scores/l07-llanfair-a.png') &&
    html.includes('../assets/hymnal-scores/l07-llanfair-b.png') &&
    distHtml.includes('../../assets/hymnal-scores/l07-llanfair-a.png') &&
    distHtml.includes('../../assets/hymnal-scores/l07-llanfair-b.png');
} else if (slug === 'lesson-08') {
  const l08 = JSON.parse(fs.readFileSync(path.join(process.cwd(), 'content', 'lesson-08.json'), 'utf8'));
  const nt = JSON.parse(fs.readFileSync(path.join(process.cwd(), 'scores', 'nettleton.json'), 'utf8'));
  const abcCheck = checkAbcNoteLyricCounts(nt.abc, false);
  const expectedMeter = [15, 15, 15, 17];
  const meterMatch = JSON.stringify(abcCheck.phraseSyllables) === JSON.stringify(expectedMeter);
  const stanzas2to3Ok =
    Array.isArray(l08.stanzas2to4) &&
    l08.stanzas2to4.length === 2 &&
    l08.stanzas2to4.every((stanza) => Array.isArray(stanza) && stanza.length === 4 && stanza.every((line) => html.includes(line)));
  const l08GlossaryOk =
    Array.isArray(l08.glossary) &&
    l08.glossary.length >= 8 &&
    l08.glossary.every((g) => Boolean(g.termEn && g.definitionEn));
  const studyToSingHtml = html.split('id="study-body"')[1].split('id="score-section"')[0];
  lessonSpecificOk =
    nt.measures.length === 19 &&
    abcCheck.ok &&
    meterMatch &&
    stanzas2to3Ok &&
    l08GlossaryOk &&
    !html.split('id="study-body"')[1].split('id="extended-ref-hymns"')[0].includes('&lt;small') &&
    html.includes('萬福源頭') &&
    html.includes('萬福恩源') &&
    html.includes('NETTLETON') &&
    html.includes('第 226 首') &&
    html.includes('D 大調') &&
    html.includes('3/4') &&
    html.includes('全能真神萬福恩源，求使我心常讚美；') &&
    html.includes('從今以後永屬主。阿們。') &&
    html.includes('撒迦利亞書 13:1') &&
    html.includes('看第 2–3 節') &&
    html.includes('版本演變卡') &&
    html.includes('Jeff Redd') &&
    html.includes('Fred Bock') &&
    html.includes('審校示例 1') &&
    html.includes('審校示例 2') &&
    html.includes('審校示例 3') &&
    html.includes('作業 8-A') &&
    html.includes('已依原譜轉錄旋律') &&
    !html.includes('尚未匯入完整譜檔') &&
    !html.includes('C 大調參考稿') &&
    !studyToSingHtml.includes('萬福源頭求主降臨') &&
    !studyToSingHtml.includes('以便以謝') &&
    !studyToSingHtml.includes('我心常易流蕩') &&
    !studyToSingHtml.includes('求主以恩典作鎖鍊') &&
    !studyToSingHtml.includes('C 大調') &&
    html.includes('../assets/hymnal-scores/l08-nettleton-a.png') &&
    html.includes('../assets/hymnal-scores/l08-nettleton-b.png') &&
    distHtml.includes('../../assets/hymnal-scores/l08-nettleton-a.png') &&
    distHtml.includes('../../assets/hymnal-scores/l08-nettleton-b.png');
} else if (slug === 'lesson-09') {
  const l09 = JSON.parse(fs.readFileSync(path.join(process.cwd(), 'content', 'lesson-09.json'), 'utf8'));
  const osg = JSON.parse(fs.readFileSync(path.join(process.cwd(), 'scores', 'o-store-gud.json'), 'utf8'));
  const abcCheck = checkAbcNoteLyricCounts(osg.abc, false);
  const expectedMeter = [24, 21, 18, 15];
  const meterMatch = JSON.stringify(abcCheck.phraseSyllables) === JSON.stringify(expectedMeter);
  const bar4Intact =
    osg.abc.includes('D2 z/2 F/2 F/2 F/2 |') &&
    osg.abc.includes('D2- D/2 F/2 F/2 B/2 |') &&
    osg.abc.includes('B2- B/2 F/2 F/2 B/2 |') &&
    !osg.abc.includes('D2 |\nw:');
  const app4Html = html.split('id="appendix-lesson-plan"')[1]?.split('id="extensions-homework"')[0] || '';
  const app4HasTable = app4Html.includes('00–15') && app4Html.includes('80–90');
  const stanzas2to3Ok =
    Array.isArray(l09.stanzas2to4) &&
    l09.stanzas2to4.length === 2 &&
    l09.stanzas2to4.every((stanza) => Array.isArray(stanza) && stanza.length === 4 && stanza.every((line) => html.includes(line)));
  const l09GlossaryOk =
    Array.isArray(l09.glossary) &&
    l09.glossary.length >= 8 &&
    l09.glossary.every((g) => Boolean(g.termEn && g.definitionEn));
  const studyToSingHtml = html.split('id="study-body"')[1].split('id="score-section"')[0];
  lessonSpecificOk =
    osg.measures.length === 17 &&
    abcCheck.ok &&
    meterMatch &&
    bar4Intact &&
    app4HasTable &&
    stanzas2to3Ok &&
    l09GlossaryOk &&
    !html.split('id="study-body"')[1].split('id="extended-ref-hymns"')[0].includes('&lt;small') &&
    html.includes('你真偉大') &&
    html.includes('祢真偉大') &&
    html.includes('O STORE GUD') &&
    html.includes('第 2 首') &&
    html.includes('Bb 大調') &&
    html.includes('4/4') &&
    html.includes('主啊我神！我每逢舉目觀看，你手所造一切奇妙大工；') &&
    html.includes('祢的大工遍滿了宇宙中。') &&
    html.includes('當我想到，神竟願差祂兒子，') &&
    html.includes('祢真偉大，何等偉大！') &&
    html.includes('詩篇 48:1') &&
    html.includes('看第 2–3 節') &&
    html.includes('版本演變卡') &&
    html.includes('Manna Music') &&
    html.includes('審校示例 1') &&
    html.includes('審校示例 2') &&
    html.includes('審校示例 3') &&
    html.includes('作業 9-A') &&
    html.includes('已依原譜轉錄旋律') &&
    !html.includes('尚未匯入完整譜檔') &&
    !html.includes('當我想起') &&
    !html.includes('祢手所造') &&
    !studyToSingHtml.includes('C 大調') &&
    !studyToSingHtml.includes('漫步林間聆聽鳥鳴') &&
    !studyToSingHtml.includes('想及神竟差獨生愛子') &&
    !studyToSingHtml.includes('四節動態') &&
    !studyToSingHtml.includes('第 4 節') &&
    html.includes('../assets/hymnal-scores/l09-o-store-gud-a.png') &&
    html.includes('../assets/hymnal-scores/l09-o-store-gud-b.png') &&
    distHtml.includes('../../assets/hymnal-scores/l09-o-store-gud-a.png') &&
    distHtml.includes('../../assets/hymnal-scores/l09-o-store-gud-b.png');
} else if (slug === 'lesson-10') {
  const l10 = JSON.parse(fs.readFileSync(path.join(process.cwd(), 'content', 'lesson-10.json'), 'utf8'));
  const qcg = JSON.parse(fs.readFileSync(path.join(process.cwd(), 'scores', 'qing-chen-ge.json'), 'utf8'));
  const abcCheck = checkAbcNoteLyricCounts(qcg.abc, false);
  const expectedMeter = [10, 10, 10, 10];
  const meterMatch = JSON.stringify(abcCheck.phraseSyllables) === JSON.stringify(expectedMeter);
  const stanzas2to3Ok =
    Array.isArray(l10.stanzas2to4) &&
    l10.stanzas2to4.length === 2 &&
    l10.stanzas2to4.every((stanza) => Array.isArray(stanza) && stanza.length === 4 && stanza.every((line) => html.includes(line)));
  const l10GlossaryOk =
    Array.isArray(l10.glossary) &&
    l10.glossary.length >= 8 &&
    l10.glossary.every((g) => Boolean(g.termEn && g.definitionEn));
  const app4Html = html.split('id="appendix-lesson-plan"')[1]?.split('</section>')[0] || '';
  const app4HasTable = app4Html.includes('00–15') && app4Html.includes('80–90');
  const studyToSingHtml = html.split('id="study-body"')[1].split('id="score-section"')[0];
  lessonSpecificOk =
    qcg.measures.length === 16 &&
    qcg.abc.includes('A G/2 E/2 D E | G3 z |]') &&
    !qcg.abc.includes('G4 |]') &&
    abcCheck.ok &&
    meterMatch &&
    stanzas2to3Ok &&
    l10GlossaryOk &&
    app4HasTable &&
    !/(聖靈運行|七言|4\+3|創世記 1:2|約翰福音 3|約翰福音第 3 章|位格聖靈|雄雞高聲叫|催我拜上蒼|拜上蒼)/.test(html) &&
    !html.split('id="study-body"')[1].split('id="extended-ref-hymns"')[0].includes('&lt;small') &&
    html.includes('《清晨歌》') &&
    (html.includes('Le P&#39;ing') || html.includes("Le P'ing")) &&
    html.includes('第 10 首') &&
    html.includes('G 大調') &&
    html.includes('4/4') &&
    html.includes('清早起來看，紅日出東方，') &&
    html.includes('懇求聖天父，將我妥保存，') &&
    html.includes('但願今天好，時刻靠耶穌，') &&
    html.includes('千千萬萬事，樣樣主幫扶。') &&
    html.includes('以賽亞書 6:5') &&
    html.includes('看第 2–3 節') &&
    html.includes('版本演變卡') &&
    html.includes('LEXICON') &&
    html.includes('完全的心') &&
    html.includes('審校示例 1') &&
    html.includes('審校示例 2') &&
    html.includes('審校示例 3') &&
    html.includes('作業 10-A') &&
    html.includes('已依原譜轉錄旋律') &&
    !html.includes('尚未匯入完整譜檔') &&
    !html.includes('待依《普天頌讚》終校') &&
    !html.includes('只有第 1 節公開文本') &&
    !studyToSingHtml.includes('第 425 首') &&
    !studyToSingHtml.includes('第 472 首') &&
    !studyToSingHtml.includes('C 大調') &&
    !studyToSingHtml.includes('參考音高') &&
    html.includes('../assets/hymnal-scores/l10-le-ping-a.png') &&
    html.includes('../assets/hymnal-scores/l10-le-ping-b.png') &&
    distHtml.includes('../../assets/hymnal-scores/l10-le-ping-a.png') &&
    distHtml.includes('../../assets/hymnal-scores/l10-le-ping-b.png');
} else if (slug === 'lesson-11') {
  const l11 = JSON.parse(fs.readFileSync(path.join(process.cwd(), 'content', 'lesson-11.json'), 'utf8'));
  const vdh = JSON.parse(fs.readFileSync(path.join(process.cwd(), 'scores', 'ville-du-havre.json'), 'utf8'));
  const abcCheck = checkAbcNoteLyricCounts(vdh.abc, false);
  const expectedMeter = [12, 18, 9, 15];
  const meterMatch = JSON.stringify(abcCheck.phraseSyllables) === JSON.stringify(expectedMeter);
  const barlineAndRestOk =
    vdh.abc.includes('A A G A |\nw: 時 遇 悲 傷') &&
    vdh.abc.includes('B2 G2 | A2 A A | B2 B B | G3 z |') &&
    vdh.abc.includes('c3 z |]') &&
    !vdh.abc.includes('G3 |\n') &&
    !vdh.abc.includes('c3 |]') &&
    !vdh.abc.includes('B2 G G');
  const stanzas2to3Ok =
    Array.isArray(l11.stanzas2to4) &&
    l11.stanzas2to4.length === 2 &&
    l11.stanzas2to4.every((stanza) => Array.isArray(stanza) && stanza.length === 2 && stanza.every((line) => html.includes(line)));
  const l11GlossaryOk =
    Array.isArray(l11.glossary) &&
    l11.glossary.length >= 8 &&
    l11.glossary.every((g) => Boolean(g.termEn && g.definitionEn));
  const app4Html = html.split('id="appendix-lesson-plan"')[1]?.split('</section>')[0] || '';
  const app4HasTable = app4Html.includes('00–15') && app4Html.includes('80–90');
  const studyToSingHtml = html.split('id="study-body"')[1].split('id="score-section"')[0];
  lessonSpecificOk =
    vdh.measures.length === 23 &&
    barlineAndRestOk &&
    abcCheck.ok &&
    meterMatch &&
    stanzas2to3Ok &&
    l11GlossaryOk &&
    app4HasTable &&
    !html.split('id="study-body"')[1].split('id="extended-ref-hymns"')[0].includes('&lt;small') &&
    html.includes('《我心靈得安寧》') &&
    html.includes('VILLE DU HAVRE') &&
    html.includes('第 359 首') &&
    html.includes('C 大調') &&
    html.includes('4/4') &&
    html.includes('有時享平安，如江河平又穩') &&
    html.includes('撒但雖來侵') &&
    html.includes('求主快再來') &&
    html.includes('我心靈得安寧，得安寧') &&
    html.includes('詩篇 49:15') &&
    html.includes('看第 2–3 節') &&
    html.includes('版本演變卡') &&
    html.includes('審校示例 1') &&
    html.includes('審校示例 2') &&
    html.includes('審校示例 3') &&
    html.includes('作業 11-A') &&
    html.includes('已依原譜轉錄旋律') &&
    !html.includes('尚未匯入完整譜檔') &&
    !html.includes('參考音高') &&
    !html.includes('作業 3-A') &&
    !html.includes('供第 3 課') &&
    !html.includes('Andante tranquillo') &&
    !studyToSingHtml.includes('波濤平靜常跟隨我') &&
    !studyToSingHtml.includes('悲傷如海浪') &&
    !studyToSingHtml.includes('滾滾不止') &&
    !studyToSingHtml.includes('四節主歌') &&
    html.includes('../assets/hymnal-scores/l11-ville-du-havre.png') &&
    distHtml.includes('../../assets/hymnal-scores/l11-ville-du-havre.png');
} else if (slug === 'lesson-12') {
  const l12 = JSON.parse(fs.readFileSync(path.join(process.cwd(), 'content', 'lesson-12.json'), 'utf8'));
  const oh = JSON.parse(fs.readFileSync(path.join(process.cwd(), 'scores', 'old-hundredth.json'), 'utf8'));
  const abcCheck = checkAbcNoteLyricCounts(oh.abc, false);
  const expectedMeter = [8, 8, 8, 10];
  const meterMatch = JSON.stringify(abcCheck.phraseSyllables) === JSON.stringify(expectedMeter);
  const barlineOk =
    oh.abc.includes('G2 G2 | F2 E2 | D2 G2 | A2 B3 |') &&
    oh.abc.includes('B2 B2 | B2 A2 | G2 c2 | B2 A3 |') &&
    oh.abc.includes('B2 B2 | B2 A2 | G2 E2 | F2 G3 |') &&
    oh.abc.includes('d2 B2 | G2 A2 | c2 B2 | A2 G3 | G2 G2 |]') &&
    !oh.abc.includes('B3 B2') &&
    !oh.abc.includes('G3 d2');
  const l12GlossaryOk =
    Array.isArray(l12.glossary) &&
    l12.glossary.length >= 8 &&
    l12.glossary.every((g) => Boolean(g.termEn && g.definitionEn));
  const app4Html = html.split('id="appendix-lesson-plan"')[1]?.split('</section>')[0] || '';
  const app4HasTable = app4Html.includes('00–15') && app4Html.includes('75–90');
  const singToScoreHtml = html.split('id="sing-first"')[1].split('id="four-dimensions"')[0];
  lessonSpecificOk =
    oh.measures.length === 17 &&
    oh.abc.includes('M:none') &&
    barlineOk &&
    abcCheck.ok &&
    meterMatch &&
    !l12.stanzas2to4 &&
    l12GlossaryOk &&
    app4HasTable &&
    !html.split('id="study-body"')[1].split('id="extended-ref-hymns"')[0].includes('&lt;small') &&
    html.includes('《三一頌（1）》') &&
    html.includes('OLD 100th') &&
    html.includes('第 256 首') &&
    html.includes('G 大調') &&
    html.includes('原譜未印拍號') &&
    html.includes('讚美真神萬福之根') &&
    html.includes('讚美聖父聖子聖靈。阿們。') &&
    html.includes('以弗所書 1:3') &&
    html.includes('版本演變卡') &&
    html.includes('審校示例 1') &&
    html.includes('審校示例 2') &&
    html.includes('審校示例 3') &&
    html.includes('作業 12-A') &&
    html.includes('已依原譜轉錄旋律') &&
    !html.includes('尚未匯入完整譜檔') &&
    !html.includes('參考音高') &&
    !html.includes('Maestoso') &&
    !singToScoreHtml.includes('萬福之源') &&
    !singToScoreHtml.includes('都當頌揚') &&
    !singToScoreHtml.includes('C 大調') &&
    !singToScoreHtml.includes('移調對照') &&
    html.includes('../assets/hymnal-scores/l12-old-hundredth.png') &&
    distHtml.includes('../../assets/hymnal-scores/l12-old-hundredth.png');
}

const isRound2 = html.includes('data-round2-layout="1">');

const checks = {
  slug,
  fileSizeKB: Math.round(Buffer.byteLength(html, 'utf8') / 1024),
  rootAndDistSynced:
    html
      .replace(/\.\.\/\.\.\/\.\.\/hymn\//g, '../../hymn/')
      .replace(/\.\.\/\.\.\/reference-hymns\.html/g, '../reference-hymns.html')
      .replace(/\.\.\/\.\.\/assets\/hymnal-scores\//g, '../assets/hymnal-scores/') ===
    distHtml
      .replace(/\.\.\/\.\.\/\.\.\/hymn\//g, '../../hymn/')
      .replace(/\.\.\/\.\.\/reference-hymns\.html/g, '../reference-hymns.html')
      .replace(/\.\.\/\.\.\/assets\/hymnal-scores\//g, '../assets/hymnal-scores/'),
  noExternalHttpDeps: !/https?:\/\/[^\s"']+\.(css|js)/i.test(html),
  noForbiddenWords: !/(空白佔位|不會假造)/.test(html),
  lessonSpecificClean: lessonSpecificOk,
  hasTwoLevelCourseSidebar:
    html.includes('--sidebar-width: 260px') &&
    html.includes('12 週課題') &&
    (html.match(/<li data-week="\d+"/g) || []).length === 12 &&
    (html.match(/class="week-short-link/g) || []).length === 12 &&
    html.includes(`data-week="${weekNum}" class="is-active-week"`) &&
    (html.match(/class="week-short-link is-active"/g) || []).length === 1 &&
    (html.match(/class="sidebar-subnav is-lesson-subnav"/g) || []).length === 1 &&
    !html.includes('week-tree-children'),
  hasLayoutNavigation: isRound2
    ? html.includes('class="topbar-jump-row"') &&
      html.includes('href="#study-body">課文</a>') &&
      html.includes('href="#sing-first">詩歌</a>') &&
      html.includes('id="topbarAppBtn"') &&
      html.includes('id="appendix-lesson-plan"') &&
      html.includes('附錄四：教案') &&
      !html.includes('id="intro-card"') &&
      !html.includes('本週門') &&
      !html.includes('class="linked-courses"') &&
      !html.includes('class="mobile-bottom-bar"') &&
      html.includes('setUpAudio') &&
      html.includes('看簡譜（')
    : html.includes('class="lesson-jump-bar"') &&
      html.includes('href="#sing-first"') &&
      html.includes('href="#intro-card"') &&
      html.includes('href="#score-section"') &&
      html.includes('href="#study-body"') &&
      html.includes('href="#extensions-homework"') &&
      html.includes('href="#lesson-wrapup"') &&
      html.includes('href="#glossary"') &&
      html.includes('class="mobile-shortcut-btn primary">先唱</a>') &&
      html.includes('href="#score-section" class="mobile-shortcut-btn">唱譜</a>') &&
      html.includes('href="#extensions-homework" class="mobile-shortcut-btn">實踐</a>'),
  noSlicedJianpuCards: !html.includes('class="jp-measure"'),
  hasContinuousPhraseRows:
    html.includes('class="phrase-row"') &&
    html.includes('jp-cell') &&
    html.includes('parseAbcToPhraseRows'),
  hasTrueTranspose:
    html.includes('visualTranspose: state.transpose') &&
    html.includes('midiTranspose: state.transpose'),
  hasExpectedProofingBadge: html.includes(expectedBadge),
  hasSamePageGlossary:
    html.includes('id="glossary"') &&
    /id="glossary-[a-z0-9-]+"/.test(html),
  hasScoreFirstOrder: isRound2
    ? !html.includes('class="original-score-details"') &&
      html.includes('id="original-score"') &&
      html.indexOf('id="study-body"') < html.indexOf('id="takeaway-three"') &&
      html.indexOf('id="takeaway-three"') < html.indexOf('id="original-score"') &&
      html.indexOf('id="original-score"') < html.indexOf('id="sing-first"') &&
      html.indexOf('id="sing-first"') < html.indexOf('id="score-section"') &&
      html.indexOf('id="score-section"') < html.indexOf('id="extended-ref-hymns"')
    : !html.includes('class="original-score-details"') &&
      html.includes('id="original-score"') &&
      html.indexOf('id="original-score"') < html.indexOf('id="sing-first"') &&
      html.indexOf('id="sing-first"') < html.indexOf('id="score-section"') &&
      html.indexOf('id="score-section"') < html.indexOf('id="takeaway-three"') &&
      html.indexOf('id="takeaway-three"') < html.indexOf('id="intro-card"') &&
      html.indexOf('id="intro-card"') < html.indexOf('id="study-body"'),
  hasFootnotes: html.includes('id="fn-1"') && html.includes('id="fnref-1"'),
  hasPrintStyles: html.includes('@media print'),
  noRawAppendixWikiLinks:
    !html.includes('[[appendix-') && !distHtml.includes('[[appendix-'),
};

const failed = Object.entries(checks).filter(([, v]) => typeof v === 'boolean' && !v);
if (failed.length > 0) {
  console.error(JSON.stringify(checks, null, 2));
  console.error('FAILED CHECKS:', failed.map(([k]) => k).join(', '));
  process.exit(1);
}
console.log(`VERIFIED ${slug} (${checks.fileSizeKB} KB)`);
