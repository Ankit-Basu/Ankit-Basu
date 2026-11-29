"""
Design system for the profile README SVGs: "ankit.os / readme".

A sibling of the portfolio at ankitbasu.vercel.app rather than a copy: the
same dark terminal desktop - near-black surfaces, hairline borders, grey mono
metadata, wide display type, windows with traffic lights - but the README
leads with amber phosphor where the portfolio leads with lime. Lime appears
here only as the "live / online" marker, the one colour the two share.

Everything is authored to survive GitHub's rendering pipeline:
  - the SVG is loaded as <img>, so no JS, no <foreignObject>, no web fonts
    (the portfolio's Syne / Geist fall back to the closest system faces)
  - CSS @keyframes and SMIL animate fine
  - no blur / drop-shadow filters: in an animated <img> SVG the browser
    repaints the whole image every frame, filters included (see page())
"""
import re

# ---------------------------------------------------------------- palette
# The accent names are historical (the profile began in cream / rose / mint /
# violet) and are kept so the layout code reads the same. In ankit.os they
# collapse onto the portfolio's one-signal palette.
BG0 = "#0d1117"    # panel ground = GitHub's own dark page, so the README reads as
                   # one continuous surface with no seams between panels
BG1 = "#12171e"    # cards and windows: one step up, same cool hue
BG2 = "#171d25"    # raised surface
LINE = "#ffffff"   # hairlines are white at low opacity (--line / --line-2)
INK = "#ececec"    # primary text         - --text
DIM = "#8b8b8b"    # secondary text       - --muted
FAINT = "#5a5a5a"  # tertiary text        - --dim

SIG = "#ffb020"    # the README's signal: amber phosphor. The portfolio leads with
                   # lime; the README is its sibling screen, so it leads with amber
SIG2 = "#ff7a45"   # ember - the second data series
LIME = "#cdff3f"   # shared with the portfolio, kept only for live / online markers
OK = "#4ade80"     # healthy / done

CREAM = SIG        # primary accent: amber
ROSE = INK         # secondary accent: plain white
MINT = SIG         # tertiary accent: amber too - one signal, used everywhere
VIOLET = SIG       # quaternary accent: amber; ember is kept for rarity only
GOLD = SIG
PURPLE = SIG

RARITY = {
    "MYTHIC": SIG2,
    "LEGENDARY": SIG,
    "EPIC": INK,
    "RARE": DIM,
    "UNCOMMON": FAINT,
}

DISPLAY = "'Syne','Arial Black','Helvetica Neue',Arial,sans-serif"
MONO = "'Geist Mono','JetBrains Mono','SFMono-Regular',ui-monospace,Menlo,Consolas,monospace"
SANS = "'Geist',-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,Helvetica,sans-serif"

W = 1200  # canonical canvas width


# ---------------------------------------------------------------- helpers
def esc(s):
    return (str(s).replace("&", "&amp;").replace("<", "&lt;")
            .replace(">", "&gt;").replace('"', "&quot;"))


_uid = [0]


def uid(prefix="i"):
    _uid[0] += 1
    return prefix + str(_uid[0])


def rr(x, y, w, h, r):
    """Rounded-rect path."""
    return ("M%s,%s H%s A%s,%s 0 0 1 %s,%s V%s A%s,%s 0 0 1 %s,%s H%s "
            "A%s,%s 0 0 1 %s,%s V%s A%s,%s 0 0 1 %s,%s Z" % (
                x + r, y, x + w - r, r, r, x + w, y + r, y + h - r, r, r,
                x + w - r, y + h, x + r, r, r, x, y + h - r, y + r, r, r, x + r, y))


def top_edge(x, y, w, r):
    """Only the top arc of a rounded rect."""
    return ("M%s,%s A%s,%s 0 0 1 %s,%s H%s A%s,%s 0 0 1 %s,%s" % (
        x + 1, y + r, r, r, x + r, y + 1, x + w - r, r, r, x + w - 1, y + r))


def shade(hexcol, k):
    """Darken a colour by factor k (0..1) - used for isometric side faces."""
    h = hexcol.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    return "#%02x%02x%02x" % tuple(int(c * k) for c in (r, g, b))


