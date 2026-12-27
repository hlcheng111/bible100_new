(function () {
  var SCORE = window.__HYMN_SCORE__;
  var CFG = window.__HYMN_PLAYER_CONFIG__ || {};
  var root = document.getElementById('hymnScorePlayer');
  if (!SCORE || !root) return;

  var SHORT_KEY_MAP = {
    '-6': '1 = Gb', '-5': '1 = G', '-4': '1 = Ab', '-3': '1 = A',
    '-2': '1 = Bb', '-1': '1 = B', '0': '1 = C', '1': '1 = Db',
    '2': '1 = D', '3': '1 = Eb', '4': '1 = E', '5': '1 = F', '6': '1 = F#'
  };

  var TRANSPOSE_OPTIONS = [
    { val: -6, label: '-6 (Gb大調 / 1=Gb)' },
    { val: -5, label: '-5 (G大調 / 1=G)' },
    { val: -4, label: '-4 (Ab大調 / 1=Ab)' },
    { val: -3, label: '-3 (A大調 / 1=A)' },
    { val: -2, label: '-2 (Bb大調 / 1=Bb)' },
    { val: -1, label: '-1 (B大調 / 1=B)' },
    { val: 0, label: '0 (C大調原譜 / 1=C)' },
    { val: 1, label: '+1 (Db大調 / 1=Db)' },
    { val: 2, label: '+2 (D大調 / 1=D)' },
    { val: 3, label: '+3 (Eb大調 / 1=Eb)' },
    { val: 4, label: '+4 (E大調 / 1=E)' },
    { val: 5, label: '+5 (F大調 / 1=F)' },
    { val: 6, label: '+6 (F#大調 / 1=F#)' }
  ];

  var NOTE_TO_ABC = {
    C4: 'C', D4: 'D', E4: 'E', F4: 'F', 'F#4': '^F', G4: 'G', A4: 'A', B4: 'B',
    C5: 'c', D5: 'd', E5: 'e', F5: 'f', 'F#5': '^f', G5: 'g', A5: 'a', B5: 'b'
  };

  var ABC_TO_JIANPU = {
    C: '1', D: '2', E: '3', F: '4', '^F': '#4', _G: 'b5', G: '5', '^G': '#5', _A: 'b6', A: '6', _B: 'b7', B: '7',
    c: '1̇', d: '2̇', e: '3̇', f: '4̇', '^f': '#4̇', _g: 'b5̇', g: '5̇', a: '6̇', b: '7̇',
    z: '0'
  };

  function toAbcToken(noteGroup) {
    var s = String(noteGroup || '').trim();
    if (!s || s === '—' || s === '-') return 'z';
    var parts = s.split('-').filter(Boolean);
    if (parts.length === 1) return NOTE_TO_ABC[parts[0]] || 'C';
    if (parts.length === 2) return (NOTE_TO_ABC[parts[0]] || 'C') + '1/2' + (NOTE_TO_ABC[parts[1]] || 'C') + '1/2';
    var dur = parts.length === 3 ? '1/3' : '1/4';
    return parts.map(function (p) { return (NOTE_TO_ABC[p] || 'C') + dur; }).join('');
  }

  function buildFallbackAbc(measures, bpm) {
    var meter = (SCORE.timeSignature || '4/4').indexOf('3/4') !== -1 ? '3/4' : '4/4';
    var lines = [];
    for (var i = 0; i < measures.length; i += 4) {
      var chunk = measures.slice(i, i + 4);
      var barStr = chunk.map(function (m) {
        var notes = (m.staffNotes || []).slice(0, meter === '3/4' ? 3 : 4);
        return notes.map(toAbcToken).join(' ');
      }).join(' | ');
      var lyrStr = chunk.map(function (m) {
        var lyrs = (m.lyrics || []).slice(0, meter === '3/4' ? 3 : 4);
        return lyrs.map(function (l) {
          var clean = String(l || '').replace(/\s+/g, '');
          return !clean || clean === '—' ? '*' : clean;
        }).join(' ');
      }).join(' ');
      lines.push(barStr + ' |\nw: ' + lyrStr);
    }
    return ['X:1', 'T:' + (SCORE.title || 'Hymn'), 'M:' + meter, 'L:1/4', 'Q:1/4=' + bpm, 'K:C', lines.join('\n') + ']'].join('\n');
  }

  // Derive continuous Phrase Rows directly from single-source ABC string
  function splitBarTokens(bar) {
    var raw = bar.trim().split(/\s+/).filter(Boolean);
    var out = [];
    var inSlur = false;
    raw.forEach(function (tok) {
      var opens = (tok.match(/\(/g) || []).length;
      var closes = (tok.match(/\)/g) || []).length;
      var clean = tok.replace(/[()]/g, '');
      // Split beamed eighth-note groups like A/B/ or F/E/ into individual eighth tokens
      var slashMatches = clean.match(/[\^_=]?[A-Ga-gz]\d*(?:\/\d*)?/g);
      if (slashMatches && slashMatches.length > 1 && clean.indexOf('/') !== -1) {
        slashMatches.forEach(function (sub, idx) {
          var isEighth = sub.indexOf('/') !== -1 || clean.indexOf('/') !== -1;
          var noteTok = isEighth && sub.indexOf('/') === -1 ? sub + '/' : sub;
          out.push({
            tok: noteTok,
            slurStart: (opens > 0 && idx === 0),
            slurEnd: (closes > 0 && idx === slashMatches.length - 1),
            inSlur: inSlur || opens > 0
          });
        });
      } else {
        out.push({
          tok: clean,
          slurStart: opens > 0,
          slurEnd: closes > 0,
          inSlur: inSlur || opens > 0
        });
      }
      if (opens > closes) inSlur = true;
      else if (closes > opens) inSlur = false;
    });
    return out;
  }

  function parseAbcToPhraseRows(abcStr) {
    var rows = [];
    var barCounter = 1;
    var carryMeasure = false;
    var pos = 0;
    var rawLines = abcStr.split(/\r?\n/);

    for (var i = 0; i < rawLines.length; i++) {
      var rawLine = rawLines[i];
      var lineStart = pos;
      var lineEnd = pos + rawLine.length;
      pos = lineEnd + 1;

      var line = rawLine.trim();
      if (!line || /^[A-Za-z]:/.test(line) || line.indexOf('%') === 0) continue;

      var nextRaw = rawLines[i + 1] || '';
      var nextLine = nextRaw.trim();
      var lyricTokens = [];
      if (nextLine.indexOf('w:') === 0) {
        lyricTokens = nextLine.slice(2).trim().split(/\s+/);
        pos += nextRaw.length + 1;
        i++;
      }

      var endsWithBar = /(?:\||\|\]|\|\||\|:)\s*$/.test(line);
      var bars = line.replace(/\|\]|\|\||\|:/g, '|').split('|').map(function (b) { return b.trim(); }).filter(Boolean);
      if (bars.length === 0) continue;

      var startM = barCounter;
      var totalBars = bars.length;
      if (carryMeasure) {
        barCounter += Math.max(0, totalBars - 1);
      } else {
        barCounter += totalBars;
      }
      var endM = endsWithBar ? (barCounter - 1) : barCounter;
      if (!endsWithBar) {
        barCounter = endM;
        carryMeasure = true;
      } else {
        carryMeasure = false;
      }

      var lyrIdx = 0;
      var cells = [];
      bars.forEach(function (bar, bIdx) {
        if (bIdx === 0 && !(i > 0 && !endsWithBar && bIdx === 0)) {
          cells.push({ type: 'barline' });
        } else if (bIdx > 0) {
          cells.push({ type: 'barline' });
        }
        var items = splitBarTokens(bar);
        items.forEach(function (item) {
          var m = item.tok.match(/^([\^_=]?[A-Ga-gz])(\d*\.?\/?\d*)?/);
          if (!m) return;
          var pitch = m[1];
          var dur = m[2] || '';
          var deg = ABC_TO_JIANPU[pitch] || pitch;
          var isEighth = dur.indexOf('/') !== -1;
          if (dur === '2') deg += '-';
          else if (dur === '2.' || dur === '3') deg += '--';
          else if (dur === '4') deg += '---';

          if (pitch === 'z') {
            cells.push({ type: 'cell', note: '0', word: '', isRest: true, isEighth: isEighth, slurStart: item.slurStart, slurEnd: item.slurEnd });
          } else {
            var rawLyr = lyrIdx < lyricTokens.length ? lyricTokens[lyrIdx++] : '';
            var word = rawLyr === '*' ? '—' : rawLyr;
            cells.push({ type: 'cell', note: deg, word: word, isRest: false, isEighth: isEighth, slurStart: item.slurStart, slurEnd: item.slurEnd });
          }
        });
      });
      if (endsWithBar) cells.push({ type: 'barline' });

      rows.push({
        phraseNo: rows.length + 1,
        startMeasure: startM,
        endMeasure: endM,
        startChar: lineStart,
        endChar: lineEnd,
        cells: cells
      });
    }
    return rows;
  }

  var state = {
    transpose: 0,
    bpm: 88,
    program: 19,
    metronome: false,
    loop: false,
    customAbc: null,
    isPlaying: false,
    isPaused: false,
    visualObj: null,
    synth: null,
    audioCtx: null,
    timingCallbacks: null,
    phraseRows: [],
    lastEventPitches: []
  };

  function getActiveAbc() {
    var base = state.customAbc || SCORE.abc || buildFallbackAbc(SCORE.measures || [], state.bpm);
    if (/Q:1\/4=\d+/.test(base)) {
      base = base.replace(/Q:1\/4=\d+/, 'Q:1/4=' + state.bpm);
    }
    return base;
  }

  function renderUI() {
    var optsHtml = TRANSPOSE_OPTIONS.map(function (o) {
      return '<option value="' + o.val + '"' + (o.val === 0 ? ' selected' : '') + '>' + o.label + '</option>';
    }).join('');

    var programHtml = CFG.hideProgramSelect
      ? ''
      : '<label class="sc-label">音色：' +
          '<select id="hymnProgramSel" class="sc-select">' +
            '<option value="19" selected>管風琴 (Church Organ)</option>' +
            '<option value="0">鋼琴 (Acoustic Grand)</option>' +
            '<option value="40">小提琴 (Violin)</option>' +
          '</select>' +
        '</label>';

    var keyboardHtml = CFG.enableColorKeyboard
      ? '<div id="hymnColorKeyboard" data-hymn-keyboard data-transpose="' + state.transpose + '"></div>'
      : '';

    var jianpuBoxHtml = CFG.collapseJianpu
      ? '<details id="jianpuSyncBox" class="jianpu-sync-box jianpu-collapsible">' +
          '<summary class="jianpu-sync-head">' +
            '<strong id="jianpuSyncTitle">看簡譜（1 = C）</strong>' +
            '<span class="jianpu-sync-tip">展開檢視首調簡譜對照</span>' +
          '</summary>' +
          '<div id="jianpuSyncGrid" class="jianpu-sync-grid" style="margin-top:0.65rem;"></div>' +
        '</details>'
      : '<div id="jianpuSyncBox" class="jianpu-sync-box">' +
          '<div class="jianpu-sync-head">' +
            '<strong id="jianpuSyncTitle">首調簡譜連續樂句對照（1 = C，' + (SCORE.timeSignature || '4/4') + '）</strong>' +
            '<span class="jianpu-sync-tip">與五線譜共用單一譜源，播放時自動高亮當前樂句</span>' +
          '</div>' +
          '<div id="jianpuSyncGrid" class="jianpu-sync-grid"></div>' +
        '</div>';

    root.innerHTML =
      '<div class="score-controls" role="toolbar" aria-label="互動樂譜控制列">' +
        '<div class="ctrl-row">' +
          '<button type="button" id="hymnPlayBtn" class="sc-btn primary">▶ 播放</button>' +
          '<button type="button" id="hymnPauseBtn" class="sc-btn">⏸ 暫停</button>' +
          '<button type="button" id="hymnStopBtn" class="sc-btn">■ 停止</button>' +
          '<span id="hymnPlayError" class="sc-play-error" role="alert" hidden></span>' +
        '</div>' +
        '<details class="score-advanced-ctrl">' +
          '<summary>進階：轉調 / 速度' + (CFG.hideProgramSelect ? '' : ' / 音色') + ' / 匯入譜檔</summary>' +
          '<div class="ctrl-row" style="margin-top:0.55rem;">' +
            '<button type="button" id="hymnMetroBtn" class="sc-btn" aria-pressed="false">節拍器：關</button>' +
            '<button type="button" id="hymnLoopBtn" class="sc-btn" aria-pressed="false">循環：關</button>' +
            '<label class="sc-label">即時轉調：' +
              '<select id="hymnTransposeSel" class="sc-select">' + optsHtml + '</select>' +
            '</label>' +
            '<label class="sc-label">速度：' +
              '<input id="hymnBpmRange" type="range" min="60" max="140" value="' + state.bpm + '" /> ' +
              '<span id="hymnBpmVal">' + state.bpm + '</span> BPM' +
            '</label>' +
            programHtml +
            '<label class="sc-btn file-btn">載入 ABC / MusicXML' +
              '<input type="file" id="hymnFileInput" accept=".abc,.txt,.xml,.musicxml" hidden />' +
            '</label>' +
          '</div>' +
        '</details>' +
      '</div>' +
      keyboardHtml +
      '<div id="hymnPaper" class="abcjs-paper"></div>' +
      jianpuBoxHtml;
  }

  function renderPhraseRows(abcStr) {
    state.phraseRows = parseAbcToPhraseRows(abcStr);
    var grid = document.getElementById('jianpuSyncGrid');
    if (!grid) return;
    var byPhrase = SCORE.phraseMode === 'byPhrase';
    var phraseLabels = SCORE.phraseLabels || {};
    grid.innerHTML = state.phraseRows.map(function (row, idx) {
      var cellsHtml = (row.cells || []).map(function (c) {
        if (c.type === 'barline') {
          return '<span class="jp-barline" aria-hidden="true">|</span>';
        }
        var restCls = c.isRest ? ' is-rest' : '';
        var eighthCls = c.isEighth ? ' is-eighth' : '';
        var prefix = c.slurStart ? '(' : '';
        var suffix = c.slurEnd ? ')' : '';
        var wordHtml = c.word ? c.word : '&nbsp;';
        return (
          '<span class="jp-cell' + restCls + eighthCls + '">' +
            '<span class="jp-note">' + prefix + c.note + suffix + '</span>' +
            '<span class="jp-word">' + wordHtml + '</span>' +
          '</span>'
        );
      }).join('');
      var rangeText = byPhrase ? ('第 ' + row.phraseNo + ' 句') : ('m.' + row.startMeasure + '–' + row.endMeasure);
      var labelBadge = byPhrase && phraseLabels[String(row.phraseNo)]
        ? '<span class="jp-phrase-badge">' + phraseLabels[String(row.phraseNo)] + '</span>'
        : '';
      return (
        '<div class="phrase-row" data-row-idx="' + idx + '" data-start="' + row.startMeasure + '" data-end="' + row.endMeasure + '" data-start-char="' + row.startChar + '" data-end-char="' + row.endChar + '">' +
          '<div class="phrase-range">' + labelBadge + '<span>' + rangeText + '</span></div>' +
          '<div class="phrase-content">' +
            '<div class="jp-phrase-cells">' + cellsHtml + '</div>' +
          '</div>' +
        '</div>'
      );
    }).join('');
  }

  function ensureAudioCtx() {
    if (window.HymnKeyboard && typeof window.HymnKeyboard.getAudioContext === 'function') {
      state.audioCtx = window.HymnKeyboard.getAudioContext();
    } else if (!state.audioCtx) {
      var AC = window.AudioContext || window.webkitAudioContext;
      if (AC) state.audioCtx = new AC();
    }
    if (state.audioCtx && state.audioCtx.state === 'suspended') {
      state.audioCtx.resume().catch(function () {});
    }
    return state.audioCtx;
  }

  function setPlayError(msg) {
    var errEl = document.getElementById('hymnPlayError');
    if (!errEl) return;
    if (msg) {
      errEl.textContent = msg;
      errEl.hidden = false;
    } else {
      errEl.textContent = '';
      errEl.hidden = true;
    }
  }

  function clickMetronome() {
    if (!state.metronome) return;
    var ctx = ensureAudioCtx();
    if (!ctx) return;
    try {
      var osc = ctx.createOscillator();
      var gain = ctx.createGain();
      osc.frequency.value = 880;
      gain.gain.setValueAtTime(0.08, ctx.currentTime);
      gain.gain.exponentialRampToValueAtTime(0.001, ctx.currentTime + 0.04);
      osc.connect(gain);
      gain.connect(ctx.destination);
      osc.start();
      osc.stop(ctx.currentTime + 0.045);
    } catch (e) {}
  }

  function highlightByEvent(ev) {
    var sc = ev && typeof ev.startChar === 'number' ? ev.startChar : null;
    var mno = ev && ev.measureNumber !== undefined ? (ev.measureNumber + 1) : -1;
    var rows = document.querySelectorAll('.phrase-row');
    var matchedByChar = false;
    if (sc !== null) {
      rows.forEach(function (el) {
        var a = Number(el.getAttribute('data-start-char'));
        var b = Number(el.getAttribute('data-end-char'));
        if (sc >= a && sc <= b) {
          el.classList.add('is-playing');
          matchedByChar = true;
        } else {
          el.classList.remove('is-playing');
        }
      });
    }
    if (!matchedByChar) {
      rows.forEach(function (el) {
        var s = Number(el.getAttribute('data-start'));
        var e = Number(el.getAttribute('data-end'));
        if (mno >= s && mno <= e) {
          el.classList.add('is-playing');
        } else {
          el.classList.remove('is-playing');
        }
      });
    }
  }

  function ensureCursorSvg() {
    var svg = document.querySelector('#hymnPaper svg');
    if (!svg) return null;
    var cursor = svg.querySelector('.abcjs-cursor');
    if (!cursor) {
      cursor = document.createElementNS('http://www.w3.org/2000/svg', 'line');
      cursor.setAttribute('class', 'abcjs-cursor');
      cursor.setAttribute('x1', 0);
      cursor.setAttribute('y1', 0);
      cursor.setAttribute('x2', 0);
      cursor.setAttribute('y2', 0);
      svg.appendChild(cursor);
    }
    return cursor;
  }

  function renderScore() {
    var jpTitle = document.getElementById('jianpuSyncTitle');
    if (jpTitle) {
      var shortKey = SHORT_KEY_MAP[String(state.transpose)] || '1 = C';
      if (CFG.collapseJianpu) {
        jpTitle.textContent = '看簡譜（' + shortKey + '）';
      } else {
        jpTitle.textContent = '首調簡譜連續樂句對照（' + shortKey + '，' + (SCORE.timeSignature || '4/4') + '）';
      }
    }

    var abc = getActiveAbc();
    renderPhraseRows(abc);

    var kbEl = document.getElementById('hymnColorKeyboard');
    if (kbEl && window.HymnKeyboard) {
      window.HymnKeyboard.setKey(kbEl, state.transpose);
    }

    if (typeof window.ABCJS === 'undefined') {
      document.getElementById('hymnPaper').innerHTML =
        '<p style="padding:1rem;color:#526075;">五線譜引擎載入中，請確認 assets/abcjs-basic-min.js 存在。</p>';
      return;
    }

    // True visualTranspose: transposes both key signature & note positions on visualObj
    var tunes = window.ABCJS.renderAbc('hymnPaper', abc, {
      responsive: 'resize',
      staffwidth: 820,
      add_classes: true,
      visualTranspose: state.transpose
    });
    state.visualObj = tunes && tunes[0] ? tunes[0] : null;
    if (state.visualObj && typeof state.visualObj.setUpAudio === 'function') {
      try { state.visualObj.setUpAudio({ chordsOff: true }); } catch (e) {}
    }
  }

  function stopPlayback() {
    state.isPlaying = false;
    state.isPaused = false;
    state.lastEventPitches = [];
    if (state.synth) {
      try { state.synth.stop(); } catch (e) {}
    }
    if (state.timingCallbacks) {
      try { state.timingCallbacks.stop(); } catch (e) {}
      state.timingCallbacks = null;
    }
    if (window.HymnKeyboard) {
      var kbEl = document.getElementById('hymnColorKeyboard');
      if (kbEl && window.HymnKeyboard.clearPlayLights) window.HymnKeyboard.clearPlayLights(kbEl);
      window.HymnKeyboard.stopAllTones();
    }
    highlightByEvent(null);
    var cursor = document.querySelector('#hymnPaper .abcjs-cursor');
    if (cursor) {
      cursor.setAttribute('x1', 0);
      cursor.setAttribute('x2', 0);
      cursor.setAttribute('y1', 0);
      cursor.setAttribute('y2', 0);
    }
  }

  function handleTimingEvent(ev) {
    var kbEl = document.getElementById('hymnColorKeyboard');
    if (!ev) {
      if (state.loop && state.isPlaying) {
        setTimeout(startPlayback, 60);
      } else {
        stopPlayback();
      }
      return;
    }
    var cursor = ensureCursorSvg();
    if (cursor && ev.left !== undefined) {
      cursor.setAttribute('x1', ev.left - 2);
      cursor.setAttribute('x2', ev.left - 2);
      cursor.setAttribute('y1', ev.top);
      cursor.setAttribute('y2', ev.top + ev.height);
    }
    if (ev.measureNumber !== undefined || typeof ev.startChar === 'number') {
      highlightByEvent(ev);
    }
    if (kbEl && window.HymnKeyboard) {
      if (window.HymnKeyboard.clearPlayLights) window.HymnKeyboard.clearPlayLights(kbEl);
      var curPitches = [];
      if (ev.midiPitches && ev.midiPitches.length) {
        ev.midiPitches.forEach(function (p) {
          if (p && typeof p.pitch === 'number') {
            var durSec = Math.min(3.5, Math.max(0.12, ((p.duration || 0.25) * 4) * (60 / state.bpm)));
            var targetPitch = CFG.useOfflineSynth ? (p.pitch + state.transpose) : p.pitch;
            var isRepeatedSamePitch = state.lastEventPitches.indexOf(targetPitch) !== -1;
            var startDelay = isRepeatedSamePitch ? 0.04 : 0;
            var playDur = isRepeatedSamePitch ? Math.max(0.06, durSec - 0.04) : durSec;
            curPitches.push(targetPitch);
            if (CFG.useOfflineSynth) {
              window.HymnKeyboard.playTone(targetPitch, playDur, { startDelay: startDelay });
            }
            window.HymnKeyboard.lightUp(kbEl, targetPitch, Math.round(playDur * 920), Math.round(startDelay * 1000));
          }
        });
      }
      state.lastEventPitches = curPitches;
    }
  }

  function startPlayback() {
    setPlayError('');
    var ctx = ensureAudioCtx();
    if (!state.visualObj || !window.ABCJS) {
      setPlayError('樂譜尚未載入完成，無法播放。');
      return;
    }
    if (!ctx) {
      setPlayError('目前瀏覽器不支援 Web Audio 音訊播放。');
      return;
    }

    if (CFG.useOfflineSynth) {
      if (state.isPaused && state.timingCallbacks && typeof state.timingCallbacks.start === 'function') {
        state.isPlaying = true;
        state.isPaused = false;
        state.timingCallbacks.start();
        return;
      }
      stopPlayback();
      try {
        if (typeof state.visualObj.setUpAudio === 'function') {
          state.visualObj.setUpAudio({ chordsOff: true });
        }
        state.isPlaying = true;
        state.isPaused = false;
        state.timingCallbacks = new window.ABCJS.TimingCallbacks(state.visualObj, {
          qpm: state.bpm,
          beatCallback: function () {
            clickMetronome();
          },
          eventCallback: handleTimingEvent
        });
        state.timingCallbacks.start();
      } catch (err) {
        state.isPlaying = false;
        setPlayError('播放啟動失敗：' + (err && err.message ? err.message : '未知錯誤'));
      }
      return;
    }

    stopPlayback();
    if (!window.ABCJS.synth || !window.ABCJS.synth.supportsAudio()) {
      setPlayError('目前瀏覽器不支援合成音訊播放。');
      return;
    }
    var resumePromise = ctx.state === 'suspended' ? ctx.resume() : Promise.resolve();
    resumePromise.then(function () {
      var synth = new window.ABCJS.synth.CreateSynth();
      state.synth = synth;
      return synth.init({
        audioContext: ctx,
        visualObj: state.visualObj,
        options: {
          program: state.program,
          chordsOff: true,
          midiTranspose: state.transpose
        }
      }).then(function () {
        return synth.prime();
      }).then(function () {
        state.isPlaying = true;
        if (window.ABCJS.TimingCallbacks) {
          state.timingCallbacks = new window.ABCJS.TimingCallbacks(state.visualObj, {
            beatCallback: function () {
              clickMetronome();
            },
            eventCallback: handleTimingEvent
          });
          state.timingCallbacks.start();
        }
        synth.start();
      });
    }).catch(function (err) {
      state.isPlaying = false;
      setPlayError('播放啟動失敗：' + (err && err.message ? err.message : '未知錯誤'));
    });
  }

  function bindEvents() {
    document.getElementById('hymnPlayBtn').addEventListener('click', startPlayback);
    document.getElementById('hymnPauseBtn').addEventListener('click', function () {
      if (state.synth) try { state.synth.pause(); } catch (e) {}
      if (state.timingCallbacks) try { state.timingCallbacks.pause(); } catch (e) {}
      if (window.HymnKeyboard) {
        var kbEl = document.getElementById('hymnColorKeyboard');
        if (kbEl && window.HymnKeyboard.clearPlayLights) window.HymnKeyboard.clearPlayLights(kbEl);
        window.HymnKeyboard.stopAllTones();
      }
      state.isPlaying = false;
      state.isPaused = true;
    });

    // Auto-expand Jianpu when printing
    var wasJianpuOpen = false;
    window.addEventListener('beforeprint', function () {
      var box = document.getElementById('jianpuSyncBox');
      if (box && box.tagName === 'DETAILS') {
        wasJianpuOpen = box.open;
        box.open = true;
      }
    });
    window.addEventListener('afterprint', function () {
      var box = document.getElementById('jianpuSyncBox');
      if (box && box.tagName === 'DETAILS' && !wasJianpuOpen) {
        box.open = false;
      }
    });
    document.getElementById('hymnStopBtn').addEventListener('click', stopPlayback);

    document.getElementById('hymnMetroBtn').addEventListener('click', function (e) {
      state.metronome = !state.metronome;
      e.target.textContent = state.metronome ? '節拍器：開' : '節拍器：關';
      e.target.setAttribute('aria-pressed', state.metronome ? 'true' : 'false');
    });

    document.getElementById('hymnLoopBtn').addEventListener('click', function (e) {
      state.loop = !state.loop;
      e.target.textContent = state.loop ? '循環：開' : '循環：關';
      e.target.setAttribute('aria-pressed', state.loop ? 'true' : 'false');
    });

    document.getElementById('hymnTransposeSel').addEventListener('change', function (e) {
      state.transpose = parseInt(e.target.value, 10) || 0;
      stopPlayback();
      renderScore();
    });

    var bpmRange = document.getElementById('hymnBpmRange');
    bpmRange.addEventListener('input', function (e) {
      state.bpm = parseInt(e.target.value, 10) || 88;
      document.getElementById('hymnBpmVal').textContent = state.bpm;
    });
    bpmRange.addEventListener('change', function () {
      stopPlayback();
      renderScore();
    });

    var progSel = document.getElementById('hymnProgramSel');
    if (progSel) {
      progSel.addEventListener('change', function (e) {
        state.program = parseInt(e.target.value, 10) || 19;
        if (state.isPlaying) startPlayback();
      });
    }

    document.getElementById('hymnFileInput').addEventListener('change', function (e) {
      var file = e.target.files && e.target.files[0];
      if (!file) return;
      var reader = new FileReader();
      reader.onload = function (ev) {
        var text = String(ev.target.result || '');
        if (file.name.endsWith('.abc') || text.indexOf('X:') !== -1) {
          state.customAbc = text;
          stopPlayback();
          renderScore();
        } else {
          alert('已載入檔案：' + file.name + '（MusicXML 外掛介面已就緒，請匯出為 ABC 格式即可直接渲染與轉調）。');
        }
      };
      reader.readAsText(file);
    });
  }

  renderUI();
  bindEvents();
  renderScore();
})();
