# -*- coding: utf-8 -*-
"""
Locked 8-Gate / 117-Subcategory Academic Taxonomy & Primary Classifier.
- Every active readable item gets ONE primary (cat_slug, sub_slug).
- Cross-disciplinary items are noted via `see_also` on intro pages (never duplicated).
- Empty subcategories remain visible and are marked「待補」.
"""

from __future__ import annotations
from pathlib import Path

GATES = [
    {
        "slug": "bible",
        "title": "聖經",
        "color": "#1d4ed8",
        "desc": "聖經總論、原文語文、新舊約各卷、聖經地理與歷史背景、百步與無愧工人教材及圖表年表。",
        "subs": [
            {"slug": "bible-intro", "title": "聖經總論", "detail": "正典、默示、讀經法、中譯、精讀聖經與總覽", "see_also": ""},
            {"slug": "bible-lang", "title": "原文與語文", "detail": "希伯來文、希臘文、字義", "see_also": ""},
            {"slug": "bible-pentateuch", "title": "五經／摩西五經", "detail": "創世記、出埃及記、利未記、民數記、申命記", "see_also": ""},
            {"slug": "bible-history-books", "title": "歷史書", "detail": "約書亞記至以斯帖記（書士得撒王代拉尼斯）", "see_also": ""},
            {"slug": "bible-wisdom", "title": "詩歌智慧書", "detail": "約伯記、詩篇、箴言、傳道書、雅歌", "see_also": ""},
            {"slug": "bible-major-prophets", "title": "大先知", "detail": "以賽亞書、耶利米書、耶利米哀歌、以西結書、但以理書", "see_also": ""},
            {"slug": "bible-minor-prophets", "title": "小先知", "detail": "何西阿書至瑪拉基書", "see_also": ""},
            {"slug": "bible-gospels", "title": "福音書", "detail": "馬太、馬可、路加、約翰福音", "see_also": ""},
            {"slug": "bible-epistles", "title": "使徒行傳與保羅書信", "detail": "使徒行傳、羅馬書至腓利門書", "see_also": ""},
            {"slug": "bible-general-rev", "title": "普通書信與啟示錄", "detail": "希伯來書至猶大書、啟示錄", "see_also": ""},
            {"slug": "bible-geo", "title": "聖經地理與聖地", "detail": "地圖、聖地團、會幕聖殿", "see_also": "世界地理另見歷史與地理門"},
            {"slug": "bible-bg", "title": "聖經歷史背景", "detail": "埃及、兩約之間、猶太人史、聖經史與中國史", "see_also": "中東史另見歷史與地理門"},
            {"slug": "bible-workers", "title": "百步與無愧工人", "detail": "舊約一百步、新約一百步、四寶、培訓", "see_also": "MBTI 人格測驗另見人文通識門"},
            {"slug": "bible-charts", "title": "圖表與年表", "detail": "Chart、Timeline、OT History Maps", "see_also": ""},
        ],
    },
    {
        "slug": "theology",
        "title": "神學與信仰",
        "color": "#6d28d9",
        "desc": "專收教義與信仰（啟示、三一、基督論、聖靈論、人罪論、救恩論、教會論教義、末世論、信經、護教、靈修）。不收崇拜程序與佛教諸神。",
        "urgent_note": "最急待補：系統神學課本、基督論、教會論教義、護教。",
        "subs": [
            {"slug": "theo-revelation", "title": "啟示與聖經論", "detail": "啟示、聖經默示與權威（待補為主）", "see_also": "聖經總論另見聖經門"},
            {"slug": "theo-god", "title": "神論與三一", "detail": "神性、屬性、三位一體", "see_also": ""},
            {"slug": "theo-christology", "title": "基督論", "detail": "道成肉身、基督位格與工作（待補為主）", "see_also": ""},
            {"slug": "theo-pneumatology", "title": "聖靈論", "detail": "聖靈位格、恩賜與工作", "see_also": "崇拜實務另見教會與崇拜門"},
            {"slug": "theo-hamartiology", "title": "人論與罪論", "detail": "人觀、罪論、四律圖卡", "see_also": "培訓應用另見聖經／百步與無愧工人"},
            {"slug": "theo-soteriology", "title": "救恩論", "detail": "福音、稱義、重生、成聖", "see_also": ""},
            {"slug": "theo-ecclesiology", "title": "教會論（教義面）", "detail": "教會本質與標記（待補為主；實務歸教會與崇拜）", "see_also": "教會實務另見教會與崇拜門"},
            {"slug": "theo-eschatology", "title": "末世論", "detail": "主再來、審判、新天新地", "see_also": ""},
            {"slug": "theo-creeds", "title": "信經與基要", "detail": "使徒信經、基本教義、教會神學論文", "see_also": "初信門訓另見教會與崇拜門"},
            {"slug": "theo-apologetics", "title": "護教", "detail": "信仰與科學、護教學（待補為主）", "see_also": ""},
            {"slug": "theo-spiritual", "title": "靈修神學", "detail": "靈修傳統、操練與靈命成長", "see_also": ""},
        ],
    },
    {
        "slug": "hymns",
        "title": "聖詩與詩歌本",
        "color": "#b45309",
        "desc": "各地華人與英文詩本、聖詩影音（詩班／獨唱／器樂）、聖詩學課程、聖詩史、分析選用、領詩伴奏、合唱訓練、歌集索引與禮儀聖樂。",
        "subs": [
            {"slug": "hymn-chinese-books", "title": "各地華人詩本", "detail": "頌主新歌、真耶穌教會讚美詩、普天頌讚、生命詩歌等", "see_also": ""},
            {"slug": "hymn-cn-pdf", "title": "中文聖詩集 PDF", "detail": "中文聖詩集 PDF 譜本與全本掃描", "see_also": ""},
            {"slug": "hymn-en-hymnal", "title": "英文 Hymnal", "detail": "Lift Up Your Heart、Singing the Faith、Hymnary、英文讚美詩", "see_also": ""},
            {"slug": "hymn-cantonese", "title": "粵語／方言詩本", "detail": "CantonHymn、苗文、黑彝文等方言詩歌", "see_also": ""},
            {"slug": "hymn-av-choir", "title": "聖詩影音·詩班", "detail": "Choral、Acappella、四重唱與詩班錄音", "see_also": ""},
            {"slug": "hymn-av-vocal", "title": "聖詩影音·獨唱與中文詩歌", "detail": "中文詩歌、獨唱、敬拜樂團與長篇影音", "see_also": ""},
            {"slug": "hymn-av-inst", "title": "聖詩影音·器樂伴奏", "detail": "管弦樂、鋼琴與純音樂聖詩伴奏", "see_also": ""},
            {"slug": "hymn-courses", "title": "聖詩學課程", "detail": "實用聖詩學 2024/2020、以樂載道 2017、靈與悟性歌唱", "see_also": "樂理基礎另見音樂與樂理門"},
            {"slug": "hymn-history", "title": "聖詩史", "detail": "聖詩學與歷史發展、Hymn Stories", "see_also": ""},
            {"slug": "hymn-analysis", "title": "聖詩分析與選用", "detail": "聖詩分析、每月聖詩、曲調作曲家與兒童聖詩", "see_also": ""},
            {"slug": "hymn-leading", "title": "領詩與伴奏實務", "detail": "領詩與伴奏、歌單選用、教會司琴", "see_also": "鍵盤樂理另見音樂與樂理門"},
            {"slug": "hymn-choral", "title": "合唱訓練", "detail": "合唱訓練培訓課程與詩班曲譜", "see_also": "普通聲樂合唱另見音樂與樂理門"},
            {"slug": "hymn-index-midi", "title": "歌集索引與 MIDI", "detail": "hy_all hymnal index、聖詩資料庫（標待審、不去重、不刪原檔）", "see_also": ""},
            {"slug": "hymn-liturgical", "title": "聖詩神學與禮儀聖樂", "detail": "禮儀崇拜聖詩與神學反思", "see_also": "禮儀與教會年另見教會與崇拜門"},
        ],
    },
    {
        "slug": "worship",
        "title": "教會與崇拜",
        "color": "#047857",
        "desc": "教會實務、教會歷史、差傳宣教、主日學、青少年門訓、教牧輔導、教會管理、崇拜神學、禮儀、敬拜聖樂與家庭崇拜。",
        "subs": [
            {"slug": "wor-ecclesiology", "title": "教會論實務", "detail": "教會建造、植堂與堂會實務", "see_also": "教會論教義另見神學與信仰門"},
            {"slug": "wor-church-history", "title": "教會歷史", "detail": "大復興、歷代教會與禮儀演變", "see_also": "世界史另見歷史與地理門"},
            {"slug": "wor-cn-church-history", "title": "中國教會與宣教史", "detail": "華人教會史、本色化與宣教史（待補為主）", "see_also": ""},
            {"slug": "wor-missions", "title": "差傳與宣教", "detail": "跨文化宣教、大使命實踐", "see_also": ""},
            {"slug": "wor-sundayschool", "title": "主日學與兒童", "detail": "主日學教材與兒童事工", "see_also": ""},
            {"slug": "wor-youth", "title": "青少年與門訓", "detail": "青少年事工、初信門徒訓練", "see_also": ""},
            {"slug": "wor-pastoral", "title": "教牧與輔導", "detail": "牧養關顧、教牧輔導", "see_also": ""},
            {"slug": "wor-admin", "title": "教會管理與行政", "detail": "教會行政、會議與組織管理", "see_also": ""},
            {"slug": "wor-theology", "title": "崇拜神學", "detail": "敬拜的真諦、不再一樣的敬拜、敬拜神學", "see_also": "聖靈論另見神學與信仰門"},
            {"slug": "wor-liturgy", "title": "禮儀與教會年", "detail": "教會年曆、禮儀流程、聖禮與敬拜舞蹈", "see_also": ""},
            {"slug": "wor-music", "title": "敬拜聖樂", "detail": "敬拜團隊、敬拜模式、當代敬拜與樂隊", "see_also": ""},
            {"slug": "wor-prayer", "title": "禱告與讀經", "detail": "禱告會、讀經帶領與敬拜人生查經", "see_also": ""},
            {"slug": "wor-sermons", "title": "講道與研討會", "detail": "崇拜研討會與講道講義", "see_also": ""},
            {"slug": "wor-choir-admin", "title": "詩班與聖樂行政", "detail": "教會聖樂行政與詩班事奉管理", "see_also": "合唱訓練另見聖詩與詩歌本門"},
            {"slug": "wor-ref", "title": "崇拜參考文獻", "detail": "Worship Ref、網頁文獻與參考資料", "see_also": ""},
            {"slug": "wor-family", "title": "家庭崇拜", "detail": "基督徒家庭敬拜與親子靈修", "see_also": ""},
        ],
    },
    {
        "slug": "music",
        "title": "音樂與樂理",
        "color": "#be123c",
        "desc": "記譜、節奏、音階調式、轉調、和弦和聲、對位賦格、曲式分析、視唱練耳、編曲、樂器、音樂史與指揮合奏。",
        "subs": [
            {"slug": "mus-notation", "title": "記譜與認譜", "detail": "音符記錄、強弱表情記號與基礎樂理", "see_also": ""},
            {"slug": "mus-rhythm", "title": "節奏與拍子", "detail": "節奏教程、節拍與複合拍子", "see_also": ""},
            {"slug": "mus-scales", "title": "音程音階調式", "detail": "音程、大小調、教會調式與五聲音階", "see_also": ""},
            {"slug": "mus-modulation", "title": "轉調移調", "detail": "轉調、移調與調性關係", "see_also": ""},
            {"slug": "mus-harmony", "title": "和弦與和聲", "detail": "三和弦、七和弦、四部和聲、爵士和聲與好和弦", "see_also": ""},
            {"slug": "mus-counterpoint", "title": "對位與賦格", "detail": "復調對位、卡農與賦格藝術", "see_also": ""},
            {"slug": "mus-form", "title": "曲式與作品分析", "detail": "曲式學、樂曲結構與譜例分析庫", "see_also": ""},
            {"slug": "mus-ear", "title": "視唱練耳", "detail": "聽音訓練、視唱與音樂聽寫", "see_also": ""},
            {"slug": "mus-comp", "title": "作曲編曲", "detail": "配器、動機發展、流行歌曲編寫", "see_also": ""},
            {"slug": "mus-vocal", "title": "聲樂與合唱（普通）", "detail": "發聲法與普通合唱；教會詩班另見聖詩門", "see_also": "教會合唱訓練另見聖詩與詩歌本門"},
            {"slug": "mus-keyboard", "title": "鍵盤", "detail": "鋼琴技巧、指法與鍵盤伴奏（教會司琴主歸聖詩）", "see_also": "教會司琴另見聖詩與詩歌本門"},
            {"slug": "mus-cn-inst", "title": "中樂", "detail": "古箏、二胡、琵琶、笛子等民族樂器", "see_also": ""},
            {"slug": "mus-orch-pop", "title": "管弦與流行樂器", "detail": "弦樂、管樂、吉他、鼓組與流行樂器", "see_also": ""},
            {"slug": "mus-history", "title": "音樂史", "detail": "中西音樂史、巴洛克至現代時期與音樂欣賞", "see_also": ""},
            {"slug": "mus-prod", "title": "音樂製作與治療", "detail": "DAW 製作、混音與音樂治療", "see_also": ""},
            {"slug": "mus-conducting", "title": "指揮與合奏", "detail": "指揮法、總譜閱讀與樂團合奏", "see_also": ""},
        ],
    },
    {
        "slug": "art",
        "title": "藝術與建築",
        "color": "#0f766e",
        "desc": "中國與西方建築史、園林、教堂與宗教建築、建築大師、書畫、篆刻、雕塑、工藝、設計攝影與美術鑑賞。",
        "subs": [
            {"slug": "art-cn-arch", "title": "中國建築史與工藝", "detail": "中國古建築、木構營造與古代家居美學", "see_also": ""},
            {"slug": "art-cn-garden", "title": "中國園林", "detail": "江南園林、造園美學與空間設計", "see_also": ""},
            {"slug": "art-west-arch", "title": "西方建築史", "detail": "古典、哥德、巴洛克與現代建築入門", "see_also": ""},
            {"slug": "art-church-arch", "title": "教堂與宗教建築", "detail": "教堂建築、聖殿空間與宗教建築美學", "see_also": "聖經會幕聖殿另見聖經門"},
            {"slug": "art-masters", "title": "建築大師與名作", "detail": "建築大師傳記、經典代表作與奇特現代建築", "see_also": ""},
            {"slug": "art-world-arch", "title": "世界地域建築", "detail": "世界各地民居、伊斯蘭與亞洲地域建築", "see_also": ""},
            {"slug": "art-cn-paint", "title": "中國書畫", "detail": "山水、花鳥、人物畫與名畫賞析", "see_also": ""},
            {"slug": "art-west-paint", "title": "西方繪畫", "detail": "文藝復興、印象派至現代西方繪畫", "see_also": ""},
            {"slug": "art-calligraphy", "title": "書法篆刻", "detail": "篆隸楷行草書法與印章篆刻", "see_also": ""},
            {"slug": "art-sculpture", "title": "雕塑", "detail": "中西雕塑藝術與石窟造像", "see_also": ""},
            {"slug": "art-craft", "title": "工藝", "detail": "陶瓷、漆器、玉器、青銅與傳統工藝", "see_also": ""},
            {"slug": "art-design", "title": "設計與攝影", "detail": "平面設計、色彩構圖與攝影", "see_also": ""},
            {"slug": "art-stage", "title": "戲劇舞蹈", "detail": "舞台表演、戲曲與舞蹈藝術", "see_also": ""},
            {"slug": "art-appreciation", "title": "美術鑑賞課程", "detail": "綜合美術通識、構圖與鑑賞圖卡", "see_also": ""},
        ],
    },
    {
        "slug": "history",
        "title": "歷史與地理",
        "color": "#9a3412",
        "desc": "中國與世界歷史、考古文物、中外博物館、中國與世界地理及旅遊地圖。",
        "subs": [
            {"slug": "hist-cn-dyn", "title": "中國通史與朝代", "detail": "先秦至明清朝代脈絡與通史", "see_also": ""},
            {"slug": "hist-cn-topic", "title": "中國專題", "detail": "制度、人物、文化專題", "see_also": ""},
            {"slug": "hist-cn-arch", "title": "中國考古", "detail": "考古發現、遺址與出土文物", "see_also": ""},
            {"slug": "hist-asia", "title": "亞洲史", "detail": "東亞、南亞與東南亞歷史", "see_also": ""},
            {"slug": "hist-west-ancient", "title": "西方古代史", "detail": "希臘、羅馬與地中海古文明", "see_also": ""},
            {"slug": "hist-europe", "title": "歐洲史", "detail": "中世紀、文藝復興至近代歐洲", "see_also": ""},
            {"slug": "hist-americas", "title": "美洲史", "detail": "北美與拉丁美洲歷史（薄）", "see_also": ""},
            {"slug": "hist-mideast", "title": "中東史", "detail": "兩河、波斯與中東史（薄；聖經史另見聖經門）", "see_also": "聖經歷史背景另見聖經門"},
            {"slug": "hist-war", "title": "近現代戰爭專題", "detail": "近現代戰史與軍事歷史脈絡", "see_also": ""},
            {"slug": "hist-museum-cn", "title": "中國博物館與文物", "detail": "故宮、國博與地方館藏文物", "see_also": ""},
            {"slug": "hist-museum-world", "title": "外國博物館", "detail": "羅浮宮、大英博物館等世界館藏", "see_also": ""},
            {"slug": "hist-geo-cn", "title": "中國地理", "detail": "山川水系、省區與自然地理", "see_also": ""},
            {"slug": "hist-geo-world", "title": "世界地理", "detail": "五大洲地形、氣候與國家地理", "see_also": ""},
            {"slug": "hist-travel", "title": "旅遊與地圖", "detail": "中外旅遊圖文、路線與地圖導覽", "see_also": ""},
        ],
    },
    {
        "slug": "humanities",
        "title": "人文通識",
        "color": "#334155",
        "desc": "哲學、心理學、人格測驗（含 MBTI）、中外文學與語文、社會科學、管理經濟、中醫養生、軍事、宗教比較及待整理暫存。",
        "subs": [
            {"slug": "hum-phil", "title": "哲學", "detail": "諸子思想、易經思想、西方哲學與邏輯", "see_also": ""},
            {"slug": "hum-psych", "title": "心理學", "detail": "認知、情緒與發展心理學", "see_also": ""},
            {"slug": "hum-personality", "title": "人格測驗", "detail": "MBTI（從神學門移出）、九型人格與性格測評", "see_also": ""},
            {"slug": "hum-cn-lit", "title": "中國文學", "detail": "詩詞、古文、諸子/易經典籍與文學史", "see_also": ""},
            {"slug": "hum-world-lit", "title": "外國文學", "detail": "歐美與世界經典文學名著", "see_also": ""},
            {"slug": "hum-cn-lang", "title": "中文語文", "detail": "漢字、修辭、寫作與中文語文", "see_also": ""},
            {"slug": "hum-en-lang", "title": "英文", "detail": "英語詞彙、文法與閱讀", "see_also": ""},
            {"slug": "hum-other-lang", "title": "其他語言", "detail": "日韓歐陸與多語學習", "see_also": ""},
            {"slug": "hum-soc", "title": "社會學人類學", "detail": "社會結構、文化人類學與田野觀察", "see_also": ""},
            {"slug": "hum-econ", "title": "經濟財務", "detail": "經濟學常識、理財與金融", "see_also": ""},
            {"slug": "hum-mgmt", "title": "管理思維", "detail": "組織管理、溝通決策與效率方法", "see_also": ""},
            {"slug": "hum-med", "title": "中醫藥與養生", "detail": "中醫基礎、本草與養生保健", "see_also": ""},
            {"slug": "hum-mil", "title": "軍事", "detail": "軍事裝備、戰略與國防知識", "see_also": ""},
            {"slug": "hum-religion-cmp", "title": "宗教比較", "detail": "佛教、各國諸神圖鑒、易經文化面（神學夾不再混收）", "see_also": ""},
            {"slug": "hum-edu", "title": "教育與兒童", "detail": "家庭教育、學習法與兒童發展", "see_also": ""},
            {"slug": "hum-life", "title": "生活應用", "detail": "日常百科與生活技能", "see_also": ""},
            {"slug": "hum-tech", "title": "電腦與筆記", "detail": "軟體工具、筆記導圖與數位工作法", "see_also": ""},
            {"slug": "hum-staging", "title": "待整理暫存", "detail": "只作過渡，不當主入口；無法從路徑與檔名辨識的項目暫放於此", "see_also": ""},
        ],
    },
]