def mix(a, b, t):
    """Blend colour a toward colour b by t (0..1)."""
    ha, hb = a.lstrip("#"), b.lstrip("#")
    ca = [int(ha[i:i + 2], 16) for i in (0, 2, 4)]
    cb = [int(hb[i:i + 2], 16) for i in (0, 2, 4)]
    return "#%02x%02x%02x" % tuple(int(x + (y - x) * t) for x, y in zip(ca, cb))


# The data-viz ramp: quiet grey up to full amber, so every chart reads as
# one warm family instead of a rainbow.
RAMP = [mix("#1c1c1c", SIG, t) for t in (0.18, 0.42, 0.7, 1.0)]


# ---------------------------------------------------------------- defs
def base_defs(scope):
    """Gradients and patterns every panel shares. `scope` keeps ids unique."""
    s = scope
    return """
  <defs>
    <linearGradient id="pane_S" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#ffffff" stop-opacity="0.035"/>
      <stop offset="100%" stop-color="#ffffff" stop-opacity="0.01"/>
    </linearGradient>
    <linearGradient id="spec_S" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#ffffff" stop-opacity="0"/>
      <stop offset="30%" stop-color="#ffffff" stop-opacity="0.22"/>
      <stop offset="70%" stop-color="#ffffff" stop-opacity="0.12"/>
      <stop offset="100%" stop-color="#ffffff" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="sheen_S" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#ffffff" stop-opacity="0"/>
      <stop offset="50%" stop-color="#ffffff" stop-opacity="0.06"/>
      <stop offset="100%" stop-color="#ffffff" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="refr_S" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="LIME_" stop-opacity="0"/>
      <stop offset="50%" stop-color="LIME_" stop-opacity="0.7"/>
      <stop offset="100%" stop-color="LIME_" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="rim_S" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#ffffff" stop-opacity="0.16"/>
      <stop offset="100%" stop-color="#ffffff" stop-opacity="0.06"/>
    </linearGradient>
    <pattern id="grid_S" width="24" height="24" patternUnits="userSpaceOnUse">
      <circle cx="12" cy="12" r="0.8" fill="#ffffff" fill-opacity="0.045"/>
    </pattern>
  </defs>""".replace("_S", "_" + s).replace("LIME_", SIG)


BASE_CSS = """
    .mono { font-family:MONO_; }
    .sans { font-family:SANS_; }
    .disp { font-family:DISP_; font-weight:800; }
    text { font-family:SANS_; }
    @media (prefers-color-scheme: dark) { .ground { fill-opacity:0; } }
    @keyframes breathe{ 0%,100%{opacity:.35} 50%{opacity:1} }
    @keyframes blink  { 0%,49%{opacity:1} 50%,100%{opacity:0} }
    @keyframes sweep  { 0%{transform:translateX(-115%)} 62%,100%{transform:translateX(115%)} }
    @keyframes rise   { 0%{transform:translateY(0);opacity:0} 12%{opacity:.6} 86%{opacity:.6} 100%{transform:translateY(-160px);opacity:0} }
    @keyframes spin   { from{transform:rotate(0)} to{transform:rotate(360deg)} }
    @keyframes spinR  { from{transform:rotate(360deg)} to{transform:rotate(0)} }
    @keyframes drift  { 0%,100%{transform:none} 50%{transform:none} }
    @keyframes drift2 { 0%,100%{transform:none} 50%{transform:none} }
    @keyframes drift3 { 0%,100%{transform:none} 50%{transform:none} }
""".replace("MONO_", MONO).replace("SANS_", SANS).replace("DISP_", DISPLAY)


# --- staggered entrances -------------------------------------------------
# The stagger is baked into the keyframe percentages rather than expressed as
# animation-delay + fill-mode:both, so an element's own attributes are always
# its final state: a renderer that never runs the animation still shows a
# complete panel. Entrances start half-lit for the same reason.
EV_N = 26
EV_DUR = 1.6
EV_STEP = 0.1


