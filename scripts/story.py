"""
The story-mode panels of ankit.os / readme: the hero (breadcrumb bar, the
name, a typed role and a live `neofetch` window), the origin timeline, the
3D contribution city and the project vault.

Every animation follows the profile's rule: an element's own attributes are
its resting, fully-rendered state, so a renderer that never runs the
animation still shows a complete panel.
"""
import json
import math
import os

import profile as P
from design import (LIME, SIG2, BG0, BG1, BG2, INK, DIM, FAINT, CREAM, ROSE, MINT, VIOLET, PURPLE, INKK, RARITY,
                    SIG, OK, RAMP, shade, esc, rr, card, chip_row, page, section_header, uid, ev,
                    brut, sticker, window)
from icons import icon

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W = 1200
PAD = 46

TIERS = [(3000, "GRANDMASTER"), (1500, "ARCHITECT"), (700, "ENGINEER"),
         (250, "BUILDER"), (0, "INITIATE")]


def fmt(n):
    return "-" if n is None else format(int(n), ",")


def _read(rel):
    p = os.path.join(ROOT, rel)
    return open(p, encoding="utf-8").read().strip() if os.path.exists(p) else None


# ================================================================ hero
def _typing(s, x, y, roles, fs=21, col=None):
    """Roles type out, hold, delete, and hand over to the next. Resting state
    is the first role, fully typed."""
    col = col or INK
    n = len(roles)
    cw = fs * 0.602
    slot = 100.0 / n
    T = 3.2 * n
    css, out = [], []
    caret = [(0.0, 0.0)]
    for i, role in enumerate(roles):
        full = len(role) * cw
        a = i * slot
        b, c, d = a + slot * 0.38, a + slot * 0.80, a + slot * 0.96
        k = "ty%d" % i
        css.append("@keyframes %s{0%%,%.2f%%{width:0;opacity:1}%.2f%%,%.2f%%{width:%.1fpx}"
                   "%.2f%%,100%%{width:0}}" % (k, a, b, c, full, d))
        css.append("@keyframes %so{0%%,%.2f%%{opacity:0}%.2f%%,%.2f%%{opacity:1}%.2f%%,100%%{opacity:0}}"
                   % (k, max(a - 0.01, 0), a + 0.01, d, min(d + 0.01, 100)))
        css.append(".%s{animation:%s %.1fs linear infinite}.%so{animation:%so %.1fs steps(1) infinite}"
                   % (k, k, T, k, k, T))
        caret += [(a, 0.0), (b, full), (c, full), (d, 0.0)]
        cid = uid("tc")
        out.append(f'<clipPath id="{cid}"><rect class="{k}" x="{x}" y="{y - fs}" '
                   f'width="{full + 2 if i == 0 else 0:.1f}" height="{fs * 1.5}"/></clipPath>')
        # textLength pins the rendered width so the caret lands on the last
        # letter whichever monospace font the viewer's system substitutes
        out.append(f'<text class="mono {k}o" x="{x}" y="{y}" font-size="{fs}" font-weight="600" '
                   f'textLength="{full:.1f}" lengthAdjust="spacingAndGlyphs" '
                   f'fill="{col}" clip-path="url(#{cid})" opacity="{1 if i == 0 else 0}">{esc(role)}</text>')
    caret.append((100.0, 0.0))
    frames = "".join("%.2f%%{transform:translateX(%.1fpx)}" % (p, v) for p, v in caret)
    css.append("@keyframes tcar{%s}.tcar{animation:tcar %.1fs linear infinite}" % (frames, T))
    out.append(f'<rect class="tcar" x="{x + 3}" y="{y - fs * 0.82:.1f}" width="{fs * 0.5:.1f}" '
               f'height="{fs * 0.98:.1f}" fill="{SIG}" style="transform:translateX({len(roles[0]) * cw:.1f}px)">'
               f'<animate attributeName="opacity" values="1;1;0;0" keyTimes="0;.5;.5;1" dur="1s" '
               f'repeatCount="indefinite"/></rect>')
    return "\n  ".join(out), "\n    ".join(css)