def _any(text: str, kws: tuple[str, ...]) -> bool:
    return any(k in text for k in kws)


import re


def _word(text: str, words: tuple[str, ...]) -> bool:
    return any(re.search(rf"\b{re.escape(w)}\b", text) for w in words)


def _match_bible_book(both_low: str) -> tuple[str, str] | None:
    if _any(both_low, ("創世", "出埃及", "利未", "民數", "申命", "五經", "摩西", "挪亞", "方舟", "genesis", "exodus", "leviticus", "numbers", "deuteronomy", "noah", "priesthood")):
        return ("bible", "bible-pentateuch")
    if _any(both_low, ("約書亞", "士師", "路得", "撒母耳", "列王", "歷代", "以斯拉", "尼希米", "以斯帖", "大衛", "所羅門", "joshua", "judges", "samuel", "kings", "chronicles", "ezra", "nehemiah", "esther")) or _word(both_low, ("ruth",)):
        return ("bible", "bible-history-books")
    if _any(both_low, ("約伯", "詩篇", "箴言", "傳道", "雅歌", "psalm", "proverbs", "ecclesiastes", "song of solomon")) or _word(both_low, ("job",)):
        return ("bible", "bible-wisdom")
    if _any(both_low, ("以賽亞", "耶利米", "哀歌", "以西結", "但以理", "isaiah", "jeremiah", "lamentations", "ezekiel", "daniel")):
        return ("bible", "bible-major-prophets")
    if _any(both_low, ("何西阿", "約珥", "阿摩司", "俄巴底", "約拿", "彌迦", "那鴻", "哈巴谷", "西番雅", "哈該", "撒迦利亞", "瑪拉基", "hosea", "obadiah", "jonah", "micah", "nahum", "habakkuk", "zephaniah", "haggai", "zechariah", "malachi")) or _word(both_low, ("joel", "amos")):
        return ("bible", "bible-minor-prophets")
    if _any(both_low, ("馬太", "馬可", "路加", "約翰福音", "四福音", "符類", "sermon on the mount", "matthew", "gospel of john")) or _word(both_low, ("mark", "luke")):
        return ("bible", "bible-gospels")
    if _any(both_low, ("使徒行傳", "羅馬", "哥林多", "加拉太", "以弗所", "腓立比", "歌羅西", "帖撒", "提摩太", "提多", "腓利門", "保羅", "romans", "corinthians", "galatians", "ephesians", "philippians", "colossians", "thessalonians", "timothy", "philemon")) or _word(both_low, ("acts", "titus", "eph")):
        return ("bible", "bible-epistles")
    if _any(both_low, ("希伯來", "雅各", "彼得", "約翰一", "約翰二", "約翰三", "猶大", "啟示錄", "hebrews", "revelation", "revealation", "apocalypse")) or _word(both_low, ("james", "peter", "jude")):
        return ("bible", "bible-general-rev")
    return None