def _stagger_css():
    out = []
    for i in range(EV_N):
        hold = min(72.0, (i * EV_STEP) / EV_DUR * 100.0)
        out.append("@keyframes ev%d{0%%,%.1f%%{opacity:.5;transform:translateY(12px)}"
                   "100%%{opacity:1;transform:translateY(0)}}" % (i, hold))
        out.append(".ev%d{animation:ev%d %.2fs cubic-bezier(.16,1,.3,1);}" % (i, i, EV_DUR))
    return "\n    ".join(out)


BASE_CSS += "    " + _stagger_css() + "\n"


def ev(i):
    """Class attribute for the i-th staggered entrance."""
    return "ev%d" % min(int(i), EV_N - 1)


def lighten(hexcol, amt=0.42):
    """Pull a colour toward white."""
    h = hexcol.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    try:
        r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    except ValueError:
        return hexcol
    r, g, b = (int(c + (255 - c) * amt) for c in (r, g, b))
    return "#%02x%02x%02x" % (r, g, b)


# ---------------------------------------------------------------- pieces
def frame(scope, w, h, blobs=None, grid=True, vignette=True):
    """The panel ground. GitHub's dark themes don't share one background
    (default #0d1117, high contrast #010409, ...), so no single fill can be
    seamless on all of them. Instead the ground turns transparent under a dark
    colour scheme and the visitor's own page shows through - no edge, on any
    dark theme. Under a light scheme it stays a solid dark card with rounded
    corners, because the light text needs it. grid / blobs / vignette are
    accepted and ignored."""
    return '<rect class="ground" width="%s" height="%s" rx="16" fill="%s"/>' % (w, h, BG0)


def grain(scope, w, h):
    return ""


def card(scope, x, y, w, h, r=12, tint=None, tint_op=0.16, shadow=True,
         sheen=False, sheen_delay=0, cls="", style=""):
    """A flat panel card, like the portfolio's metric tiles: #0b0b0b, a white
    hairline, a soft highlight on the top edge. `tint`, when given, only adds
    a hairline of that colour along the top - colour stays a signal, never a
    wash. shadow / sheen are accepted for older call sites."""
    s = scope
    r = min(r, 14)
    attrs = (' class="%s"' % cls if cls else "") + (' style="%s"' % style if style else "")
    g = ["<g%s>" % attrs]
    g.append('<path d="%s" fill="%s" stroke="#ffffff" stroke-opacity="0.08" stroke-width="1"/>'
             % (rr(x, y, w, h, r), BG1))
    g.append('<path d="%s" fill="url(#pane_%s)"/>' % (rr(x, y, w, h, r), s))
    g.append('<path d="%s" fill="none" stroke="url(#spec_%s)" stroke-width="1"/>'
             % (top_edge(x, y, w, r), s))
    if tint and tint not in (INK, DIM, FAINT):
        g.append('<rect x="%.1f" y="%.1f" width="%.1f" height="1.4" rx="0.7" fill="%s" opacity="%.2f"/>'
                 % (x + r, y + 0.2, min(64, w - 2 * r), tint, min(1.0, 0.35 + tint_op * 2)))
    g.append("</g>")
    return "\n  ".join(g)


def window(scope, x, y, w, h, title, right=None, body_fill=None):
    """A desktop window from ankit.os: traffic lights, a mono title, a
    hairline under the bar. Returns (svg, content_top_y)."""
    bar = 30
    out = ['<g>',
           '<path d="%s" fill="%s" stroke="#ffffff" stroke-opacity="0.1"/>' % (rr(x, y, w, h, 10), body_fill or BG1),
           '<rect x="%s" y="%s" width="%s" height="1" fill="#ffffff" opacity="0.08"/>' % (x, y + bar, w)]
    for k, c in enumerate(["#ff5f57", "#febc2e", "#28c840"]):
        out.append('<circle cx="%s" cy="%s" r="4.6" fill="%s" opacity="0.9"/>' % (x + 18 + k * 15, y + bar / 2, c))
    out.append('<text class="mono" x="%s" y="%s" text-anchor="middle" font-size="10.5" fill="%s">%s</text>'
               % (x + w / 2, y + bar / 2 + 4, DIM, esc(title)))
    if right:
        out.append('<text class="mono" x="%s" y="%s" text-anchor="end" font-size="10" fill="%s">%s</text>'
                   % (x + w - 14, y + bar / 2 + 4, LIME, right))
    out.append('</g>')
    return "".join(out), y + bar