def _neofetch(s, d, x, y, w, h):
    """The hero's right-hand window: `neofetch`, the terminal's own portrait.
    An amber block-letter logo beside live key/value system info drawn from
    the GitHub data, a colour strip, and a prompt waiting for the next
    command. Lines reveal in order; the resting state shows them all."""
    tc = int(d.get("total_contributions") or 0)
    langs = sorted((d.get("languages") or {}).items(), key=lambda kv: -kv[1]["size"])
    tot = sum(v["size"] for _, v in langs) or 1
    top_lang = "%s %d%%" % (langs[0][0], round(100 * langs[0][1]["size"] / tot)) if langs else "-"
    css = []
    wsvg, top = window(s, x, y, w, h, "ankit@readme: ~", right="&#9679; LIVE")
    out = [wsvg]
    py = top + 30
    out.append(f'<text class="mono" x="{x + 20}" y="{py}" font-size="12.6">'
               f'<tspan fill="{SIG}">&#10140;</tspan><tspan fill="{OK}"> ~</tspan>'
               f'<tspan fill="{INK}"> neofetch</tspan></text>')

    # block-letter logo: "AB" on a 5-row pixel grid
    glyph = ["0110 1110",
             "1001 1001",
             "1111 1110",
             "1001 1001",
             "1001 1110"]
    px = 15
    lx, ly = x + 24, py + 26
    cells = []
    for r, row in enumerate(glyph):
        for c, ch in enumerate(row):
            if ch == "1":
                cells.append(f'<rect x="{lx + c * px}" y="{ly + r * px}" width="{px - 2}" height="{px - 2}" rx="1.5"/>')
    css.append("@keyframes logo{0%,100%{opacity:1}50%{opacity:.78}}.logo{animation:logo 3.2s ease-in-out infinite}")
    out.append(f'<g class="logo" fill="{SIG}">{"".join(cells)}</g>')
    out.append(f'<text class="mono" x="{lx}" y="{ly + 5 * px + 26}" font-size="10" letter-spacing="2" '
               f'fill="{FAINT}">ankit.os</text>')

    ix = lx + 9 * px + 26
    rows = [("OS", "ankit.os · readme edition"),
            ("Host", "LPU · B.Tech CSE · 9.2 CGPA"),
            ("Kernel", "Java + DSA · 500+ solved"),
            ("Uptime", "%s years on GitHub" % d.get("years_active", "-")),
            ("Packages", "%s repos · %s★ · %s PRs" % (fmt(d.get("repos")), fmt(d.get("stars")), fmt(d.get("prs")))),
            ("Shell", "zsh · neovim · too much chai"),
            ("Top lang", top_lang),
            ("XP", "%s contributions" % fmt(tc)),
            ("Streak", "%s d now · best %s d" % (fmt(d.get("current")), fmt(d.get("longest")))),
            ("Status", "open to SWE / AI roles")]
    out.append(f'<text class="mono" x="{ix}" y="{py + 30}" font-size="13" font-weight="700">'
               f'<tspan fill="{SIG}">ankit</tspan><tspan fill="{DIM}">@</tspan><tspan fill="{SIG}">basu</tspan></text>'
               f'<rect x="{ix}" y="{py + 38}" width="104" height="1" fill="{FAINT}"/>')
    for k, (key, val) in enumerate(rows):
        yy = py + 60 + k * 22
        a = 2 + k * 5
        css.append("@keyframes nf%d{0%%,%d%%{opacity:0}%d%%,100%%{opacity:1}}.nf%d{animation:nf%d 14s linear infinite}"
                   % (k, a, a + 2, k, k))
        vcol = LIME if key == "Status" else INK
        out.append(f'<text class="mono nf{k}" x="{ix}" y="{yy}" font-size="12.6">'
                   f'<tspan fill="{SIG}" font-weight="700">{esc(key)}</tspan><tspan fill="{FAINT}">: </tspan>'
                   f'<tspan fill="{vcol}">{esc(val)}</tspan></text>')
    # the neofetch colour strip, in this machine's palette
    sy = py + 60 + len(rows) * 22 + 2
    strip = ["#1c1c1c", "#3a3a3a", FAINT, DIM, INK, RAMP[1], RAMP[2], SIG, SIG2, LIME]
    for k, c in enumerate(strip):
        out.append(f'<rect x="{ix + k * 22}" y="{sy}" width="20" height="12" fill="{c}"/>')
    # prompt
    qy = y + h - 22
    out.append(f'<text class="mono" x="{x + 20}" y="{qy}" font-size="12.6">'
               f'<tspan fill="{SIG}">&#10140;</tspan><tspan fill="{OK}"> ~</tspan>'
               f'<tspan fill="{INK}"> ./hire --ankit</tspan></text>'
               f'<rect class="cur" x="{x + 150}" y="{qy - 12}" width="8" height="15" fill="{SIG}"/>')
    return "".join(out), "\n    ".join(css)


