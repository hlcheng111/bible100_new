# -*- coding: utf-8 -*-
"""金級頁面共用組件：讓每科只需提供內容，結構（六段版型）一致。"""
from gold_lib import *

STATUS_NOTE = ("金級（AI 起草・自動檢查通過・未經人審）。連結、經文與影片已由程式逐一檢查；內容仍須牧者或老師審閱。")
LDS = '<span class="pending">末世聖徒教會詩班，只供聽音樂</span>'
LDS_WARN = "<b>提醒：</b>%s 這裡只用來聽音樂，不代表認同其教義。"


def W(label, title):
    return en(label, wiki_en(title))


def WZ(label, title):
    return zh(label, wiki_zh(title))


def ext_li(label, url, status=LINKOK):
    return '<a href="%s" target="_blank" rel="noopener">%s</a> %s' % (href_attr(url), label, status)


def wiki_li(label, title, status=LINKOK):
    return ext_li("Wikipedia：" + label, wiki_en(title), status)


def yt_li(vid, label, lds=False):
    return yt_btn(vid) + ' <a href="%s" target="_blank" rel="noopener">%s</a> %s%s' % (
        yt_url(vid), label, OK, (" " + LDS) if lds else "")


def table31(rows, note=True):
    t = table(["子題（中文 · English）", "學習痛點", "經文起點", "實例", "證據 · 查證連結"], rows)
    if note:
        t += ('<p style="font-size:13px;color:#3b3470">%s（%s）：只確認「網頁存在、主題相符」。'
              '<b>該頁是否完全支持這一句話，請你自己點開核對</b>。</p>' % (vf("連結已由程式檢查可開"), VERIFIED_DATE))
    return sub("3.1 子題表", t)


def std_s1(did, code, zh_name, center_sub, neighbors, color, caption, intro, three_cards, who, note=None):
    svg = radial(did, "%s 在學科山脈中的位置" % zh_name, "中間是 %s %s，周圍是鄰居，方塊可以點。" % (code, zh_name),
                 "%s %s" % (code, zh_name), center_sub, neighbors, color=color)
    return (figure(svg, "<b>這科在山脈的位置：</b>" + caption) + "\n" + intro + "\n" + cards(three_cards)
            + '\n<h3 style="color:#c2410c;margin:16px 0 4px">適合誰</h3>\n<ul>\n'
            + "\n".join("<li><strong>%s</strong>：%s</li>" % (a, b) for a, b in who) + "\n</ul>\n"
            + callout("目前狀態：", note or STATUS_NOTE))


def std_s5(l1, l2, l3, internal, external, media_items, files, term_list, bounds, flow_steps=None):
    ev3 = evidence_three(l1, l2, l3, flow_steps)
    bl = "<ul>\n" + "\n".join("<li>%s</li>" % b for b in bounds) + (
        "\n<li>AI 起草內容不是學術或神學權威，須由老師或牧者審閱後才可作教材使用。</li>\n</ul>")
    return "\n".join([
        sub("5.1 證據三層", ev3),
        sub("5.2 找資料（站內 · 站外 · 媒體 · 課件）", resources(internal, external, media_items, files), sid="s52"),
        ADDER_HTML,
        sub("5.3 術語（中文 · English）", terms(term_list)),
        sub("5.4 教派界線與待查證清單", bl),
    ])


def std_s6(steps, exA, game_note, exB, exC_text, exC_link, qa, nxt, plan=True):
    f = flow(steps, "#15803d")
    A = exercise("A", exA[0], exA[1], exA[2])
    game = sub(game_note[0], '<div class="game" id="game"></div>\n<button class="btn primary" id="gCheck" type="button">對答案</button>\n'
               '<button class="btn" id="gReset" type="button">重來</button>\n<div class="game-msg" id="gMsg"></div>\n'
               '<p style="font-size:13px;color:#3b3470">%s</p>' % game_note[1])
    B = exercise("B", exB[0], exB[1], exB[2])
    C = sub(exC_text[0], '<div class="ex"><p>%s</p>%s</div>' % (exC_text[1], exC_link))
    Q = sub("自我檢核", qa_block(qa))
    N = next_cards(nxt)
    return "\n".join([f, A, game, B, C, Q, PLAN_HTML, '<h3 style="color:#15803d;margin:18px 0 4px">下一站</h3>', N])


def finish(p, s1, s2, s3, s4, s5, s6, pairs, opts):
    p.update(s1=s1, s2=s2, s3=s3, s4=s4, s5=s5, s6=s6, pairs=pairs, opts=opts)
    return p


def steps4(a, b, c, d):
    return [("① %s" % a[0], a[1]), ("② %s" % b[0], b[1]), ("③ %s" % c[0], c[1]), ("④ %s" % d[0], d[1])]


STD_NEXT_TAIL = [
    ("../learn_landing.html", "回科目庫", "學聖詩 · 七門", "回七門總覽看其他科"),
    ("../landing.html", "回樂以載道", "總地圖", "換一首詩或換一個方向"),
]


def hrow(*cells):
    return list(cells)


def timeline_svg(title, desc, items, note, aid="d2a"):
    n = len(items)
    gap = 540.0 / max(n - 1, 1)
    dots = ""
    for i, (yr, zh_, en_, c) in enumerate(items):
        x = int(30 + i * gap)
        dots += ('<circle cx="%d" cy="110" r="10" fill="%s" stroke="#fff" stroke-width="2.5"/>'
                 '<text x="%d" y="82" font-size="12" font-weight="800" fill="%s" text-anchor="middle">%s</text>'
                 '<text x="%d" y="148" font-size="13" font-weight="800" fill="%s" text-anchor="middle">%s</text>'
                 '<text x="%d" y="166" font-size="10.5" fill="#4b4590" text-anchor="middle">%s</text>' % (x, c, x, c, yr, x, c, zh_, x, en_))
    return ('<svg viewBox="0 0 600 200" role="img" aria-labelledby="%sT %sD" width="600"><title id="%sT">%s</title>'
            '<desc id="%sD">%s</desc><line x1="30" y1="110" x2="570" y2="110" stroke="#3b3470" stroke-width="3"/>%s'
            '<text x="300" y="30" font-size="13" fill="#5b4fa3" text-anchor="middle">%s</text></svg>' % (aid, aid, aid, title, aid, desc, dots, note))