def chip(scope, x, y, label, col=None, pad=11, fs=11.5, h=23, mono=True):
    """Small hairline token. Returns (svg, width)."""
    col = col or DIM
    fs = bump(fs)
    tw = len(label) * (fs * 0.62 + 0.4)
    w = int(tw + pad * 2)
    cls = "mono" if mono else "sans"
    sv = ('<g><rect x="%s" y="%s" width="%s" height="%s" rx="5" fill="#ffffff" '
          'fill-opacity="0.03" stroke="#ffffff" stroke-opacity="0.12" stroke-width="1"/>'
          '<text class="%s" x="%.0f" y="%.0f" text-anchor="middle" font-size="%s" fill="%s" '
          'letter-spacing="0.4" textLength="%.1f" lengthAdjust="spacing">%s</text></g>'
          % (x, y, w, h, cls, x + w / 2.0, y + h / 2.0 + fs * 0.36, fs,
             col if col in (SIG, SIG2, OK) else INK, tw, esc(label)))
    return sv, w


def chip_row(scope, x, y, labels, cols=None, gap=7, **kw):
    out, cx = [], x
    for i, l in enumerate(labels):
        c = cols[i % len(cols)] if cols else None
        sv, w = chip(scope, cx, y, l, c, **kw)
        out.append(sv)
        cx += w + gap
    return "\n  ".join(out), cx - x - gap


def xpbar(scope, x, y, w, pct, col, h=7, delay=0.0, dur=1.6, track=0.08):
    """Progress bar that grows in from a visible stub (never from zero, and
    staggered by duration rather than delay - see the stagger note)."""
    fill = w * pct / 100.0
    start = min(max(fill * 0.18, h), fill)
    total = dur + delay
    k = uid("xp")
    return ("""<g>
    <rect x="%s" y="%s" width="%s" height="%s" rx="%s" fill="#ffffff" fill-opacity="%s"/>
    <style>@keyframes %s{from{width:%.1fpx}to{width:%.1fpx}}
    .%s{animation:%s %.2fs cubic-bezier(.16,1,.3,1);}</style>
    <rect class="%s" x="%s" y="%s" width="%.1f" height="%s" rx="%s" fill="%s"/>
  </g>""" % (x, y, w, h, h / 2.0, track,
             k, start, fill, k, k, total,
             k, x, y, fill, h, h / 2.0, col))


def ring(scope, cx, cy, r, pct, col, sw=6, delay=0.0, dur=1.8, track=0.08):
    """Circular progress ring, sweeping in from a short visible arc."""
    c = 2 * 3.14159265 * r
    end = c * (1 - pct / 100.0)
    start = c * (1 - pct * 0.18 / 100.0)
    total = dur + delay
    k = uid("rg")
    return ("""<g>
    <circle cx="%s" cy="%s" r="%s" fill="none" stroke="#ffffff" stroke-opacity="%s" stroke-width="%s"/>
    <style>@keyframes %s{from{stroke-dashoffset:%.1f}to{stroke-dashoffset:%.1f}}
    .%s{animation:%s %.2fs cubic-bezier(.16,1,.3,1);}</style>
    <circle class="%s" cx="%s" cy="%s" r="%s" fill="none" stroke="%s" stroke-width="%s"
            stroke-linecap="round" stroke-dasharray="%.1f" stroke-dashoffset="%.1f"
            transform="rotate(-90 %s %s)"/>
  </g>""" % (cx, cy, r, track, sw,
             k, start, end, k, k, total,
             k, cx, cy, r, col, sw, c, end, cx, cy))