def build_hero(d):
    """The landing screen: a path breadcrumb bar; on the left the name in
    white and amber outline, a typed role, the meta line and skill chips; on
    the right a live `neofetch` window."""
    s = "h"
    H = 580
    x0 = PAD
    tc = int(d.get("total_contributions") or 0)
    lvl = max(1, tc // 100)
    tier = next(t for c, t in TIERS if tc >= c)
    n_ch = len(P.CHAPTERS)

    css = ["@keyframes cur{0%,49%{opacity:1}50%,100%{opacity:0}}.cur{animation:cur 1.05s steps(1) infinite}"]
    body = []

    # -- breadcrumb bar: this screen is the README of the same machine
    body.append(f'<rect x="1" y="1" width="{W - 2}" height="44" rx="15" fill="{BG1}"/>'
                f'<rect x="0" y="45" width="{W}" height="1" fill="#ffffff" opacity="0.07"/>')
    body.append(f'<rect x="22" y="12" width="24" height="22" rx="5" fill="none" stroke="{SIG}" stroke-width="1.4"/>'
                f'<text class="mono" x="34" y="27.5" text-anchor="middle" font-size="10" font-weight="700" '
                f'fill="{SIG}">AB</text>'
                f'<text class="mono" x="58" y="28" font-size="12">'
                f'<tspan fill="{FAINT}">~/</tspan><tspan fill="{DIM}">ankit-basu</tspan>'
                f'<tspan fill="{FAINT}">/</tspan><tspan fill="{INK}" font-weight="600">README.md</tspan></text>'
                )
    body.append(f'<circle cx="{W - 236}" cy="23" r="3.5" fill="{LIME}" style="animation:breathe 1.6s ease-in-out infinite"/>'
                f'<text class="mono" x="{W - 226}" y="28" font-size="11" letter-spacing="1.2" fill="{LIME}" '
                f'font-weight="600">ONLINE</text>'
                f'<text class="mono" x="{W - 24}" y="28" text-anchor="end" font-size="11" fill="{SIG}">'
                f'LV {lvl} &#183; {tier}</text>')

    # -- kicker
    body.append(f'<g class="ev1"><text class="mono" x="{x0}" y="101" font-size="11" letter-spacing="2" fill="{DIM}">'
                f'<tspan fill="{SIG}">&#9672;</tspan> PROLOGUE \u00b7 A STORY IN {n_ch} CHAPTERS</text></g>')

    # -- the name: solid white ANKIT, amber outline BASU, a solid amber block
    body.append(f'<g class="ev1"><text class="disp" x="{x0 - 4}" y="214" font-size="100" fill="{INK}" '
                f'letter-spacing="2" textLength="452" lengthAdjust="spacingAndGlyphs">ANKIT</text></g>')
    body.append(f'<g class="ev2"><text class="disp" x="{x0 - 4}" y="316" font-size="100" fill="none" '
                f'stroke="{SIG}" stroke-width="2" letter-spacing="2" textLength="372" '
                f'lengthAdjust="spacingAndGlyphs">BASU</text>'
                f'<rect class="cur" x="{x0 + 386}" y="243" width="28" height="73" fill="{SIG}"/></g>')

    # -- typed role, meta line, chips
    ty, tcss = _typing(s, x0 + 36, 370, P.ROLES, fs=20, col=INK)
    css.append(tcss)
    body.append(f'<g class="ev3"><text class="mono" x="{x0}" y="370" font-size="20" font-weight="700" '
                f'fill="{SIG}">&gt;_</text>{ty}</g>')
    body.append(f'<text class="mono ev4" x="{x0}" y="408" font-size="12.6" fill="{DIM}">{esc(P.META)}</text>')
    chips, _ = chip_row(s, x0, 430, P.HERO_CHIPS, gap=8, fs=11, h=26)
    body.append(f'<g class="ev5">{chips}</g>')
    st, sw = sticker(x0, 484, P.STATUS, LIME, fs=9.6, h=26)
    body.append(f'<g class="ev6">{st}</g>')

    # -- neofetch window
    nx = 640
    nf, ncss = _neofetch(s, d, nx, 76, W - PAD - nx, 452)
    css.append(ncss)
    body.append(f'<g class="ev2">{nf}</g>')

    body.append(f'<text class="mono" x="{x0}" y="{H - 22}" font-size="10" letter-spacing="3" '
                f'fill="{FAINT}">SCROLL TO BEGIN &#8595;</text>')
    return page(s, W, H, "\n    ".join(css), "\n  ".join(body), None)


# ================================================================ origin timeline
def build_timeline():
    s = "o"
    H = 600
    body = [section_header(s, PAD, 62, "WORLD MAP", "From level 1 to now", CREAM)]
    xs = [140, 370, 600, 830, 1060]
    y1, y2 = 176, 382
    nodes = [(x, y1) for x in xs] + [(x, y2) for x in reversed(xs)]
    pid = "trail_" + s
    dpath = (f"M70 {y1}H{xs[-1]}C1170 {y1} 1170 {y2} {xs[-1]} {y2}H70")
    css = ("@keyframes trail{0%,8%{stroke-dashoffset:.86}100%{stroke-dashoffset:0}}"
           ".trail{animation:trail 3.4s cubic-bezier(.45,.05,.35,1)}"
           )
    body.append(f'<path d="{dpath}" fill="none" stroke="#ffffff" stroke-opacity="0.07" stroke-width="8" '
                f'stroke-linecap="round"/>')
    body.append(f'<path id="{pid}" class="trail" d="{dpath}" fill="none" stroke="url(#refr_{s})" '
                f'stroke-width="2.4" pathLength="1" stroke-dasharray="1 1" stroke-dashoffset="0"/>')
    body.append(f'<path d="{dpath}" fill="none" stroke="{CREAM}" stroke-opacity="0.35" stroke-width="1.4" '
                f'stroke-dasharray="2 9"/>')
    # the player, walking the story on loop
    body.append(f"""<g>
    <circle r="11" fill="{MINT}" fill-opacity="0.18"/>
    <rect x="-5.5" y="-5.5" width="11" height="11" rx="2" fill="{MINT}" stroke="{INKK}" stroke-width="1.6"
          transform="rotate(45)" filter="url(#glowS_{s})"/>
    <animateMotion dur="22s" repeatCount="indefinite" rotate="0" calcMode="linear">
      <mpath href="#{pid}" xlink:href="#{pid}"/>
    </animateMotion>
  </g>""")

    cw, ch = 218, 104
    for i, ((nx, ny), (when, title, l1, l2, col)) in enumerate(zip(nodes, P.TIMELINE)):
        last = i == len(P.TIMELINE) - 1
        cx = min(max(nx - cw / 2, PAD), W - PAD - cw)
        cy = ny + 26
        body.append(f'<g class="{ev(1 + i * 2)}">')
        body.append(f'<rect x="{nx - 0.5}" y="{ny + 10}" width="1" height="16" fill="{col}" opacity="0.5"/>')
        body.append(card(s, cx, cy, cw, ch, r=16, tint=col, tint_op=0.15, shadow=False))
        body.append(f'<text class="mono" x="{cx + 16}" y="{cy + 24}" font-size="9.8" letter-spacing="2" '
                    f'fill="{col}" font-weight="700">{when}</text>')
        body.append(f'<text class="sans" x="{cx + 16}" y="{cy + 47}" font-size="15" font-weight="700" '
                    f'fill="{INK}">{esc(title)}</text>')
        body.append(f'<text x="{cx + 16}" y="{cy + 68}" font-size="11" fill="{DIM}">{esc(l1)}</text>')
        body.append(f'<text x="{cx + 16}" y="{cy + 85}" font-size="11" fill="{DIM}">{esc(l2)}</text>')
        if last:
            body.append(f'<circle cx="{nx}" cy="{ny}" r="7" fill="none" stroke="{col}" stroke-width="1.6">'
                        f'<animate attributeName="r" values="7;22" dur="1.8s" repeatCount="indefinite"/>'
                        f'<animate attributeName="opacity" values=".9;0" dur="1.8s" repeatCount="indefinite"/></circle>')
            body.append(brut(nx - 9, ny - 9, 18, 18, col, ROSE, r=4, off=3, bw=2))
        else:
            body.append(f'<circle cx="{nx}" cy="{ny}" r="8" fill="{BG0}" stroke="{col}" stroke-width="2"/>'
                        f'<circle cx="{nx}" cy="{ny}" r="3.4" fill="{col}" filter="url(#glowS_{s})"/>')
        body.append("</g>")

    nx_, ny_ = nodes[len(P.TIMELINE) - 1]
    st, stw = sticker(nx_ - 30, ny_ - 58, "YOU ARE HERE ↓", MINT, ROSE, fs=10, h=24, rot=-3, off=3)
    body.append(f'<g class="ev20">{st}</g>')
    body.append(f'<text class="mono" x="{W // 2}" y="{H - 22}" text-anchor="middle" font-size="9.6" '
                f'letter-spacing="1.6" fill="{FAINT}">DATED FROM EACH REPOSITORY\'S FIRST COMMIT &#183; '
                f'THE CYAN DIAMOND IS ME, STILL WALKING</text>')
    blobs = [(240, 200, 250, CREAM, 0.2, "drift"), (700, 420, 250, ROSE, 0.18, "drift2"),
             (1040, 220, 230, MINT, 0.16, "drift3")]
    return page(s, W, H, css, "\n  ".join(body), blobs)


# ================================================================ 3D contribution city
def _shade(hexcol, k):
    h = hexcol.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    return "#%02x%02x%02x" % tuple(int(c * k) for c in (r, g, b))


def build_city(d):
    s = "y"
    H = 520
    body = [section_header(s, PAD, 62, "CITY VIEW", "The city my commits built", VIOLET)]
    cal = d.get("calendar") or []
    weeks = 52
    recent = cal[-weeks * 7:]
    # align to whole weeks so each column is one Sunday-to-Saturday week
    peak = max([n for _, n in recent] or [1]) or 1
    active = sorted(n for _, n in recent if n > 0)
    cuts = [active[int(len(active) * q)] for q in (0.25, 0.5, 0.75)] if active else [1, 2, 3]
    ramp = [None, PURPLE, ROSE, CREAM, MINT]

    ox, oy = 150, 214
    a = (13.6, 4.0)    # one week along the street
    b = (-10.2, 6.0)   # one day across it
    k = 0.8
    cells = []
    for idx, (day, n) in enumerate(recent):
        w, dd = idx // 7, idx % 7
        px = ox + w * a[0] + dd * b[0]
        py = oy + w * a[1] + dd * b[1]
        cells.append((py + a[1] * k + b[1] * k, w, dd, px, py, n, day))
    cells.sort()

    css = ("@keyframes beacon{0%{opacity:.9;transform:scale(.6)}100%{opacity:0;transform:scale(2.4)}}")
    busiest = max(recent, key=lambda t: t[1]) if recent else ("-", 0)
    beacon = None
    out = []
    for _, w, dd, px, py, n, day in cells:
        A = (a[0] * k, a[1] * k)
        B = (b[0] * k, b[1] * k)
        p0 = (px, py)
        p1 = (px + A[0], py + A[1])
        p2 = (px + A[0] + B[0], py + A[1] + B[1])
        p3 = (px + B[0], py + B[1])
        lvl = 0 if n == 0 else 1 + sum(1 for c in cuts if n > c)
        cls = ev(2 + w // 3)
        if lvl == 0:
            pts = " ".join("%.1f,%.1f" % p for p in (p0, p1, p2, p3))
            out.append(f'<polygon class="{cls}" points="{pts}" fill="#ffffff" fill-opacity="0.06"/>')
            continue
        h = 5 + 92 * math.sqrt(n / peak)
        col = ramp[lvl]
        up = lambda p: (p[0], p[1] - h)
        top = " ".join("%.1f,%.1f" % p for p in (up(p0), up(p1), up(p2), up(p3)))
        fa = " ".join("%.1f,%.1f" % p for p in (p3, p2, up(p2), up(p3)))
        fb = " ".join("%.1f,%.1f" % p for p in (p1, p2, up(p2), up(p1)))
        out.append(f'<g class="{cls}"><polygon points="{fa}" fill="{_shade(col, 0.55)}"/>'
                   f'<polygon points="{fb}" fill="{_shade(col, 0.38)}"/>'
                   f'<polygon points="{top}" fill="{col}" fill-opacity="0.95"/></g>')
        if day == busiest[0]:
            tc = ((p0[0] + p2[0]) / 2, (p0[1] + p2[1]) / 2 - h)
            beacon = tc
    body.append(f'<g stroke="{BG0}" stroke-width="0.4" stroke-opacity="0.5">' + "".join(out) + "</g>")
    if beacon:
        bx, by = beacon
        body.append(f'<circle cx="{bx:.1f}" cy="{by:.1f}" r="6" fill="none" stroke="{MINT}" stroke-width="1.6" '
                    f'style="animation:beacon 2s ease-out infinite;transform-origin:{bx:.1f}px {by:.1f}px"/>')
        body.append(f'<path d="M{bx:.1f} {by - 6:.1f}V{by - 34:.1f}" stroke="{MINT}" stroke-width="1" opacity="0.7"/>')
        lab, lw = sticker(bx - 60, by - 62, "PEAK %d" % busiest[1], MINT, VIOLET, fs=9.6, h=22, off=3)
        body.append(lab)

    # right column: numbers from the same calendar
    # the weekday that carries the most work - new information, rather than
    # repeating the streak numbers shown elsewhere
    import datetime as _dt
    wd = [0] * 7
    for day, n in recent:
        wd[_dt.date.fromisoformat(day).weekday()] += n
    busy_day = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"][wd.index(max(wd))] if any(wd) else "-"
    year = sum(n for _, n in recent)
    activedays = sum(1 for _, n in recent if n)
    rows = [("pulse", fmt(year), "CONTRIBUTIONS · 52 WEEKS", CREAM),
            ("clock", "%d%%" % round(100.0 * activedays / max(1, len(recent))), "DAYS WITH A COMMIT", ROSE),
            ("flame", fmt(d.get("current")), "CURRENT STREAK", MINT),
            ("pulse", busy_day, "BUSIEST WEEKDAY", VIOLET)]
    rx = 900
    for i, (ic, val, lab, col) in enumerate(rows):
        y = 112 + i * 92
        body.append(f'<g class="{ev(3 + i)}">')
        body.append(card(s, rx, y, W - PAD - rx, 78, r=16, tint=col, tint_op=0.15, sheen=True, sheen_delay=i))
        body.append(icon(ic, rx + 18, y + 16, 18, col, 1.7, 0.9))
        body.append(f'<text class="sans" x="{rx + 18}" y="{y + 63}" font-size="26" font-weight="800" '
                    f'fill="{INK}">{val}</text>')
        body.append(f'<text class="mono" x="{W - PAD - 16}" y="{y + 29}" text-anchor="end" font-size="8.6" '
                    f'letter-spacing="1.4" fill="{col}" font-weight="600">{lab}</text>')
        body.append("</g>")

    # legend
    lx, ly = PAD + 4, H - 34
    body.append(f'<text class="mono" x="{lx}" y="{ly + 9}" font-size="9" fill="{DIM}">QUIET</text>')
    for j, c in enumerate(ramp[1:]):
        body.append(brut(lx + 44 + j * 20, ly, 12, 12, c, INKK, r=2, off=2, bw=1.2))
    body.append(f'<text class="mono" x="{lx + 130}" y="{ly + 9}" font-size="9" fill="{DIM}">BUSY &#183; '
                f'ONE TOWER PER DAY, ONE STREET PER WEEK &#183; REBUILT DAILY</text>')

    blobs = [(300, 300, 260, VIOLET, 0.22, "drift"), (700, 220, 240, ROSE, 0.16, "drift2"),
             (1040, 260, 220, MINT, 0.16, "drift3")]
    return page(s, W, H, css, "\n  ".join(body), blobs)


# ================================================================ project vault
def _project_card(s, i, pr, x, y, w, h, stars, big):
    col = RARITY[pr["rarity"]]
    o = [f'<g class="{ev(1 + i)}">',
         card(s, x, y, w, h, r=20, tint=col, tint_op=0.18, sheen=True, sheen_delay=i * 0.9),
         f'<rect x="{x}" y="{y + 26}" width="3" height="{h - 52}" rx="1.5" fill="{col}" opacity="0.85" '
         f'filter="url(#glowS_{s})"/>']
    st, _ = sticker(x + 20, y + 18, pr["rarity"], col, INKK if col != VIOLET else CREAM,
                    fs=9, h=21, rot=-3, off=3)
    o.append(st)
    n = stars.get(pr["repo"] or "", 0)
    if n:
        o.append(f'<g>{icon("star", x + w - 66, y + 20, 15, CREAM, 1.8)}'
                 f'<text class="mono" x="{x + w - 22}" y="{y + 33}" text-anchor="end" font-size="12" '
                 f'font-weight="700" fill="{CREAM}">{n}</text></g>')
    isz = 34 if big else 28
    o.append(icon(pr["icon"], x + 22, y + 56, isz, col, 1.6, 0.95,
                  extra=f' style="animation:breathe 4s ease-in-out {i * 0.6}s infinite"'))
    tx = x + 22 + isz + 14
    o.append(f'<text class="sans" x="{tx}" y="{y + (80 if big else 74)}" font-size="{23 if big else 18}" '
             f'font-weight="800" fill="{INK}" letter-spacing="-0.4">{esc(pr["title"])}</text>')
    o.append(f'<text class="mono" x="{tx}" y="{y + (98 if big else 90)}" font-size="{10.2 if big else 8.2}" '
             f'letter-spacing="1.2" fill="{col}" fill-opacity="0.92">{esc(pr["sub"].upper())}</text>')
    lines = pr["body"] if big else pr.get("short", pr["body"])
    for li, line in enumerate(lines):
        o.append(f'<text x="{x + 24}" y="{y + (134 if big else 122) + li * (20 if big else 17.5)}" '
                 f'font-size="{12.6 if big else 11}" fill="{DIM}">{esc(line)}</text>')
    tech = pr["tech"] if big else pr["tech"][:3]
    row, _ = chip_row(s, x + 24, y + h - 44, tech, cols=[col], gap=6, fs=10 if big else 9.4, h=21)
    o.append(row)
    if pr.get("live"):
        # big cards have room beside the chips; small ones carry it in the
        # top corner, under the star count
        ly = y + h - 29 if big else y + (54 if n else 34)
        o.append(f'<text class="mono" x="{x + w - 22}" y="{ly}" text-anchor="end" font-size="9.6" '
                 f'fill="{MINT}" fill-opacity="0.9">&#9679; LIVE &#8599;</text>')
    o.append("</g>")
    return "\n  ".join(o)


SHORT = {
    "Hirehearsal": ["Ora, a voice-first AI interviewer,", "runs tech, project and HR rounds",
                    "and scores every answer honestly."],
    "BookMyCampus": ["Rooms, labs and kit with approvals,", "QR check-in and no-show release,",
                     "plus a make-up class finder."],
    "TimedInk": ["Sends land on time through restarts,", "a wiped Redis and rate limits.",
                 "73 hermetic tests prove it."],
    "PII-Redaction-Tool": ["Hybrid regex + NER engine swaps", "10 PII types for realistic fakes",
                           "in .docx, tables kept intact."],
}

SHORT_SUB = {
    "BookMyCampus": "Campus bookings",
    "TimedInk": "Email scheduler",
    "PII-Redaction-Tool": "Privacy engine",
}


def build_vault(d):
    s = "p"
    H = 800
    stars = {r["name"]: r["stars"] for r in d.get("top_repos", [])}
    body = [section_header(s, PAD, 62, "PROJECT VAULT", "Featured engineering systems", ROSE)]
    big = [(PAD, 112, 541, 252), (PAD + 541 + 26, 112, 541, 252)]
    tw = (W - 2 * PAD - 3 * 20) / 4.0
    small = [(PAD + j * (tw + 20), 388, tw, 232) for j in range(4)]
    for i, pr in enumerate(P.PROJECTS):
        pr = dict(pr, short=SHORT.get(pr["repo"], pr["body"]))
        if i >= 2:
            pr["sub"] = SHORT_SUB.get(pr["repo"], pr["sub"])
        x, y, w, h = (big + small)[i]
        body.append(_project_card(s, i, pr, x, y, w, h, stars, i < 2))

    # side quests: compact brutalist-tagged glass strip
    sy = 646
    body.append(f'<g class="ev8">{card(s, PAD, sy, W - 2 * PAD, 112, r=18, tint=VIOLET, tint_op=0.1)}')
    st, stw = sticker(PAD + 22, sy + 18, "SIDE QUESTS", VIOLET, CREAM, fs=10, h=24, off=3)
    body.append(st)
    body.append(f'<text class="mono" x="{PAD + 22 + stw + 16}" y="{sy + 35}" font-size="10" fill="{DIM}">'
                f'more chapters of the same story</text>')
    cols = [CREAM, ROSE, MINT, VIOLET]
    gw4 = (W - 2 * PAD - 44 - 3 * 10) / 4.0
    for j, (t, one, repo) in enumerate(P.SIDE_QUESTS):
        col = cols[j % 4]
        cx, cy = PAD + 22 + (j % 4) * (gw4 + 10), sy + 52 + (j // 4) * 30
        wdt = gw4
        body.append(f'<rect x="{cx}" y="{cy}" width="{wdt}" height="23" rx="11.5" fill="{col}" fill-opacity="0.07" '
                    f'stroke="{col}" stroke-opacity="0.35"/>'
                    f'<text x="{cx + 12}" y="{cy + 15.5}" font-size="9.8"><tspan fill="{col}" font-weight="700">'
                    f'{esc(t)}</tspan><tspan fill="{DIM}">  {esc(one)}</tspan></text>')
        cx += wdt + 10
    body.append("</g>")
    blobs = [(220, 220, 260, CREAM, 0.2, "drift"), (860, 200, 250, VIOLET, 0.22, "drift2"),
             (300, 520, 240, MINT, 0.16, "drift3"), (960, 560, 240, ROSE, 0.2, "drift")]
    return page(s, W, H, "", "\n  ".join(body), blobs)