def classify_item(storage_id: str, rel_path: str, filename: str, ext: str, lcc_class: str | None) -> tuple[str, str]:
    """Return ONE primary (cat_slug, sub_slug) using storage_id + folder path + filename."""
    rp_norm = rel_path.replace("\\", "/")
    rp_low = rp_norm.lower()
    fn_low = filename.lower()
    parts = Path(rel_path).parts[:-1]
    top = parts[0] if parts else ""
    top_low = top.lower()
    sub1 = parts[1] if len(parts) > 1 else ""
    sub1_low = sub1.lower()
    both_low = f"{rp_low} {fn_low}"

    # ---------------- 1. C_WORKERS (Hard moves first!) ----------------
    if storage_id == "C_WORKERS":
        if "mbti" in both_low:
            return ("humanities", "hum-personality")
        if "教會_神學" in rp_low or "神學" in fn_low:
            return ("theology", "theo-creeds")
        if _any(both_low, ("四律", "第一律", "第二律", "第三律", "第四律")):
            return ("theology", "theo-hamartiology")
        if "00 精读圣经" in top_low or "bible books dir" in top_low:
            return ("bible", "bible-intro")
        if "00 百步四寶" in top_low:
            return ("bible", "bible-workers")
        return ("bible", "bible-workers")

    # ---------------- 2. F_BIBLE_MP4 (Strict bible-intro & bible-geo; fill theology gaps honestly) ----------------
    if storage_id == "F_BIBLE_MP4":
        if "god & gospel" in top_low:
            return ("theology", "theo-soteriology")
        if "theology" in top_low:
            if _any(both_low, ("trinity", "三一", "who is god")):
                return ("theology", "theo-god")
            if _any(both_low, ("incarnation", "ascend", "jesus christ")):
                return ("theology", "theo-christology")
            if _any(both_low, ("sin", "image of god", "three uses of the law")):
                return ("theology", "theo-hamartiology")
            if _any(both_low, ("salvation", "justification", "grace of god")):
                return ("theology", "theo-soteriology")
            if _any(both_low, ("bible and covenant",)):
                return ("theology", "theo-revelation")
            if _any(both_low, ("120 bible hymns",)):
                return ("hymns", "hymn-leading")
            if _any(both_low, ("释经学",)):
                return ("bible", "bible-intro")
            if _any(both_low, ("ryan reeves",)):
                return ("worship", "wor-church-history")
            if _any(both_low, ("教會領導", "75樓做崇拜")):
                return ("worship", "wor-admin")
            return ("theology", "theo-creeds")
        if _any(both_low, ("耶穌基督是誰", "耶稣基督是谁", "messianic", "genealogy of jesus", "christ")):
            return ("theology", "theo-christology")
        if _any(both_low, ("trinity", "神的屬性", "attributes of god")):
            return ("theology", "theo-god")
        if _any(both_low, ("科學", "護教", "questions science", "science confirm")):
            return ("theology", "theo-apologetics")
        if _any(both_low, ("默示", "正典", "inspiration", "inerrancy")):
            return ("theology", "theo-revelation")
        if _any(both_low, ("word study", "希伯來", "希臘")):
            return ("bible", "bible-lang")
        if _any(both_low, ("tabernacle", "temple", "會幕", "聖殿", "panorama photographs of israel", "shiloh, israel", "pool of siloam", "water aqueduct", "conquest - judges maps", "聖地團")):
            return ("bible", "bible-geo")
        if "graphs" in sub1_low or "chart" in fn_low or "timeline" in fn_low:
            return ("bible", "bible-charts")
        if "history & background" in top_low or "5 covenants" in sub1_low:
            return ("bible", "bible-bg")
        if "gospel of mark" in top_low:
            return ("bible", "bible-gospels")
        if "apocalypse" in top_low or "00 revelation" in sub1_low:
            return ("bible", "bible-general-rev")
        # Strict bible-intro ONLY for canon/reading/translations/overview
        if "introduction to the bible" in top_low or "bibles 版本" in top_low or _any(both_low, ("正典", "默示", "讀經法", "譯本", "who-wrote-bible", "how to read", "總覽", "overview")):
            return ("bible", "bible-intro")
        bk = _match_bible_book(both_low)
        if bk:
            return bk
        if ext.lower() in {".jpg", ".jpeg", ".png", ".webp", ".gif"}:
            return ("bible", "bible-charts")
        return ("bible", "bible-bg")

    # ---------------- 3. C_HYMNBOOK ----------------
    if storage_id == "C_HYMNBOOK":
        if "英文" in top_low or "lift up your hart" in top_low or "english" in top_low:
            return ("hymns", "hymn-en-hymnal")
        if _any(top_low, ("苗文", "黑彝文", "粵", "canton")):
            return ("hymns", "hymn-cantonese")
        if ext.lower() == ".pdf":
            return ("hymns", "hymn-cn-pdf")
        return ("hymns", "hymn-chinese-books")

    # ---------------- 4. F_PH_HYMN ----------------
    if storage_id == "F_PH_HYMN":
        if "orchestra" in top_low or "instrument" in top_low:
            return ("hymns", "hymn-av-inst")
        if "choral" in top_low:
            return ("hymns", "hymn-av-choir")
        return ("hymns", "hymn-av-vocal")

    # ---------------- 5. F_PH_PRACTICAL ----------------
    if storage_id == "F_PH_PRACTICAL":
        if "使徒信經" in top_low:
            return ("theology", "theo-creeds")
        if "00 Hymn_Song Books" in top:
            if _any(sub1_low, ("hy_all hymnal index", "聖詩資料庫", "index_of hymns")):
                return ("hymns", "hymn-index-midi")
            if _any(sub1_low, ("cantonhymn", "粵語")):
                return ("hymns", "hymn-cantonese")
            if _any(sub1_low, ("hymnary", "singing the faith", "english", "hymnbooks", "praise & worship lyrics")):
                return ("hymns", "hymn-en-hymnal")
            if _any(sub1_low, ("中文聖詩集",)):
                return ("hymns", "hymn-cn-pdf")
            if _any(sub1_low, ("生命詩歌", "青年聖歌", "心曲_新心聖詩")):
                return ("hymns", "hymn-chinese-books")
            if "00 歌單" in sub1_low:
                return ("hymns", "hymn-leading")
            return ("hymns", "hymn-index-midi")
        if "choral_course" in top_low:
            return ("hymns", "hymn-choral")
        if "hymnology_history" in top_low or "hymn stories" in top_low:
            return ("hymns", "hymn-history")
        if _any(top_low, ("hymn_study", "hymn_usage_hymn of the month", "hymn_selection", "hymn_usage_children", "hymn tune & composer")):
            return ("hymns", "hymn-analysis")
        if "hymn_usage 領詩" in top_low:
            return ("hymns", "hymn-leading")
        if "pa 教會聖樂行政" in top_low:
            return ("worship", "wor-choir-admin")
        if "liturgical worship" in top_low:
            return ("hymns", "hymn-liturgical")
        return ("hymns", "hymn-courses")

    # ---------------- 6. F_PW_WORSHIP ----------------
    if storage_id == "F_PW_WORSHIP":
        if "聖靈" in both_low:
            return ("theology", "theo-pneumatology")
        if "00 基督徒家庭敬拜" in top_low or "家庭" in top_low:
            return ("worship", "wor-family")
        if "大复兴" in top_low or "天主教儀式與聖人" in top_low:
            return ("worship", "wor-church-history")
        if _any(top_low, ("宣教", "差傳", "mission")):
            return ("worship", "wor-missions")
        if _any(top_low, ("主日學", "兒童")):
            return ("worship", "wor-sundayschool")
        if _any(top_low, ("青少年", "門訓")):
            return ("worship", "wor-youth")
        if _any(top_low, ("教牧", "輔導")):
            return ("worship", "wor-pastoral")
        if _any(top_low, ("00 教會年歷", "敬拜禮儀", "禮儀禮", "dance in the church")):
            return ("worship", "wor-liturgy")
        if _any(top_low, ("禱告", "讀經", "敬拜人生查經")):
            return ("worship", "wor-prayer")
        if _any(top_low, ("研討會", "講道")):
            return ("worship", "wor-sermons")
        if _any(top_low, ("00 敬拜的真谛", "00 不再一样的敬拜", "敬拜教導", "敬拜人生")) or "敬拜神學" in fn_low:
            return ("worship", "wor-theology")
        if _any(top_low, ("爵士鼓", "drum")) or ("00 樂器" in top_low and "鼓" in both_low):
            return ("music", "mus-orch-pop")
        if "樂理" in top_low:
            return ("music", "mus-notation")
        if "打譜軟件" in top_low:
            return ("music", "mus-prod")
        if _any(top_low, ("00 worship ref", "00 webpages", "00 worship_webpages", "web - 敬拜", "web -體會音樂", "doc scann", "音樂營_文章", "_gsdata_")):
            return ("worship", "wor-ref")
        return ("worship", "wor-music")

    # ---------------- 7. F_MUSIC_THEORY ----------------
    if storage_id == "F_MUSIC_THEORY":
        if "10.12 modulation" in top_low or _any(top_low, ("modulation", "transpos", "轉調", "移調")):
            return ("music", "mus-modulation")
        if _any(top_low, ("11.06 fugue", "11.08 contrapuntal", "11.10 contrapuntal", "13 counterpoint", "0 art of fugue", "counterpoint")):
            return ("music", "mus-counterpoint")
        if _any(top_low, ("11 musical form", "11.00 ", "11.01 ", "11.02 ", "11.03 ", "11.04 ", "11.05 ", "11.06 rondo", "11.07 ", "00 analysis", "0 sequence", "18 sequence", "0 固定音型")):
            return ("music", "mus-form")
        if _any(top_low, ("09 triads", "09.", "10 harmony", "10.", "12 chromatic", "14 jazz", "0 好和弦", "cadence")):
            return ("music", "mus-harmony")
        if _any(top_low, ("15 song writing", "16 accompaniment", "19 风格技巧", "0 descants", "00 pop music", "0 happy birthday")):
            return ("music", "mus-comp")
        if _any(top_low, ("17 sight", "00 sonicfit")):
            return ("music", "mus-ear")
        if _any(top_low, ("18 timbres", "音色")):
            return ("music", "mus-orch-pop")
        if _any(top_low, ("04 scale", "04.", "05 key", "05.", "06 interval")):
            return ("music", "mus-scales")
        if _any(top_low, ("02 notation & rhythm", "03 notation & meter")):
            return ("music", "mus-rhythm")
        if _any(top_low, ("01 alphanotes", "01 notation", "08 dynamics", "00 g major", "00 graphic", "00 lydia", "00 music", "00 樂理", "00 簡單易懂", "0 樂理教程選", "00 tsm")):
            return ("music", "mus-notation")
        if _any(top_low, ("vocal", "singing", "聲樂")):
            return ("music", "mus-vocal")
        if _any(top_low, ("piano", "keyboard", "鋼琴")):
            return ("music", "mus-keyboard")
        if _any(top_low, ("conduct", "指揮")):
            return ("music", "mus-conducting")
        if _any(top_low, ("history", "音樂欣賞")):
            return ("music", "mus-history")
        return ("music", "mus-notation")

    # ---------------- 8. F_XHS ----------------
    if storage_id == "F_XHS":
        # Check `temp jpg 3` by its internal subfolder!
        target_top = sub1_low if top_low == "temp jpg 3" and sub1 else top_low
        target_sub = (parts[2].lower() if len(parts) > 2 else "") if top_low == "temp jpg 3" else sub1_low
        t_all = f"{target_top} {target_sub} {fn_low}"

        # Bible in XHS
        if "00 聖經 bible" in top_low:
            if "聖經地理" in sub1_low:
                return ("bible", "bible-geo")
            if "聖經總論" in sub1_low:
                return ("bible", "bible-intro")
            if "ot history maps" in sub1_low:
                return ("bible", "bible-charts")
            if "聖經史與中國史" in sub1_low or "歷史_新約" in sub1_low:
                return ("bible", "bible-bg")
            if "歷史_舊約" in sub1_low:
                bk = _match_bible_book(both_low)
                if bk:
                    return bk
                return ("bible", "bible-bg")
            return ("bible", "bible-bg")

        # Religion folder in XHS (Hard moves!)
        if "00 學問_宗教" in target_top:
            if "教會管理" in t_all:
                return ("worship", "wor-admin")
            if "聖經猶太人歷史" in t_all:
                return ("bible", "bible-bg")
            if _any(t_all, ("佛教", "諸神", "易經")):
                return ("humanities", "hum-religion-cmp")
            if "基督教" in t_all:
                return ("theology", "theo-creeds")
            return ("humanities", "hum-religion-cmp")

        # Music 4 folders in XHS
        if "00 音樂_樂理" in target_top:
            if "和聲" in target_sub or "和弦" in t_all:
                return ("music", "mus-harmony")
            if "節奏" in target_sub:
                return ("music", "mus-rhythm")
            if "調" in target_sub or "音階" in target_sub:
                return ("music", "mus-scales")
            return ("music", "mus-notation")
        if "00 音樂_樂器" in target_top:
            if "鋼琴" in target_sub or "piano" in t_all:
                return ("music", "mus-keyboard")
            if "中樂" in target_sub:
                return ("music", "mus-cn-inst")
            return ("music", "mus-orch-pop")
        if "00 音樂_聲樂" in target_top:
            return ("music", "mus-vocal")
        if "00 音樂_應用" in target_top:
            if "音樂史" in t_all:
                return ("music", "mus-history")
            if "治療" in t_all or "製作" in t_all:
                return ("music", "mus-prod")
            if "指揮" in t_all:
                return ("music", "mus-conducting")
            return ("music", "mus-comp")

        # Architecture & Art in XHS (including temp jpg 3!)
        if "建築" in target_top:
            if "宗教建築" in t_all or "教堂" in t_all:
                return ("art", "art-church-arch")
            if "園林" in t_all:
                return ("art", "art-cn-garden")
            if "大師" in t_all or "名作" in t_all or "奇特建築" in t_all:
                return ("art", "art-masters")
            if "中國" in target_top or "中国" in target_top:
                return ("art", "art-cn-arch")
            if "西方" in target_top:
                return ("art", "art-west-arch")
            return ("art", "art-world-arch")
        if "藝術" in target_top:
            if _any(t_all, ("書法", "篆刻")):
                return ("art", "art-calligraphy")
            if "雕塑" in t_all:
                return ("art", "art-sculpture")
            if "工藝" in t_all or "陶瓷" in t_all:
                return ("art", "art-craft")
            if "設計" in t_all or "攝影" in t_all:
                return ("art", "art-design")
            if "戲劇" in t_all or "舞蹈" in t_all:
                return ("art", "art-stage")
            if "書畫_中國" in target_top or "藝術書晝  中國" in target_top:
                return ("art", "art-cn-paint")
            if "西方" in target_top:
                return ("art", "art-west-paint")
            return ("art", "art-appreciation")

        # History & Geography in XHS (including temp jpg 3!)
        if "博物館" in target_top:
            if _any(t_all, ("羅浮宮", "大英", "西方", "外國", "埃及", "歐洲")):
                return ("history", "hist-museum-world")
            return ("history", "hist-museum-cn")
        if "歷史_中國" in target_top:
            if "考古" in t_all:
                return ("history", "hist-cn-arch")
            return ("history", "hist-cn-dyn")
        if "歷史_外國" in target_top or "歷史_西方" in target_top:
            if _any(t_all, ("希臘", "羅馬", "古埃及", "兩河", "古代")):
                return ("history", "hist-west-ancient")
            if _any(t_all, ("美國", "美洲")):
                return ("history", "hist-americas")
            if _any(t_all, ("中東", "阿拉伯", "波斯")):
                return ("history", "hist-mideast")
            if _any(t_all, ("日本", "韓國", "印度", "東南亞", "亞洲")):
                return ("history", "hist-asia")
            if _any(t_all, ("二戰", "一戰", "戰爭")):
                return ("history", "hist-war")
            return ("history", "hist-europe")
        if "學問_地理" in target_top:
            if "中國" in t_all:
                return ("history", "hist-geo-cn")
            return ("history", "hist-geo-world")
        if "旅遊" in target_top:
            return ("history", "hist-travel")

        # Humanities in XHS (including temp jpg 3!)
        if "哲学" in target_top or "哲學" in target_top:
            if "宗教" in target_top and _any(t_all, ("佛教", "諸神", "神話")):
                return ("humanities", "hum-religion-cmp")
            return ("humanities", "hum-phil")
        if "心理學" in target_top:
            return ("humanities", "hum-psych")
        if "人格測試" in target_top:
            return ("humanities", "hum-personality")
        if "文學" in target_top:
            if "外国" in target_top or "外國" in target_top or "西方" in target_top:
                return ("humanities", "hum-world-lit")
            return ("humanities", "hum-cn-lit")
        if "語文-中文" in target_top:
            return ("humanities", "hum-cn-lang")
        if "語文 英文" in target_top:
            return ("humanities", "hum-en-lang")
        if "語言學習" in target_top:
            return ("humanities", "hum-other-lang")
        if "社會學" in target_top:
            return ("humanities", "hum-soc")
        if "經濟財務" in target_top:
            return ("humanities", "hum-econ")
        if "管理思維" in target_top:
            return ("humanities", "hum-mgmt")
        if "醫葯" in target_top or "中醫" in target_top:
            return ("humanities", "hum-med")
        if "軍事" in target_top:
            return ("humanities", "hum-mil")
        if "應用_生活" in target_top:
            return ("humanities", "hum-life")
        if "應用_電腦" in target_top or "應用_筆記" in target_top:
            return ("humanities", "hum-tech")
        if "教育" in target_top or "兒童" in target_top:
            return ("humanities", "hum-edu")

        return ("humanities", "hum-staging")

    return ("humanities", "hum-staging")
