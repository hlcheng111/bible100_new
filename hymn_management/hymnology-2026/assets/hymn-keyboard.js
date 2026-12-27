(function (global) {
  'use strict';

  var STYLE_ID = 'hymn-keyboard-styles';
  var DEGREE_COLORS = {
    1: { bg: '#fde2e4', active: '#f2747d', border: '#d94854', blackBg: '#f9bfc4' },
    2: { bg: '#fdebd0', active: '#f5a623', border: '#c97a08', blackBg: '#fad7a0' },
    3: { bg: '#fcf3cf', active: '#e6c229', border: '#b5940c', blackBg: '#f9e79f' },
    4: { bg: '#d4efdf', active: '#48b878', border: '#23874f', blackBg: '#a9dfbf' },
    5: { bg: '#d6eaf8', active: '#4da3e0', border: '#1f6fa8', blackBg: '#aed6f1' },
    6: { bg: '#d9e2f3', active: '#5b7cfa', border: '#3452c7', blackBg: '#b8c8ec' },
    7: { bg: '#ebdef0', active: '#a569bd', border: '#783f91', blackBg: '#d7bde2' }
  };

  var SEMITONE_META = {
    0: { degree: 1, label: '1' },
    1: { degree: 1, label: '#1' },
    2: { degree: 2, label: '2' },
    3: { degree: 2, label: '#2' },
    4: { degree: 3, label: '3' },
    5: { degree: 4, label: '4' },
    6: { degree: 4, label: '#4' },
    7: { degree: 5, label: '5' },
    8: { degree: 5, label: '#5' },
    9: { degree: 6, label: '6' },
    10: { degree: 7, label: 'b7' },
    11: { degree: 7, label: '7' }
  };

  var MAJOR_SCALE = [0, 2, 4, 5, 7, 9, 11];

  var KEY_NAME_MAP = {
    '-6': '1 = Gb', '-5': '1 = G', '-4': '1 = Ab', '-3': '1 = A',
    '-2': '1 = Bb', '-1': '1 = B', '0': '1 = C', '1': '1 = Db',
    '2': '1 = D', '3': '1 = Eb', '4': '1 = E', '5': '1 = F', '6': '1 = F#'
  };

  var BLACK_MODS = { 1: true, 3: true, 6: true, 8: true, 10: true };
  var NOTE_NAMES = ['C', 'C#', 'D', 'Eb', 'E', 'F', 'F#', 'G', 'Ab', 'A', 'Bb', 'B'];

  // Computer keyboard mapping (when .hk-board has focus)
  var PC_KEY_TO_MIDI = {
    a: 60, w: 61, s: 62, e: 63, d: 64, f: 65, t: 66,
    g: 67, y: 68, h: 69, u: 70, j: 71, k: 72, o: 73, l: 74, p: 75
  };

  var sharedAudioCtx = null;
  var masterGain = null;
  var masterLimiter = null;
  var playVoices = [];

  function getAudioContext() {
    if (!sharedAudioCtx) {
      var AC = global.AudioContext || global.webkitAudioContext;
      if (AC) {
        sharedAudioCtx = new AC();
        masterLimiter = sharedAudioCtx.createDynamicsCompressor();
        masterLimiter.threshold.setValueAtTime(-14, sharedAudioCtx.currentTime);
        masterLimiter.knee.setValueAtTime(8, sharedAudioCtx.currentTime);
        masterLimiter.ratio.setValueAtTime(12, sharedAudioCtx.currentTime);
        masterLimiter.attack.setValueAtTime(0.003, sharedAudioCtx.currentTime);
        masterLimiter.release.setValueAtTime(0.15, sharedAudioCtx.currentTime);

        masterGain = sharedAudioCtx.createGain();
        masterGain.gain.setValueAtTime(0.55, sharedAudioCtx.currentTime);

        masterLimiter.connect(masterGain);
        masterGain.connect(sharedAudioCtx.destination);
      }
    }
    if (sharedAudioCtx && sharedAudioCtx.state === 'suspended') {
      sharedAudioCtx.resume().catch(function () {});
    }
    return sharedAudioCtx;
  }

  function midiToFreq(midi) {
    return 440 * Math.pow(2, (midi - 69) / 12);
  }

  // Soft organ voice: fundamental + 2nd, 3rd, 4th harmonics through master limiter
  function createOrganVoice(midi) {
    var ctx = getAudioContext();
    if (!ctx || !masterLimiter) return null;
    var now = ctx.currentTime;
    var freq = midiToFreq(midi);

    var env = ctx.createGain();
    env.gain.setValueAtTime(0.0001, now);
    env.gain.linearRampToValueAtTime(0.24, now + 0.02);
    env.connect(masterLimiter);

    var harmonics = [
      { mult: 1, type: 'triangle', gain: 0.58 },
      { mult: 2, type: 'sine', gain: 0.24 },
      { mult: 3, type: 'sine', gain: 0.09 },
      { mult: 4, type: 'sine', gain: 0.04 }
    ];

    var oscs = harmonics.map(function (h) {
      var osc = ctx.createOscillator();
      var g = ctx.createGain();
      osc.type = h.type;
      osc.frequency.setValueAtTime(freq * h.mult, now);
      g.gain.setValueAtTime(h.gain, now);
      osc.connect(g);
      g.connect(env);
      osc.start(now);
      return osc;
    });

    return {
      stop: function (delaySec) {
        var t = ctx.currentTime + (delaySec || 0);
        try {
          env.gain.cancelScheduledValues(t);
          env.gain.setValueAtTime(Math.max(0.0001, env.gain.value), t);
          env.gain.exponentialRampToValueAtTime(0.0001, t + 0.055);
          oscs.forEach(function (osc) { osc.stop(t + 0.07); });
        } catch (e) {}
      }
    };
  }

  function playTone(midi, durationSec) {
    var voice = createOrganVoice(midi);
    if (!voice) return;
    // Leave ~45ms articulation gap so repeated notes are clearly separated
    var rawDur = Number(durationSec) || 0.45;
    var dur = Math.min(3.5, Math.max(0.08, rawDur - 0.045));
    playVoices.push(voice);
    voice.stop(dur);
    setTimeout(function () {
      var idx = playVoices.indexOf(voice);
      if (idx !== -1) playVoices.splice(idx, 1);
    }, (dur + 0.12) * 1000);
  }

  function stopAllTones() {
    playVoices.slice().forEach(function (v) { v.stop(0); });
    playVoices = [];
  }

  function injectStyles() {
    if (document.getElementById(STYLE_ID)) return;
    var style = document.createElement('style');
    style.id = STYLE_ID;
    style.textContent = [
      '.hk-wrap { margin: 0.75rem 0 0.9rem; padding: 0.75rem 0.85rem; background: #fbf9f4; border: 1px solid #dfd6c5; border-radius: 10px; font-family: "Noto Sans TC", system-ui, sans-serif; }',
      '.hk-head { display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 0.45rem; margin-bottom: 0.55rem; font-size: 0.84rem; color: #526075; }',
      '.hk-head-right { display: inline-flex; align-items: center; gap: 0.55rem; flex-wrap: wrap; }',
      '.hk-chord-toggle { display: inline-flex; align-items: center; gap: 0.3rem; font-size: 0.82rem; font-weight: 700; color: #1b2a4a; background: #ffffff; border: 1px solid #c4b8a1; border-radius: 999px; padding: 0.14rem 0.6rem; cursor: pointer; user-select: none; }',
      '.hk-chord-toggle input { accent-color: #0f6b4c; cursor: pointer; }',
      '.hk-key-badge { font-weight: 700; color: #1b2a4a; background: #efeae0; border: 1px solid #c4b8a1; border-radius: 999px; padding: 0.14rem 0.65rem; }',
      '.hk-scroll { overflow-x: auto; max-width: 100%; padding-bottom: 4px; }',
      '.hk-board { position: relative; display: flex; height: 118px; min-width: 540px; user-select: none; outline: none; border-radius: 6px; touch-action: manipulation; }',
      '.hk-board:focus-visible { box-shadow: 0 0 0 2px #0f6b4c; }',
      '.hk-white { position: relative; flex: 1 1 0; height: 114px; border: 1px solid #c4b8a1; border-radius: 0 0 6px 6px; margin-right: -1px; display: flex; flex-direction: column; justify-content: flex-end; align-items: center; padding-bottom: 7px; cursor: pointer; transition: transform 0.07s ease, background-color 0.08s ease, box-shadow 0.08s ease; }',
      '.hk-black-slot { position: relative; width: 0; height: 0; z-index: 3; }',
      '.hk-black { position: absolute; top: 0; left: -12px; width: 24px; height: 70px; border: 1px solid #6b7280; border-radius: 0 0 5px 5px; display: flex; flex-direction: column; justify-content: flex-end; align-items: center; padding-bottom: 5px; cursor: pointer; box-shadow: 0 2px 4px rgba(0,0,0,0.16); transition: transform 0.07s ease, background-color 0.08s ease; }',
      '.hk-deg { font-size: 0.84rem; font-weight: 800; color: #1b2a4a; line-height: 1.1; pointer-events: none; }',
      '.hk-black .hk-deg { font-size: 0.72rem; color: #1f2937; }',
      '.hk-note-name { font-size: 0.64rem; color: #526075; margin-top: 2px; line-height: 1; pointer-events: none; }',
      '.hk-white.is-active, .hk-black.is-active { transform: translateY(2px); box-shadow: inset 0 2px 5px rgba(0,0,0,0.18), 0 0 0 2px #1b2a4a; z-index: 4; }',
      '@media print { .hk-wrap, [data-hymn-keyboard] { display: none !important; } }'
    ].join('\n');
    document.head.appendChild(style);
  }

  function createInstance(el, opts) {
    injectStyles();
    var options = opts || {};
    var startMidi = Number(options.startMidi || 53); // F3
    var endMidi = Number(options.endMidi || 79);     // G5
    var transpose = Number(options.transpose || el.getAttribute('data-transpose') || 0);
    var chordMode = false;

    // Separate playback lights from manual held notes so playback never cuts manual holds
    var playLitSet = {};
    var playTimers = {};
    var manualRefCounts = {};
    var manualVoices = {}; // tokenId -> { midis: [], voices: [] }
    var heldPcKeys = {};
    var pointerTokens = {};

    el.innerHTML =
      '<div class="hk-wrap">' +
        '<div class="hk-head">' +
          '<span><strong>首調彩色鍵盤</strong>（按住持續發聲，支援多鍵與聚焦後電腦鍵盤 A–L）</span>' +
          '<span class="hk-head-right">' +
            '<label class="hk-chord-toggle"><input type="checkbox" data-hk-chord /> 和弦</label>' +
            '<span class="hk-key-badge" data-hk-keybadge></span>' +
          '</span>' +
        '</div>' +
        '<div class="hk-scroll">' +
          '<div class="hk-board" tabindex="0" role="group" aria-label="首調彩色鋼琴鍵盤"></div>' +
        '</div>' +
      '</div>';

    var board = el.querySelector('.hk-board');
    var keyBadge = el.querySelector('[data-hk-keybadge]');
    var chordChk = el.querySelector('[data-hk-chord]');
    var keyElements = {};

    chordChk.addEventListener('change', function () {
      chordMode = !!chordChk.checked;
    });

    for (var m = startMidi; m <= endMidi; m++) {
      var mod = m % 12;
      var isBlack = !!BLACK_MODS[mod];
      var keyBtn = document.createElement('button');
      keyBtn.type = 'button';
      keyBtn.setAttribute('data-midi', String(m));
      keyBtn.setAttribute('aria-label', NOTE_NAMES[mod] + (Math.floor(m / 12) - 1));
      keyBtn.innerHTML = '<span class="hk-deg"></span>' + (isBlack ? '' : '<span class="hk-note-name">' + NOTE_NAMES[mod] + '</span>');

      if (isBlack) {
        keyBtn.className = 'hk-black';
        var slot = document.createElement('div');
        slot.className = 'hk-black-slot';
        slot.appendChild(keyBtn);
        board.appendChild(slot);
      } else {
        keyBtn.className = 'hk-white';
        board.appendChild(keyBtn);
      }
      keyElements[m] = keyBtn;
    }

    function updateVisualState(midi) {
      var btn = keyElements[midi];
      if (!btn) return;
      var isOn = !!(playLitSet[midi] || (manualRefCounts[midi] && manualRefCounts[midi] > 0));
      var deg = Number(btn.getAttribute('data-degree') || 1);
      var palette = DEGREE_COLORS[deg];
      var isBlack = btn.classList.contains('hk-black');
      if (isOn) {
        btn.classList.add('is-active');
        btn.style.backgroundColor = palette.active;
      } else {
        btn.classList.remove('is-active');
        btn.style.backgroundColor = isBlack ? palette.blackBg : palette.bg;
      }
    }

    function applyColors() {
      var tonicMod = ((transpose % 12) + 12) % 12;
      keyBadge.textContent = KEY_NAME_MAP[String(transpose)] || ('1 = ' + NOTE_NAMES[tonicMod]);

      Object.keys(keyElements).forEach(function (midiStr) {
        var midi = Number(midiStr);
        var btn = keyElements[midi];
        var rel = ((midi - tonicMod) % 12 + 12) % 12;
        var meta = SEMITONE_META[rel];
        var palette = DEGREE_COLORS[meta.degree];
        btn.setAttribute('data-degree', String(meta.degree));
        btn.querySelector('.hk-deg').textContent = meta.label;
        btn.style.borderColor = palette.border;
        updateVisualState(midi);
      });
    }

    function getTriadMidis(rootMidi) {
      if (!chordMode) return [rootMidi];
      var tonicMod = ((transpose % 12) + 12) % 12;
      var rel = ((rootMidi - tonicMod) % 12 + 12) % 12;
      var idx = MAJOR_SCALE.indexOf(rel);
      if (idx === -1) {
        return [rootMidi, rootMidi + 4, rootMidi + 7];
      }
      var thirdRel = MAJOR_SCALE[(idx + 2) % 7];
      var fifthRel = MAJOR_SCALE[(idx + 4) % 7];
      var d3 = ((thirdRel - rel) + 12) % 12;
      var d5 = ((fifthRel - rel) + 12) % 12;
      return [rootMidi, rootMidi + d3, rootMidi + d5];
    }

    function startManualToken(tokenId, rootMidi) {
      if (manualVoices[tokenId]) return;
      getAudioContext();
      var midis = getTriadMidis(rootMidi);
      var voices = [];
      midis.forEach(function (m) {
        var v = createOrganVoice(m);
        if (v) voices.push(v);
        manualRefCounts[m] = (manualRefCounts[m] || 0) + 1;
        updateVisualState(m);
      });
      manualVoices[tokenId] = { midis: midis, voices: voices };
    }

    function stopManualToken(tokenId) {
      var entry = manualVoices[tokenId];
      if (!entry) return;
      delete manualVoices[tokenId];
      entry.voices.forEach(function (v) { v.stop(0); });
      entry.midis.forEach(function (m) {
        manualRefCounts[m] = Math.max(0, (manualRefCounts[m] || 1) - 1);
        updateVisualState(m);
      });
    }

    function releaseAllManual() {
      Object.keys(manualVoices).slice().forEach(stopManualToken);
      heldPcKeys = {};
      pointerTokens = {};
    }

    function lightUp(midi, durationMs) {
      var mNum = Number(midi);
      if (playTimers[mNum]) {
        clearTimeout(playTimers[mNum]);
        delete playTimers[mNum];
      }
      playLitSet[mNum] = true;
      updateVisualState(mNum);
      if (durationMs && durationMs > 0) {
        playTimers[mNum] = setTimeout(function () {
          delete playLitSet[mNum];
          delete playTimers[mNum];
          updateVisualState(mNum);
        }, durationMs);
      }
    }

    // Clears playback lights only (never interrupts manual holds)
    function clearPlayLights() {
      Object.keys(playTimers).forEach(function (k) {
        clearTimeout(playTimers[k]);
      });
      playTimers = {};
      var prev = Object.keys(playLitSet);
      playLitSet = {};
      prev.forEach(function (mStr) { updateVisualState(Number(mStr)); });
    }

    function clearAll() {
      clearPlayLights();
      releaseAllManual();
    }

    function setKey(semitones) {
      transpose = Number(semitones) || 0;
      clearPlayLights();
      applyColors();
    }

    // Pointer hold/release (multi-touch supported)
    board.addEventListener('pointerdown', function (e) {
      var btn = e.target.closest('button[data-midi]');
      if (!btn) return;
      e.preventDefault();
      board.focus({ preventScroll: true });
      try { btn.setPointerCapture(e.pointerId); } catch (err) {}
      var midi = Number(btn.getAttribute('data-midi'));
      var tok = 'ptr-' + e.pointerId;
      pointerTokens[e.pointerId] = tok;
      startManualToken(tok, midi);
    });

    function onPointerEnd(e) {
      var tok = pointerTokens[e.pointerId];
      if (!tok) return;
      delete pointerTokens[e.pointerId];
      stopManualToken(tok);
    }

    board.addEventListener('pointerup', onPointerEnd);
    board.addEventListener('pointercancel', onPointerEnd);
    board.addEventListener('lostpointercapture', onPointerEnd);

    // Computer keyboard hold/release ONLY when board itself is focused
    board.addEventListener('keydown', function (e) {
      if (document.activeElement !== board) return;
      if (e.repeat || e.ctrlKey || e.metaKey || e.altKey) return;
      var k = String(e.key || '').toLowerCase();
      if (PC_KEY_TO_MIDI[k] !== undefined && !heldPcKeys[k]) {
        e.preventDefault();
        heldPcKeys[k] = true;
        startManualToken('key-' + k, PC_KEY_TO_MIDI[k]);
      }
    });

    board.addEventListener('keyup', function (e) {
      var k = String(e.key || '').toLowerCase();
      if (heldPcKeys[k]) {
        delete heldPcKeys[k];
        stopManualToken('key-' + k);
      }
    });

    board.addEventListener('blur', releaseAllManual);
    global.addEventListener('blur', releaseAllManual);

    applyColors();

    var api = {
      lightUp: lightUp,
      clearPlayLights: clearPlayLights,
      clearAll: clearAll,
      setKey: setKey,
      playTone: playTone,
      stopAllTones: stopAllTones
    };
    el.__hymnKeyboard = api;
    return api;
  }

  function resolveInstance(target) {
    if (!target) return null;
    if (typeof target === 'string') target = document.querySelector(target);
    if (!target) return null;
    return target.__hymnKeyboard || createInstance(target);
  }

  function mountAll() {
    var nodes = document.querySelectorAll('[data-hymn-keyboard]');
    nodes.forEach(function (node) {
      if (!node.__hymnKeyboard) createInstance(node);
    });
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', mountAll);
  } else {
    mountAll();
  }

  global.HymnKeyboard = {
    mount: function (el, opts) { return createInstance(el, opts); },
    mountAll: mountAll,
    lightUp: function (el, midi, ms) { var inst = resolveInstance(el); if (inst) inst.lightUp(midi, ms); },
    clearPlayLights: function (el) { var inst = resolveInstance(el); if (inst) inst.clearPlayLights(); },
    clearAll: function (el) { var inst = resolveInstance(el); if (inst) inst.clearAll(); },
    setKey: function (el, semi) { var inst = resolveInstance(el); if (inst) inst.setKey(semi); },
    getAudioContext: getAudioContext,
    playTone: playTone,
    stopAllTones: stopAllTones
  };
})(window);
