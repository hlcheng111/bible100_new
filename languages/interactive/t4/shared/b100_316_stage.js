/* B100 316 Salvation Stage (Plan B) — shared module
 * Source mockup: mockups/b100_316_stage_demo.html
 * API: window.B100_316_Stage.mount(hostEl, opts) → { setLang, goToStep, goToProcess, ... }
 */
(function (g) {
  "use strict";

  var SVG_MARKUP = `<svg id="salvationSvg" viewBox="0 0 960 560" role="img" aria-label="316 Salvation Diagram Plan B">
          <defs>
            <linearGradient id="skyBg" x1="0" y1="0" x2="0" y2="1">
              <stop offset="0%" stop-color="#ffffff" />
              <stop offset="68%" stop-color="#f0f7ff" />
              <stop offset="100%" stop-color="#e0f2fe" />
            </linearGradient>
            <radialGradient id="crossHalo" cx="50%" cy="50%" r="50%">
              <stop offset="0%" stop-color="#fde047" stop-opacity="0.58" />
              <stop offset="65%" stop-color="#fecaca" stop-opacity="0.22" />
              <stop offset="100%" stop-color="#ffffff" stop-opacity="0" />
            </radialGradient>
            <linearGradient id="yellowArrowGrad" x1="0" y1="1" x2="0" y2="0">
              <stop offset="0%" stop-color="#fde047" />
              <stop offset="100%" stop-color="#facc15" />
            </linearGradient>
          </defs>

          <rect x="0" y="0" width="960" height="560" fill="url(#skyBg)" />
          <rect x="28" y="68" width="904" height="74" rx="14" fill="#dbeafe" fill-opacity="0.38" />
          <rect x="28" y="382" width="904" height="70" rx="14" fill="#fee2e2" fill-opacity="0.35" />

          <!-- Title -->
          <g id="g-title">
            <text id="svgTitle" x="480" y="44" text-anchor="middle" fill="#1e3a8a" font-size="30" font-weight="900">316 救恩圖</text>
            <line x1="382" y1="54" x2="578" y2="54" stroke="#d97706" stroke-width="4" stroke-linecap="round" />
          </g>

          <!-- Top line: 神／人 (enlarged) ——————— 永生 -->
          <g id="g-top-left" class="part">
            <text id="svgTopLeft" x="134" y="116" text-anchor="end" fill="#1e3a8a" font-size="34" font-weight="900">神／人</text>
            <line id="lineTopLeft" x1="146" y1="105" x2="605" y2="105" stroke="#1e3a8a" stroke-width="6" stroke-linecap="round" />
          </g>

          <g id="g-top-right" class="part">
            <line id="lineTopRight" x1="605" y1="105" x2="808" y2="105" stroke="#047857" stroke-width="6" stroke-linecap="round" />
            <polygon points="816,105 798,95 798,115" fill="#047857" />
            <rect x="824" y="81" width="104" height="48" rx="14" fill="#ecfdf5" stroke="#059669" stroke-width="3" />
            <text id="svgTopRight" x="876" y="114" text-anchor="middle" fill="#047857" font-size="26" font-weight="900">永生</text>
          </g>

          <!-- Bottom line: 人 ——————— 永死 -->
          <g id="g-bottom-line" class="part">
            <text id="svgBotLeft" x="134" y="424" text-anchor="end" fill="#334155" font-size="30" font-weight="900">人</text>
            <line id="lineBot" x1="146" y1="415" x2="808" y2="415" stroke="#334155" stroke-width="6" stroke-linecap="round" />
            <polygon points="816,415 798,405 798,425" fill="#b91c1c" />
            <rect x="824" y="391" width="104" height="48" rx="14" fill="#fef2f2" stroke="#dc2626" stroke-width="3" />
            <text id="svgBotRight" x="876" y="424" text-anchor="middle" fill="#b91c1c" font-size="26" font-weight="900">永死</text>
          </g>

          <!-- 3 Ascending Yellow Arrows (staggered animation in Step 3) -->
          <g id="g-arrows" class="part">
            <g id="arrow1">
              <polygon points="161,412 161,328 148,328 184,284 220,328 207,328 207,412"
                       fill="url(#yellowArrowGrad)" stroke="#b45309" stroke-width="3" stroke-linejoin="round" />
              <g id="lblArrow1" fill="#0f172a" font-size="20" font-weight="900" text-anchor="middle"></g>
            </g>
            <g id="arrow2">
              <polygon points="233,412 233,280 220,280 256,236 292,280 279,280 279,412"
                       fill="url(#yellowArrowGrad)" stroke="#b45309" stroke-width="3" stroke-linejoin="round" />
              <g id="lblArrow2" fill="#0f172a" font-size="20" font-weight="900" text-anchor="middle"></g>
            </g>
            <g id="arrow3">
              <polygon points="305,412 305,232 292,232 328,188 364,232 351,232 351,412"
                       fill="url(#yellowArrowGrad)" stroke="#b45309" stroke-width="3" stroke-linejoin="round" />
              <g id="lblArrow3" fill="#0f172a" font-size="20" font-weight="900" text-anchor="middle"></g>
            </g>
          </g>

          <circle cx="545" cy="260" r="145" fill="url(#crossHalo)" />

          <!-- Plan B Step 2: Left Cross Down (人犯罪左十字向下) -->
          <g id="g-cross-down" class="part">
            <path id="pathCrossDown" d="M 485 105 L 485 182 L 385 182 L 385 292 L 485 292 L 485 400"
                  fill="none" stroke="#475569" stroke-width="6.5" stroke-linejoin="round" stroke-linecap="round" />
            <polygon points="485,413 475,394 495,394" fill="#475569" />
          </g>

          <!-- Plan B Step 4 ONLY: Right Cross Down (耶穌道成肉身右十字向下 ↓) -->
          <g id="g-incarnate-down" class="part hide">
            <path id="pathIncarnateDown" d="M 605 105 L 605 182 L 705 182 L 705 292 L 605 292 L 605 400"
                  fill="none" stroke="#1d4ed8" stroke-width="7" stroke-linejoin="round" stroke-linecap="round" />
            <polygon points="605,413 595,394 615,394" fill="#1d4ed8" />
          </g>

          <!-- Plan B Step 6 & 7: BOTH Left and Right Cross Lines Rise Together to Form Complete Cross -->
          <g id="g-cross-both-up" class="part hide">
            <path id="pathCrossBothL" d="M 485 415 L 485 292 L 385 292 L 385 182 L 485 182 L 485 119"
                  fill="none" stroke="#059669" stroke-width="6.5" stroke-linejoin="round" stroke-linecap="round" />
            <polygon points="485,107 475,126 495,126" fill="#059669" />
            <path id="pathCrossBothR" d="M 605 415 L 605 292 L 705 292 L 705 182 L 605 182 L 605 119"
                  fill="none" stroke="#059669" stroke-width="6.5" stroke-linejoin="round" stroke-linecap="round" />
            <polygon points="605,107 595,126 615,126" fill="#059669" />
          </g>

          <!-- Full Diagram & Step 8 static Right Cross Up -->
          <g id="g-cross-up" class="part">
            <path id="pathCrossUp" d="M 605 415 L 605 292 L 705 292 L 705 182 L 605 182 L 605 120"
                  fill="none" stroke="#059669" stroke-width="6.5" stroke-linejoin="round" stroke-linecap="round" />
            <polygon points="605,107 595,126 615,126" fill="#059669" />
          </g>

          <!-- Enlarged Black "罪" -->
          <g id="g-sin" class="part">
            <text id="svgSin" x="545" y="348" text-anchor="middle" fill="#0f172a" font-size="54" font-weight="900"
                  paint-order="stroke" stroke="#ffffff" stroke-width="6">罪</text>
          </g>

          <!-- Big Red Cross covering Black "罪" + Bold Red "耶穌" -->
          <g id="g-red-cross" class="part">
            <rect id="crossVBar" x="536" y="280" width="18" height="98" rx="4" fill="#dc2626" fill-opacity="0.93" stroke="#ffffff" stroke-width="2" />
            <rect id="crossHBar" x="498" y="320" width="94" height="18" rx="4" fill="#dc2626" fill-opacity="0.93" stroke="#ffffff" stroke-width="2" />
            <text id="svgJesus" x="545" y="248" text-anchor="middle" fill="#dc2626" font-size="54" font-weight="900"
                  paint-order="stroke" stroke="#ffffff" stroke-width="8">耶穌</text>
          </g>

          <!-- Huge Focal "信" Badge (cleanly above r=30 bottom tokens) -->
          <g id="g-faith" class="part">
            <g id="faithCard">
              <rect x="632" y="298" width="186" height="80" rx="16" fill="#fef3c7" stroke="#d97706" stroke-width="3.5" />
              <text id="svgFaithBig" x="725" y="342" text-anchor="middle" fill="#b45309" font-size="46" font-weight="900">信</text>
              <text id="svgFaithSub" x="725" y="366" text-anchor="middle" fill="#92400e" font-size="13" font-weight="800">叫信祂的，不至滅亡</text>
            </g>
          </g>

          <!-- Plan B Step 6 ONLY: Walk-left cue arrow cleanly below r=30 bottom tokens -->
          <g id="g-walk-left" class="part hide">
            <line id="pathWalkLeft" x1="755" y1="453" x2="505" y2="453" stroke="#0d9488" stroke-width="4" stroke-dasharray="7 5" />
            <polygon points="494,453 510,446 510,460" fill="#0d9488" />
          </g>

          <!-- Verse Ref -->
          <g id="g-ref">
            <rect x="742" y="216" width="174" height="42" rx="12" fill="#eff6ff" stroke="#93c5fd" stroke-width="2" />
            <text id="svgVerseRef" x="829" y="244" text-anchor="middle" fill="#1d4ed8" font-size="20" font-weight="900">約翰福音 3:16</text>
          </g>

          <!-- Large Circular Tokens (r=30, readable big font across all steps) -->
          <g id="tokGod" class="tok">
            <circle cx="0" cy="0" r="30" fill="#1d4ed8" stroke="#fbbf24" stroke-width="3.5" />
            <text id="tokGodTxt" x="0" y="10" text-anchor="middle" fill="#ffffff" font-size="28" font-weight="900">神</text>
          </g>
          <g id="tokMan" class="tok">
            <circle cx="0" cy="0" r="30" fill="#0d9488" stroke="#99f6e4" stroke-width="3.5" />
            <text id="tokManTxt" x="0" y="10" text-anchor="middle" fill="#ffffff" font-size="28" font-weight="900">人</text>
          </g>

          <!-- Bottom Scripture Banner -->
          <g id="g-verse-bar">
            <rect x="28" y="464" width="904" height="82" rx="14" fill="#fffbeb" stroke="#f59e0b" stroke-width="2.5" />
            <text id="svgVerseL1" x="480" y="497" text-anchor="middle" fill="#78350f" font-size="20" font-weight="900">神愛世人，甚至將他的獨生子賜給他們，</text>
            <text id="svgVerseL2" x="480" y="529" text-anchor="middle" fill="#991b1b" font-size="20" font-weight="900">叫一切信他的，不至滅亡，反得永生。</text>
          </g>
        </svg>`;


      var I18N = {
        "zh-Hant": {
          pageTitle: "316 救恩圖｜排法 B 動態舞台 Demo",
          pageSub: "大圓「神／人」全程不縮小 → 信後神／人同移左邊且左右十架齊升 → 由神帶人升天後一路右移至永生",
          btnPlay: "▶ 自動演示",
          btnStop: "⏸ 暫停演示",
          btnReplay: "↻ 重播本步",
          lblStep: "目前階段",
          lblCue: "✋ 同步雙手動作口令（第一人稱：左＝神／右＝人）",
          tokGod: "神",
          tokMan: "人",
          svg: {
            title: "316 救恩圖",
            topLeft: "神／人",
            topRight: "永生",
            botLeft: "人",
            botRight: "永死",
            arrows: [["行", "善"], ["積", "功", "德"], ["宗", "教"]],
            sin: "罪",
            jesus: "耶穌",
            faithBig: "信",
            faithSub: "叫信祂的，不至滅亡",
            ref: "約翰福音 3:16",
            v1: "神愛世人，甚至將他的獨生子賜給他們，",
            v2: "叫一切信他的，不至滅亡，反得永生。"
          },
          steps: [
            {
              pill: "0 完整全圖",
              title: "完整 316 救恩圖總覽",
              desc: "上線神／人同行去永生；下線人犯罪沉淪去永死；左下三箭頭跳不上天；耶穌道成肉身下凡、大紅十架蓋過大字「罪」，因「信」由神帶人升天得永生。",
              cueTitle: "全套 316 動作輪廓",
              cueDesc: "左手代表神（藍），右手代表人（青綠）：先在上方相接右移，右手捧罪書下沉撞壁，左手俯就背負並張成十架，再牽右手升向永生。",
              show: ["g-top-left", "g-top-right", "g-bottom-line", "g-arrows", "g-cross-down", "g-cross-up", "g-sin", "g-red-cross", "g-faith"],
              hl: ["g-top-left", "g-top-right", "g-bottom-line", "g-arrows", "g-cross-down", "g-cross-up", "g-sin", "g-red-cross", "g-faith"],
              tone: "focus"
            },
            {
              pill: "1 神／人同在",
              title: "起初：神／人同行，向右去到永生",
              desc: "放大「神／人」大字與大圓標：一手比擬神、一手比擬人，神與人原在同一生命線同行，一直走向「永生」。",
              cueTitle: "一手神＋一手人相接右行",
              cueDesc: "舉起左手（神）與右手（人）在上方相接，一起平穩向右行往永生方向。",
              show: ["g-top-left", "g-top-right"],
              hl: ["g-top-left", "g-top-right"],
              tone: "focus"
            },
            {
              pill: "2 犯罪・永死",
              title: "人左十字向下墜 → 大字「罪」→ 到底去永死",
              desc: "神仍留在上方，人卻偏離神沿左十字向下墜落，中央顯出特大黑字「罪」，人落到底線一路滑向「永死」。",
              cueTitle: "右手捧罪書急墜右移",
              cueDesc: "右手捧起「罪書」從上方急墜至腰下，並向右推往滅亡／永死。",
              show: ["g-top-left", "g-cross-down", "g-sin", "g-bottom-line"],
              hl: ["g-cross-down", "g-sin", "g-bottom-line"],
              tone: "focus-red"
            },
            {
              pill: "3 三箭頭逐出",
              title: "人在底想跳上天：行善 → 積功德 → 宗教（全落空）",
              desc: "三支黃箭頭逐支長出，代表人用三種上天想法自救，但全部碰不到上面那條生命線。",
              cueTitle: "右手三次上提撞壁",
              cueDesc: "沉在腰下的右手三次用力上提又落下，無法靠自己回到神面前。",
              show: ["g-top-left", "g-bottom-line", "g-arrows", "g-sin"],
              hl: ["g-arrows"],
              tone: "focus-gold"
            },
            {
              pill: "4 耶穌下凡",
              title: "唯有耶穌道成肉身（Incarnation）右十字向下找罪人",
              desc: "人上不去，神親自下來！「神」大圓沿右十字一路向下，來到人所在的底線尋找罪人。",
              cueTitle: "左手俯就來到右手旁",
              cueDesc: "一直停在上方的左手（神）大幅度降到下方右手（人）旁，預備承擔人的罪。",
              show: ["g-top-left", "g-bottom-line", "g-sin", "g-incarnate-down"],
              hl: ["g-incarnate-down"],
              tone: "focus"
            },
            {
              pill: "5 紅十架蓋過罪",
              title: "大紅十架蓋過黑字「罪」＋「耶穌」顯明",
              desc: "大紅十字架先直木、再橫木穩穩蓋在特大黑字「罪」上，紅大字「耶穌」在十架中心彰顯代贖。",
              cueTitle: "拋去罪書，雙臂平伸十架",
              cueDesc: "左手將罪書接過拋去，兩空手向左右大大張開平伸成十字架。",
              show: ["g-top-left", "g-bottom-line", "g-sin", "g-red-cross"],
              hl: ["g-sin", "g-red-cross"],
              tone: "focus-red"
            },
            {
              pill: "6 大大字「信」",
              title: "信後神／人同移左邊，中間十字左右兩線同步上升成十架",
              desc: "人信靠後主動走向神相握，神／人一起移往左邊起升點，同時十字架左右兩邊線一齊向上畫出、形成完整十架！",
              cueTitle: "右手走向左手並雙線成十架",
              cueDesc: "右手移向左方與左手緊握，雙手預備一同往左上方升起。",
              show: ["g-top-left", "g-bottom-line", "g-sin", "g-red-cross", "g-faith", "g-walk-left", "g-cross-both-up"],
              hl: ["g-faith", "g-walk-left", "g-cross-both-up"],
              tone: "focus-gold"
            },
            {
              pill: "7 由神帶人升天",
              title: "神在左邊帶人沿十架升到天上，再一路右移",
              desc: "在左邊由「神」帶頭牽著「人」，沿完整十字架升回到天上生命線，隨即一起向右邁向永生。",
              cueTitle: "左手（神）帶右手（人）升回高處",
              cueDesc: "左手領著右手從下方大幅向上抬升回到胸前上方生命線，並轉向右推。",
              show: ["g-top-left", "g-top-right", "g-bottom-line", "g-red-cross", "g-faith", "g-cross-both-up"],
              hl: ["g-cross-both-up", "g-top-left"],
              tone: "focus-green"
            },
            {
              pill: "8 走向永生",
              title: "反得「永生」：神／人同行去到永生",
              desc: "回到上方生命線後，神／人一路向右邁進發光的「永生」終點。",
              cueTitle: "雙手並合平推向右上永生",
              cueDesc: "雙手並合保持在高處平穩推向右上方，並可彼此握手慶賀新生命。",
              show: ["g-top-left", "g-top-right", "g-bottom-line", "g-red-cross", "g-faith", "g-cross-both-up"],
              hl: ["g-top-left", "g-top-right"],
              tone: "focus-green"
            }
          ]
        },
        en: {
          pageTitle: "316 Salvation Diagram | Plan B Animated Demo",
          pageSub: "Large God/Man tokens stay full-size → After FAITH, God & Man shift left as both cross lines rise → God leads Man up to heaven & right to Eternal Life",
          btnPlay: "▶ Auto Play",
          btnStop: "⏸ Pause",
          btnReplay: "↻ Replay Step",
          lblStep: "Current Stage",
          lblCue: "✋ Hand Cue (Left = God / Right = Humanity)",
          tokGod: "God",
          tokMan: "Man",
          svg: {
            title: "316 Salvation Diagram",
            topLeft: "God / Man",
            topRight: "Eternal Life",
            botLeft: "Man",
            botRight: "Death",
            arrows: ["Good Deeds", "Merit", "Religion"],
            sin: "SIN",
            jesus: "JESUS",
            faithBig: "FAITH",
            faithSub: "Whoever believes shall not perish",
            ref: "John 3:16",
            v1: "For God so loved the world, that he gave his only begotten Son,",
            v2: "that whosoever believeth in him should not perish, but have everlasting life."
          },
          steps: [
            { pill: "0 Full", title: "Full 316 Diagram", desc: "Top: God & Man toward Eternal Life. Bottom: Sin & Death. 3 arrows fall short; Jesus descends, red cross covers SIN, FAITH unites us so God lifts Man to Eternal Life.", cueTitle: "Full 316 Gesture", cueDesc: "Left = God, Right = Man: join high, drop with sin, 3 bounces, God reaches down, Cross, rise to Eternal Life.", show: ["g-top-left","g-top-right","g-bottom-line","g-arrows","g-cross-down","g-cross-up","g-sin","g-red-cross","g-faith"], hl: ["g-top-left","g-top-right","g-bottom-line","g-arrows","g-cross-down","g-cross-up","g-sin","g-red-cross","g-faith"], tone: "focus" },
            { pill: "1 God & Man", title: "God & Humanity Walk Toward Eternal Life", desc: "God and humanity together on the upper line moving toward Eternal Life.", cueTitle: "Raise & walk right together", cueDesc: "Left (God) and Right (Man) meet above and glide right.", show: ["g-top-left","g-top-right"], hl: ["g-top-left","g-top-right"], tone: "focus" },
            { pill: "2 Sin & Death", title: "Fall Down Left Cross → Big SIN → Death", desc: "God remains above while Humanity falls down the left cross into big black SIN and slides toward Death.", cueTitle: "Right hand sinks with weight", cueDesc: "Right hand holds sin-book, drops low and slides right.", show: ["g-top-left","g-cross-down","g-sin","g-bottom-line"], hl: ["g-cross-down","g-sin","g-bottom-line"], tone: "focus-red" },
            { pill: "3 3 Arrows", title: "3 Staggered Arrows Fall Short", desc: "Good deeds, merit, and religion rise one by one yet stop far below heaven.", cueTitle: "3 failed bounces", cueDesc: "Low right hand tries lifting 3 times and drops each time.", show: ["g-top-left","g-bottom-line","g-arrows","g-sin"], hl: ["g-arrows"], tone: "focus-gold" },
            { pill: "4 Incarnation", title: "Jesus Comes Down (Right Cross ↓)", desc: "God descends in the Incarnation down the right cross to meet sinners at the bottom.", cueTitle: "Left hand descends to right", cueDesc: "Left hand drops down to meet the right hand below.", show: ["g-top-left","g-bottom-line","g-sin","g-incarnate-down"], hl: ["g-incarnate-down"], tone: "focus" },
            { pill: "5 Red Cross", title: "Big Red Cross Covers Black 'SIN'", desc: "Two crimson strokes stamp squarely over SIN as JESUS shines above.", cueTitle: "Toss sin, stretch into Cross", cueDesc: "Toss sin aside; open both empty arms into a cross.", show: ["g-top-left","g-bottom-line","g-sin","g-red-cross"], hl: ["g-sin","g-red-cross"], tone: "focus-red" },
            { pill: "6 Big FAITH", title: "Big FAITH: Shift Left & Both Cross Lines Rise", desc: "United by FAITH, God & Man shift to the left base while BOTH left and right cross lines rise together to form the full cross!", cueTitle: "Right meets Left, prepare to rise", cueDesc: "Right hand clasps Left and shifts left ready to ascend.", show: ["g-top-left","g-bottom-line","g-sin","g-red-cross","g-faith","g-walk-left","g-cross-both-up"], hl: ["g-faith","g-walk-left","g-cross-both-up"], tone: "focus-gold" },
            { pill: "7 God Lifts Man", title: "God Leads Man Up Left Cross → Right to Heaven ↑", desc: "With God leading on the left, God lifts Man up the cross to the top line and begins moving right toward Eternal Life.", cueTitle: "Left leads Right upward", cueDesc: "Left hand lifts Right steadily above chest height and guides right.", show: ["g-top-left","g-top-right","g-bottom-line","g-red-cross","g-faith","g-cross-both-up"], hl: ["g-cross-both-up","g-top-left"], tone: "focus-green" },
            { pill: "8 Eternal Life", title: "Into Eternal Life", desc: "Walking forward together into Eternal Life.", cueTitle: "Glide to upper-right Eternal Life", cueDesc: "Joined hands glide smoothly rightward to Eternal Life.", show: ["g-top-left","g-top-right","g-bottom-line","g-red-cross","g-faith","g-cross-both-up"], hl: ["g-top-left","g-top-right"], tone: "focus-green" }
          ]
        },
        vi: {
          pageTitle: "Sơ đồ Cứu Rỗi 3:16 | Demo Hoạt Họa Phương Án B",
          pageSub: "Biểu tượng Chúa/Người lớn rõ nét → Sau khi TIN cùng sang trái & hai nhánh thập tự cùng lên → Chúa dẫn Người lên trời rồi sang phải tới Sự sống",
          btnPlay: "▶ Tự động chạy",
          btnStop: "⏸ Tạm dừng",
          btnReplay: "↻ Phát lại bước",
          lblStep: "Giai đoạn",
          lblCue: "✋ Khẩu lệnh tay (Trái = Chúa / Phải = Người)",
          tokGod: "Chúa",
          tokMan: "Người",
          svg: {
            title: "Sơ đồ Cứu Rỗi 316",
            topLeft: "Chúa / Người",
            topRight: "Sự sống",
            botLeft: "Người",
            botRight: "Sự chết",
            arrows: ["Việc lành", "Công đức", "Tôn giáo"],
            sin: "TỘI",
            jesus: "GIÊ-SU",
            faithBig: "TIN",
            faithSub: "Ai tin Ngài không bị hư mất",
            ref: "Giăng 3:16",
            v1: "Vì Đức Chúa Trời yêu thương thế gian, đến nỗi đã ban Con một của Ngài,",
            v2: "hầu cho hễ ai tin Con ấy không bị hư mất mà được sự sống đời đời."
          },
          steps: [
            { pill: "0 Toàn đồ", title: "Toàn cảnh 316", desc: "Trên: Chúa/Người tới Sự sống. Dưới: Tội & Chết. 3 mũi tên không tới; Chúa xuống thế, Thập tự đỏ phủ TỘI, nhờ TIN Chúa dẫn Người lên Sự sống.", cueTitle: "Khung 316", cueDesc: "Tay trái Chúa, tay phải Người đi suốt mạch cứu rỗi.", show: ["g-top-left","g-top-right","g-bottom-line","g-arrows","g-cross-down","g-cross-up","g-sin","g-red-cross","g-faith"], hl: ["g-top-left","g-top-right","g-bottom-line","g-arrows","g-cross-down","g-cross-up","g-sin","g-red-cross","g-faith"], tone: "focus" },
            { pill: "1 Chúa/Người", title: "Chúa & Người cùng đi tới Sự sống", desc: "Chúa và người đồng hành trên đường sự sống.", cueTitle: "Nâng hai tay đi sang phải", cueDesc: "Hai tay nối trên cao và tiến về bên phải.", show: ["g-top-left","g-top-right"], hl: ["g-top-left","g-top-right"], tone: "focus" },
            { pill: "2 Tội & Chết", title: "Rơi theo nhánh trái → Chữ TỘI lớn → Sự chết", desc: "Chúa vẫn ở trên cao, con người sa ngã xuống đường dưới tiến về sự chết.", cueTitle: "Tay phải mang nặng chìm xuống", cueDesc: "Tay phải rơi xuống dưới thắt lưng rồi trượt sang phải.", show: ["g-top-left","g-cross-down","g-sin","g-bottom-line"], hl: ["g-cross-down","g-sin","g-bottom-line"], tone: "focus-red" },
            { pill: "3 3 Mũi tên", title: "3 Mũi tên lần lượt mọc lên rồi hụt", desc: "Việc lành, công đức, tôn giáo đều không chạm tới trời.", cueTitle: "3 lần nâng tay thất bại", cueDesc: "Tay phải cố nâng 3 lần rồi rơi lại.", show: ["g-top-left","g-bottom-line","g-arrows","g-sin"], hl: ["g-arrows"], tone: "focus-gold" },
            { pill: "4 Nhập thể", title: "Chúa Giê-su xuống thế tìm tội nhân ↓", desc: "Đức Chúa Trời giáng thế theo nhánh phải xuống tận đáy.", cueTitle: "Tay trái hạ xuống bên tay phải", cueDesc: "Tay trái từ trên hạ xuống gặp tay phải bên dưới.", show: ["g-top-left","g-bottom-line","g-sin","g-incarnate-down"], hl: ["g-incarnate-down"], tone: "focus" },
            { pill: "5 Thập tự đỏ", title: "Thập tự đỏ phủ qua chữ TỘI lớn", desc: "Hai nét thập tự đỏ phủ kín tội lỗi; danh GIÊ-SU tỏa sáng.", cueTitle: "Ném tội, dang tay thập tự", cueDesc: "Ném sách tội đi và dang hai tay thành thập tự.", show: ["g-top-left","g-bottom-line","g-sin","g-red-cross"], hl: ["g-sin","g-red-cross"], tone: "focus-red" },
            { pill: "6 Chữ TIN", title: "TIN lớn: Sang trái & Hai nhánh Thập tự cùng vươn lên", desc: "Sau khi TIN, Chúa & Người cùng chuyển sang trái đồng thời hai nhánh thập tự cùng đi lên tạo thành thập tự trọn vẹn.", cueTitle: "Tay phải nắm tay trái chuyển sang trái", cueDesc: "Tay phải nắm lấy tay Chúa chuyển về bên trái chuẩn bị vươn lên.", show: ["g-top-left","g-bottom-line","g-sin","g-red-cross","g-faith","g-walk-left","g-cross-both-up"], hl: ["g-faith","g-walk-left","g-cross-both-up"], tone: "focus-gold" },
            { pill: "7 Chúa dẫn lên", title: "Chúa dẫn Người bên trái lên trời rồi đi sang phải ↑", desc: "Chúa dẫn Người theo nhánh trái lên đường sự sống trên cao rồi bắt đầu tiến sang phải.", cueTitle: "Tay trái dẫn tay phải nâng lên cao", cueDesc: "Tay trái kéo tay phải lên cao rồi tiến về bên phải.", show: ["g-top-left","g-top-right","g-bottom-line","g-red-cross","g-faith","g-cross-both-up"], hl: ["g-cross-both-up","g-top-left"], tone: "focus-green" },
            { pill: "8 Sự sống", title: "Bước vào Sự sống đời đời", desc: "Đồng hành hướng tới Sự sống đời đời.", cueTitle: "Tiến sang phải trên cao", cueDesc: "Hai tay đẩy sang phải hướng về Sự sống.", show: ["g-top-left","g-top-right","g-bottom-line","g-red-cross","g-faith","g-cross-both-up"], hl: ["g-top-left","g-top-right"], tone: "focus-green" }
          ]
        },
        id: {
          pageTitle: "Diagram 316 | Demo Animasi Opsi B",
          pageSub: "Lingkaran Allah/Manusia besar & jelas → Setelah PERCAYA geser kiri & kedua sisi salib naik → Allah menuntun Manusia naik ke surga lalu ke kanan ke Hidup Kekal",
          btnPlay: "▶ Putar Otomatis",
          btnStop: "⏸ Jeda",
          btnReplay: "↻ Ulangi Tahap",
          lblStep: "Tahap Saat Ini",
          lblCue: "✋ Gerakan Tangan (Kiri = Allah / Kanan = Manusia)",
          tokGod: "Allah",
          tokMan: "Man",
          svg: {
            title: "Diagram Keselamatan 316",
            topLeft: "Allah / Manusia",
            topRight: "Hidup Kekal",
            botLeft: "Manusia",
            botRight: "Kematian",
            arrows: ["Amal Baik", "Pahala", "Agama"],
            sin: "DOSA",
            jesus: "YESUS",
            faithBig: "PERCAYA",
            faithSub: "Yang percaya tidak binasa",
            ref: "Yohanes 3:16",
            v1: "Karena Allah sangat mengasihi dunia ini, Dia memberikan Anak-Nya yang tunggal",
            v2: "supaya setiap orang yang percaya kepada-Nya tidak binasa, melainkan memperoleh hidup yang kekal."
          },
          steps: [
            { pill: "0 Penuh", title: "Ringkasan Penuh 316", desc: "Atas: Allah & manusia ke Hidup Kekal. Bawah: Dosa & Kematian. 3 panah gagal; Yesus turun, salib menutup DOSA, lewat PERCAYA Allah membawa Manusia naik ke Hidup Kekal.", cueTitle: "Alur 316 Utuh", cueDesc: "Kiri Allah, Kanan Manusia bergerak sepanjang alur keselamatan.", show: ["g-top-left","g-top-right","g-bottom-line","g-arrows","g-cross-down","g-cross-up","g-sin","g-red-cross","g-faith"], hl: ["g-top-left","g-top-right","g-bottom-line","g-arrows","g-cross-down","g-cross-up","g-sin","g-red-cross","g-faith"], tone: "focus" },
            { pill: "1 Allah/Manusia", title: "Allah & Manusia Berjalan Bersama", desc: "Di jalur atas berjalan bersama menuju Hidup Kekal.", cueTitle: "Kedua tangan menyatu ke kanan", cueDesc: "Tangan kiri dan kanan menyatu di atas dan bergeser ke kanan.", show: ["g-top-left","g-top-right"], hl: ["g-top-left","g-top-right"], tone: "focus" },
            { pill: "2 Dosa & Mati", title: "Jatuh Jalur Kiri → DOSA Besar → Kematian", desc: "Allah tetap di atas, manusia jatuh ke jalur bawah menuju Kematian.", cueTitle: "Tangan kanan turun membawa beban", cueDesc: "Tangan kanan turun ke bawah pinggang lalu bergeser ke kanan.", show: ["g-top-left","g-cross-down","g-sin","g-bottom-line"], hl: ["g-cross-down","g-sin","g-bottom-line"], tone: "focus-red" },
            { pill: "3 3 Panah", title: "3 Panah Usaha Sendiri Gagal", desc: "Amal baik, pahala, dan agama muncul bergantian tetapi tidak sampai.", cueTitle: "3 kali usaha naik gagal", cueDesc: "Tangan kanan mencoba naik 3 kali lalu jatuh lagi.", show: ["g-top-left","g-bottom-line","g-arrows","g-sin"], hl: ["g-arrows"], tone: "focus-gold" },
            { pill: "4 Inkarnasi", title: "Yesus Turun Mencari Orang Berdosa ↓", desc: "Allah turun lewat jalur kanan salib menjangkau manusia di bawah.", cueTitle: "Tangan kiri turun menjangkau kanan", cueDesc: "Tangan kiri turun ke bawah menemui tangan kanan.", show: ["g-top-left","g-bottom-line","g-sin","g-incarnate-down"], hl: ["g-incarnate-down"], tone: "focus" },
            { pill: "5 Salib Merah", title: "Salib Merah Besar Menutup 'DOSA'", desc: "Dua garis salib merah menutup dosa hitam; YESUS bersinar di tengah.", cueTitle: "Buang dosa, rentang jadi Salib", cueDesc: "Buang beban dosa dan rentangkan lengan membentuk salib.", show: ["g-top-left","g-bottom-line","g-sin","g-red-cross"], hl: ["g-sin","g-red-cross"], tone: "focus-red" },
            { pill: "6 PERCAYA Besar", title: "PERCAYA: Geser ke Kiri & Kedua Sisi Salib Naik", desc: "Setelah percaya, Allah & manusia bergeser ke kiri sementara kedua sisi salib naik bersama membentuk salib utuh.", cueTitle: "Tangan kanan genggam tangan kiri ke kiri", cueDesc: "Tangan kanan menggenggam tangan Allah dan bergeser ke kiri bersiap naik.", show: ["g-top-left","g-bottom-line","g-sin","g-red-cross","g-faith","g-walk-left","g-cross-both-up"], hl: ["g-faith","g-walk-left","g-cross-both-up"], tone: "focus-gold" },
            { pill: "7 Allah Bawa Naik", title: "Allah Menuntun Manusia Naik di Kiri ke Surga ↑", desc: "Allah di sebelah kiri menuntun manusia naik lewat salib ke jalur atas lalu berjalan ke kanan.", cueTitle: "Tangan kiri menuntun tangan kanan naik", cueDesc: "Tangan kiri menuntun tangan kanan naik tinggi lalu mengarah ke kanan.", show: ["g-top-left","g-top-right","g-bottom-line","g-red-cross","g-faith","g-cross-both-up"], hl: ["g-cross-both-up","g-top-left"], tone: "focus-green" },
            { pill: "8 Hidup Kekal", title: "Menuju Hidup Kekal", desc: "Berjalan bersama Allah menuju Hidup Kekal.", cueTitle: "Bergerak mantap ke Hidup Kekal", cueDesc: "Kedua tangan meluncur ke kanan atas menuju Hidup Kekal.", show: ["g-top-left","g-top-right","g-bottom-line","g-red-cross","g-faith","g-cross-both-up"], hl: ["g-top-left","g-top-right"], tone: "focus-green" }
          ]
        }
      };

      var ALL_GROUPS = [
        "g-top-left", "g-top-right", "g-bottom-line", "g-arrows",
        "g-cross-down", "g-incarnate-down", "g-cross-both-up", "g-cross-up",
        "g-sin", "g-red-cross", "g-faith", "g-walk-left"
      ];
      var ANIM_IDS = [
        "lineTopLeft", "lineTopRight", "lineBot",
        "arrow1", "arrow2", "arrow3",
        "pathCrossDown", "pathIncarnateDown", "pathCrossBothL", "pathCrossBothR", "pathCrossUp",
        "svgSin", "crossVBar", "crossHBar", "svgJesus",
        "faithCard", "pathWalkLeft", "svgTopLeft"
      ];
      var ANIM_CLASSES = [
        "anim-draw-long", "anim-draw-med", "anim-draw-both", "anim-draw-short",
        "anim-pop", "anim-arrow-1", "anim-arrow-2", "anim-arrow-3",
        "anim-cross-v", "anim-cross-h", "anim-pulse"
      ];
      var state = { lang: "zh-Hant", step: 0, timer: null };

      function renderArrowLabel(id, val, cx, baseBottom, topY) {
        var el = document.getElementById(id);
        if (!el) return;
        if (Array.isArray(val)) {
          var midY = (baseBottom + topY) / 2;
          var lineH = 22;
          var startY = midY - ((val.length - 1) * lineH) / 2 + 6;
          el.innerHTML = val.map(function (ch, idx) {
            return '<text x="' + cx + '" y="' + (startY + idx * lineH) + '">' + ch + "</text>";
          }).join("");
        } else {
          var cy = (baseBottom + topY) / 2 + 8;
          el.innerHTML = '<text x="' + cx + '" y="' + cy + '" font-size="13.5" transform="rotate(-90 ' + cx + " " + cy + ')">' + val + "</text>";
        }
      }

      function resetAnimations() {
        var svg = document.getElementById("salvationSvg");
        for (var i = 0; i <= 8; i++) svg.classList.remove("step-" + i);
        ANIM_IDS.forEach(function (id) {
          var el = document.getElementById(id);
          if (!el) return;
          ANIM_CLASSES.forEach(function (c) { el.classList.remove(c); });
        });
        void svg.getBoundingClientRect();
      }

      function applyStepAnimations(step) {
        var svg = document.getElementById("salvationSvg");
        svg.classList.add("step-" + step);
        function add(id, cls) {
          var el = document.getElementById(id);
          if (el) el.classList.add(cls);
        }
        if (step === 1) {
          add("svgTopLeft", "anim-pop");
          add("lineTopLeft", "anim-draw-long");
          add("lineTopRight", "anim-draw-short");
        } else if (step === 2) {
          add("pathCrossDown", "anim-draw-med");
          add("svgSin", "anim-pop");
          add("lineBot", "anim-draw-long");
        } else if (step === 3) {
          add("arrow1", "anim-arrow-1");
          add("arrow2", "anim-arrow-2");
          add("arrow3", "anim-arrow-3");
        } else if (step === 4) {
          add("pathIncarnateDown", "anim-draw-med");
        } else if (step === 5) {
          add("crossVBar", "anim-cross-v");
          add("crossHBar", "anim-cross-h");
          add("svgJesus", "anim-pop");
        } else if (step === 6) {
          add("faithCard", "anim-pulse");
          add("pathWalkLeft", "anim-draw-short");
          add("pathCrossBothL", "anim-draw-both");
          add("pathCrossBothR", "anim-draw-both");
        } else if (step === 7) {
          add("lineTopRight", "anim-draw-short");
        } else if (step === 8) {
          add("lineTopRight", "anim-draw-short");
        }
      }

      function render() {
        var ui = I18N[state.lang] || I18N["zh-Hant"];
        var _pt = document.getElementById("pageTitle"); if (_pt) _pt.textContent = ui.pageTitle;
        var _ps = document.getElementById("pageSub"); if (_ps) _ps.textContent = ui.pageSub;
        document.getElementById("b316_lblStepBadge").textContent = ui.lblStep;
        document.getElementById("b316_lblCueBadge").textContent = ui.lblCue;
        document.getElementById("b316_btnReplay").textContent = ui.btnReplay;

        var pb = document.getElementById("b316_btnPlay");
        if (pb) {
          pb.textContent = state.timer ? ui.btnStop : ui.btnPlay;
          pb.classList.toggle("running", !!state.timer);
        }

        document.getElementById("tokGodTxt").textContent = ui.tokGod;
        document.getElementById("tokManTxt").textContent = ui.tokMan;
        document.getElementById("tokGodTxt").setAttribute("font-size", state.lang === "zh-Hant" ? "28" : "15");
        document.getElementById("tokManTxt").setAttribute("font-size", state.lang === "zh-Hant" ? "28" : "15");

        var s = ui.svg;
        document.getElementById("svgTitle").textContent = s.title;
        document.getElementById("svgTopLeft").textContent = s.topLeft;
        document.getElementById("svgTopRight").textContent = s.topRight;
        document.getElementById("svgBotLeft").textContent = s.botLeft;
        document.getElementById("svgBotRight").textContent = s.botRight;
        document.getElementById("svgSin").textContent = s.sin;
        document.getElementById("svgJesus").textContent = s.jesus;
        document.getElementById("svgFaithBig").textContent = s.faithBig;
        document.getElementById("svgFaithSub").textContent = s.faithSub;
        document.getElementById("svgVerseRef").textContent = s.ref;
        document.getElementById("svgVerseL1").textContent = s.v1;
        document.getElementById("svgVerseL2").textContent = s.v2;

        document.getElementById("svgTopLeft").setAttribute("font-size", state.lang === "zh-Hant" ? "34" : "17");
        document.getElementById("svgBotLeft").setAttribute("font-size", state.lang === "zh-Hant" ? "30" : "19");
        document.getElementById("svgTopRight").setAttribute("font-size", state.lang === "zh-Hant" ? "26" : "15");
        document.getElementById("svgBotRight").setAttribute("font-size", state.lang === "zh-Hant" ? "26" : "16");
        document.getElementById("svgFaithBig").setAttribute("font-size", state.lang === "zh-Hant" ? "46" : "30");
        document.getElementById("svgFaithSub").setAttribute("font-size", state.lang === "zh-Hant" ? "13" : "10.5");
        document.getElementById("svgVerseL1").setAttribute("font-size", state.lang === "zh-Hant" ? "20" : "16");
        document.getElementById("svgVerseL2").setAttribute("font-size", state.lang === "zh-Hant" ? "20" : "16");

        renderArrowLabel("lblArrow1", s.arrows[0], 184, 410, 324);
        renderArrowLabel("lblArrow2", s.arrows[1], 256, 410, 276);
        renderArrowLabel("lblArrow3", s.arrows[2], 328, 410, 228);

        var pills = document.getElementById("b316_stepPills");
        if (pills) {
          pills.innerHTML = ui.steps.map(function (st, idx) {
            return '<button type="button" class="step-pill' + (idx === state.step ? " active" : "") + '" data-step="' + idx + '">' + st.pill + "</button>";
          }).join("");
        }

        var cur = ui.steps[state.step] || ui.steps[0];
        document.getElementById("b316_stepTitle").textContent = cur.title;
        document.getElementById("b316_stepDesc").textContent = cur.desc;
        document.getElementById("b316_cueTitle").textContent = cur.cueTitle;
        document.getElementById("b316_cueDesc").textContent = cur.cueDesc;

        ALL_GROUPS.forEach(function (id) {
          var el = document.getElementById(id);
          if (!el) return;
          el.classList.remove("dim", "hide", "focus", "focus-red", "focus-gold", "focus-green");
          var visible = cur.show.indexOf(id) >= 0;
          if (!visible) {
            el.classList.add("hide");
            return;
          }
          if (state.step === 0) return;
          if (cur.hl.indexOf(id) >= 0) {
            el.classList.add(cur.tone || "focus");
          } else {
            el.classList.add("dim");
          }
        });

        resetAnimations();
        applyStepAnimations(state.step);
      }

      function stopPlay() {
        if (state.timer) {
          clearInterval(state.timer);
          state.timer = null;
        }
      }

  var _bootDone = false;

  function mount(host, opts) {
    opts = opts || {};
    if (!host) throw new Error("B100_316_Stage.mount: host required");
    host.classList.add("b100-316-root");
    host.innerHTML =
      '<section class="stage-card" id="b316_stageCard">' +
      '<div class="controls-row">' +
      '<div class="step-pills" id="b316_stepPills" role="group" aria-label="Steps"></div>' +
      '<div style="display:flex;gap:6px;align-items:center;flex-wrap:wrap;">' +
      '<button type="button" class="btn" id="b316_btnPrev">◀</button>' +
      '<button type="button" class="btn" id="b316_btnReplay">↻</button>' +
      '<button type="button" class="btn play" id="b316_btnPlay">▶</button>' +
      '<button type="button" class="btn" id="b316_btnNext">▶</button>' +
      "</div></div>" +
      '<div class="svg-frame">' + SVG_MARKUP + "</div>" +
      '<div class="caption-grid">' +
      '<div class="info-box"><div class="info-label" id="b316_lblStepBadge"></div>' +
      '<h2 class="info-title" id="b316_stepTitle"></h2><p class="info-desc" id="b316_stepDesc"></p></div>' +
      '<div class="info-box cue"><div class="info-label" id="b316_lblCueBadge"></div>' +
      '<h2 class="info-title" id="b316_cueTitle"></h2><p class="info-desc" id="b316_cueDesc"></p></div>' +
      "</div></section>";

    if (opts.lang) state.lang = opts.lang;
    if (typeof opts.step === "number") state.step = opts.step;

    if (!_bootDone) {
      document.getElementById("b316_stepPills").addEventListener("click", function (e) {
        var btn = e.target.closest(".step-pill");
        if (!btn) return;
        stopPlay();
        state.step = Number(btn.getAttribute("data-step"));
        render();
      });
      document.getElementById("b316_btnPrev").addEventListener("click", function () {
        stopPlay();
        state.step = (state.step + 8) % 9;
        render();
      });
      document.getElementById("b316_btnNext").addEventListener("click", function () {
        stopPlay();
        state.step = (state.step + 1) % 9;
        render();
      });
      document.getElementById("b316_btnReplay").addEventListener("click", function () {
        resetAnimations();
        applyStepAnimations(state.step);
      });
      document.getElementById("b316_btnPlay").addEventListener("click", function () {
        if (state.timer) {
          stopPlay();
          render();
          return;
        }
        if (state.step === 0) state.step = 1;
        render();
        state.timer = setInterval(function () {
          state.step = state.step >= 8 ? 1 : state.step + 1;
          render();
        }, 2800);
        render();
      });
      _bootDone = true;
    }

    var _baseRender = render;
    render = function () {
      _baseRender();
      if (typeof opts.onStep === "function") opts.onStep(state.step, state.lang);
    };

    render();
    return {
      setLang: function (lang) { state.lang = lang || "zh-Hant"; render(); },
      goToStep: function (n) {
        stopPlay();
        state.step = Math.max(0, Math.min(8, Number(n) || 0));
        render();
      },
      goToProcess: function (pi) {
        var map = [1, 1, 1, 2, 5, 8];
        this.goToStep(map[pi] != null ? map[pi] : 0);
      },
      getStep: function () { return state.step; },
      getLang: function () { return state.lang; },
      replay: function () { resetAnimations(); applyStepAnimations(state.step); },
      stop: stopPlay
    };
  }

  g.B100_316_Stage = { version: "1.0.0-planB", mount: mount, I18N: I18N };
})(typeof window !== "undefined" ? window : globalThis);