def section_header(scope, x, y, kicker, title, col=SIG):
    """The portfolio's section kicker - a lime diamond and a mono label -
    over a bold title. Always lime: in ankit.os the kicker is the signal."""
    return ("""<g class="ev0">
    <text class="mono" x="%s" y="%s" font-size="11.5" fill="%s">&#9672;</text>
    <text class="mono" x="%s" y="%s" font-size="11.5" letter-spacing="2.6" fill="%s"
          font-weight="600">%s</text>
    <text x="%s" y="%s" font-size="26" font-weight="700" fill="%s" letter-spacing="-0.5">%s</text>
  </g>""" % (x, y - 1, SIG, x + 20, y - 1, SIG, esc(kicker.replace(" ", "_")), x, y + 29, INK, esc(title)))


def particles(scope, w, h, n=16, col=SIG, seed=7):
    """A few slow motes; kept very faint."""
    import random
    rnd = random.Random(seed)
    out = []
    for i in range(n):
        x = rnd.uniform(30, w - 30)
        y = rnd.uniform(h * 0.35, h - 12)
        r = rnd.uniform(0.8, 1.6)
        d = rnd.uniform(10, 18)
        dl = rnd.uniform(0, 12)
        out.append('<circle cx="%.0f" cy="%.0f" r="%.1f" fill="%s" opacity="0.18" '
                   'style="animation:rise %.1fs linear %.1fs infinite"/>' % (x, y, r, SIG, d, dl))
    return "\n  ".join(out)


def svg_open(w, h):
    # xlink is declared because <image href> is SVG2; older renderers still
    # want xlink:href, and the embedded avatar has to resolve in both.
    return ('<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
            'viewBox="0 0 %s %s" width="%s" height="%s" role="img">' % (w, h, w, h))


def bump(fs):
    """Readable size for a label drawn on the 1200-wide canvas.

    GitHub shows these panels at roughly 846px on a 1440px screen (70.5%).
    Small text gets the biggest lift, headings barely move, and nothing goes
    below MIN_FS (~9px on screen)."""
    fs = float(fs)
    if fs <= 10.5:
        out = fs * 1.2
    elif fs <= 12.5:
        out = fs * 1.1
    elif fs <= 16:
        out = fs * 1.05
    else:
        out = fs
    return round(max(out, MIN_FS), 1)


MIN_FS = 12.6
_TAG = re.compile(r"<(?:text|tspan|g)\b[^>]*>")
_FS = re.compile(r'font-size="([0-9.]+)"')
_LS = re.compile(r'letter-spacing="([0-9.]+)"')


def _scale_fonts(body):
    """Apply bump() to every font-size in the panel. Text pinned with
    textLength is skipped: its width is exact on purpose (typed lines,
    ticker loops, tags that size themselves). Labels lifted to the floor get
    tighter tracking so they grow in height more than in width."""
    def fix(m):
        tag = m.group(0)
        if "textLength=" in tag:
            return tag
        fm = _FS.search(tag)
        if not fm:
            return tag
        old = float(fm.group(1))
        new = bump(old)
        tag = tag[:fm.start()] + 'font-size="%s"' % new + tag[fm.end():]
        if new > old * 1.25:
            tag = _LS.sub(lambda l: 'letter-spacing="%.1f"' % min(float(l.group(1)) * 0.5, 1.2), tag)
        return tag
    return _TAG.sub(fix, body)


_FILTER_ATTR = re.compile(r'\s+filter="url\(#(?:glow|glowS|drop|dropS|soft|blob|grain)_[A-Za-z0-9]+\)"')


def page(scope, w, h, css, body, blobs=None, grid=True, use_grain=False,
         use_particles=0, pcol=SIG):
    """Assemble a panel. Every blur / drop-shadow filter reference is
    stripped: in an animated <img> SVG they would be re-run every frame."""
    body = _FILTER_ATTR.sub("", body)
    body = _scale_fonts(body)
    parts = [svg_open(w, h), base_defs(scope),
             "<style>" + BASE_CSS + css + "</style>",
             frame(scope, w, h, blobs, grid)]
    if use_particles:
        parts.append(particles(scope, w, h, min(use_particles, 8), pcol))
    parts.append(body)
    parts.append("</svg>")
    return "\n".join(parts)


