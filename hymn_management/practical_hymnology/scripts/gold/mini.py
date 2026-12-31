# -*- coding: utf-8 -*-
from pagekit import *

_LV = {"l1": "可核對", "l2": "詮釋", "l3": "待查證"}


def _lnk(items):
    return ['<a href="%s">%s</a>' % (h, l) for h, l in items]


def mk(S):
    door = S["door"]
    col = "#0f766e" if door == "LIFE" else "#c2410c"
    idn = "e1" if door == "LIFE" else "d1"
    p = dict(code=S["code"], door=door, zh=S["zh"], en=S["en"], type_label=S["type"],
             lens_badge=S["lens"], route_badge=S["route"])
    p["lead"] = S["lead"]
    w1 = '<blockquote>%s</blockquote><p class="zh-t">%s</p>' % S["w1"]
    w2 = ('<p style="margin:0 0 6px">%s</p>'
          '<p class="zh-t"><span class="pending">影片待補</span> 本科暫無已核實的影片；請按上方連結在 YouTube 搜尋，聽聽這首詩。</p>'
          % med("YouTube 搜尋", "https://www.youtube.com/results?search_query=" + S["yt"]))
    verse, ref, b = S["w3"]
    w3 = '<blockquote>%s<br>—— %s（和合本）</blockquote>' % (verse, ref) + b
    en, zh, lk = S["w4"]
    w4 = ('<span class="pending">名人引文待補</span><blockquote>%s</blockquote>'
          '<p class="zh-t"><b>這是維基對「%s」的描述，不是名人金句。</b>意譯：%s</p>' % (en, S["w4name"], zh)) + lk
    p["opening"] = opening(S["hook"], w1, w2, w3, w4)

    nb = [dict(label=a, sub=b2, href=c) for a, b2, c in S["nb"]]
    s1 = std_s1(idn, S["code"], S["zh"], S["center"], nb, DOORS[door]["c"], S["caption"], S["intro"],
                S["three"], S["who"], note=S.get("note"))
    s2 = flow(steps4(*S["f2"]), col) + "\n" + callout("小提醒：", S["warn"], "warn")

    sub32 = sub("3.2 %s（%s %s）" % (S["t32"], door, S["typezh"]),
                "<p>%s</p>" % S["r32intro"]
                + table(["詞", "意思（維基）", "經文例", "本站詩例", "證據 · 查證連結"], S["r32"])
                + callout(S["bound_h"], S["bound_t"], "warn"), block_tag="科型專屬 · " + door)
    s3 = tree(S["zh"], S["tree"]) + "\n" + table31(S["r31"]) + "\n" + sub32

    cards = "\n".join(
        hymn_card(c["zh"], c["en"], c["id"], c["rows"], c["ver"], extra_note=c["note"]) for c in S["cards"])
    obs = "<ol>" + "".join(
        '<li><strong>%s</strong>%s<span class="ev %s">%s</span></li>' % (a, b2, l, _LV[l]) for a, b2, l in S["obs"]) + "</ol>"
    s4 = (flow(steps4(*S.get("f4", S["f2"])), col) + "\n" + cards + "\n"
          + sub("4.1 " + S["t41"], table(["聖詩", "看點", "備註", "證據 · 查證連結"], S["r41"]))
          + "\n" + sub("4.2 三個觀察重點", obs))

    ytl = ('<a href="https://www.youtube.com/results?search_query=%s" target="_blank" rel="noopener">YouTube 搜尋：%s</a> %s '
           '<span class="pending">影片待補</span>' % (S["yt"], S["ytname"], OK))
    s5 = std_s5(S["l1"], S["l2"], S["l3"], _lnk(S["internal"]),
                [wiki_li(a, t, OK) for a, t in S["wiki"]], [ytl],
                ["本科講義（PDF／投影片） %s" % ev(3, "待製作"), "%s %s" % (S["card_name"], ev(3, "待製作"))],
                S["terms"], S["bounds"])
    a, g, b3, ct, cl, nxt = S["ex"]
    s6 = std_s6(steps4(*S["f6"]), a, g, b3, ct, cl, S["qa"], nxt + STD_NEXT_TAIL)
    pairs = S["pairs"]
    opts = [x[1] for x in pairs]
    return finish(p, s1, s2, s3, s4, s5, s6, pairs, opts)