# ---------------------------------------------------------------- signal blocks
INKK = "#050505"   # text drawn on top of a lime block


def brut(x, y, w, h, fill, shadow=None, r=10, off=6, bw=2.6, cls="", style=""):
    """A flat solid block - the portfolio's lime pill / rank block. The old
    neo-brutalist parameters (shadow, off, bw) are accepted and ignored."""
    attrs = (' class="%s"' % cls if cls else "") + (' style="%s"' % style if style else "")
    return ('<g%s><rect x="%s" y="%s" width="%s" height="%s" rx="%s" fill="%s"/></g>'
            % (attrs, x, y, w, h, min(r, 6), fill))


def sticker(x, y, label, fill=SIG, shadow=None, fs=11, h=26, rot=0, off=4, solid=False):
    """A tag in the portfolio's two styles. solid: a lime pill with black mono
    text (its CH.01 tag). Otherwise a hairline badge in the accent colour (its
    UID badge). Returns (svg, width); rot / shadow / off are ignored."""
    fs = bump(min(fs, 10.5))
    tw = len(label) * (fs * 0.6 + 1.2) - 1.2
    w = int(tw + 22)
    col = fill if fill not in (INK, DIM, FAINT) else SIG
    if solid:
        box = ('<rect x="%s" y="%s" width="%s" height="%s" rx="4" fill="%s"/>' % (x, y, w, h, col))
        tcol = INKK
    else:
        box = ('<rect x="%s" y="%s" width="%s" height="%s" rx="4" fill="%s" fill-opacity="0.08" '
               'stroke="%s" stroke-opacity="0.55" stroke-width="1"/>' % (x, y, w, h, col, col))
        tcol = col
    sv = ('<g>%s<text class="mono" x="%.1f" y="%.1f" font-size="%s" font-weight="700" letter-spacing="1.2" '
          'fill="%s" textLength="%.1f" lengthAdjust="spacing">%s</text></g>'
          % (box, x + 11, y + h / 2 + fs * 0.36, fs, tcol, tw, esc(label)))
    return sv, w


def transmission(scope, y, w, label, left="NOW READING", right="", step=None):
    """The chapter-break strip: a hairline band with a live dot and a mono
    status on the left, the chapter title in amber display type in the centre,
    and on the right a segmented scan meter showing how far into the story
    the reader is (step = (index, total)). The portfolio's equivalent uses
    signal bars; this one measures progress instead. Returns svg."""
    out = ['<g class="ev0">',
           '<rect x="24" y="%s" width="%s" height="44" rx="8" fill="#ffffff" fill-opacity="0.02" '
           'stroke="#ffffff" stroke-opacity="0.07"/>' % (y, w - 48),
           '<circle cx="46" cy="%s" r="3.5" fill="%s" style="animation:breathe 1.6s ease-in-out infinite"/>' % (y + 22, LIME),
           '<text class="mono" x="60" y="%s" font-size="10" letter-spacing="2" fill="%s">%s</text>' % (y + 26, DIM, esc(left)),
           '<text class="disp" x="%s" y="%s" text-anchor="middle" font-size="16" letter-spacing="1" fill="%s">%s</text>'
           % (w / 2, y + 28, SIG, esc(label))]
    meter_w = 0
    if step:
        i, n = step
        sw_, gap = 18, 4
        meter_w = n * (sw_ + gap)
        x0 = w - 44 - meter_w
        for k in range(n):
            on = k <= i
            anim = ' style="animation:breathe 1.4s ease-in-out infinite"' if k == i else ""
            out.append('<rect x="%s" y="%s" width="%s" height="6" rx="1.5" fill="%s" fill-opacity="%s"%s/>'
                       % (x0 + k * (sw_ + gap), y + 19, sw_, SIG if on else "#ffffff", 1 if on else 0.1, anim))
    if right:
        out.append('<text class="mono" x="%s" y="%s" text-anchor="end" font-size="10" letter-spacing="2" fill="%s">%s</text>'
                   % (w - 56 - meter_w, y + 26, DIM, esc(right)))
    out.append('</g>')
    return "".join(out)
