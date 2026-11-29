"""
Clickable buttons for the README.

GitHub keeps an <img> wrapped in a link clickable, so every link row in the
README is a small SVG button inside a link. They are drawn as terminal keys
from the same machine as the panels: mono uppercase labels, a transparent
background so they sit on light and dark themes alike.

  primary    amber face, black label - the one obvious way forward
  secondary  near-black face, hairline border, and a short beam of amber
             light travelling around it

The chevron nudges the way the button goes.

    python scripts/build.py   # writes btn/*.svg alongside the panels
"""
import zlib

import profile as P
from design import INK, DIM, FAINT, SIG, LIME, BG1, INKK, MONO, esc, svg_open
from icons import icon

H = 40          # button height
R = 7           # corner radius - squarer, like a key cap
FS = 12.5       # label size
LS = 1.4        # tracking on the uppercase labels


def _tw(label, fs=FS):
    """Width of a mono uppercase label; pinned with textLength."""
    return len(label) * (fs * 0.6 + LS) - LS


def _glyph(kind, x, y, col):
    """Thin stroke chevrons - the arrows are drawn, never emoji."""
    d = {"next": f"M{x} {y - 5}l5 5-5 5", "prev": f"M{x + 5} {y - 5}l-5 5 5 5",
         "up": f"M{x} {y + 3}l5-5 5 5", "out": f"M{x} {y + 5}l9-9M{x + 2} {y - 4}h7v7"}[kind]
    return (f'<path d="{d}" fill="none" stroke="{col}" stroke-width="1.8" '
            f'stroke-linecap="round" stroke-linejoin="round"/>')


def _perimeter(x, y, w, h, r):
    return (f"M{x + r} {y}H{x + w - r}A{r} {r} 0 0 1 {x + w} {y + r}V{y + h - r}"
            f"A{r} {r} 0 0 1 {x + w - r} {y + h}H{x + r}A{r} {r} 0 0 1 {x} {y + h - r}"
            f"V{y + r}A{r} {r} 0 0 1 {x + r} {y}Z")


def button(label, col=SIG, kind="next", style="secondary", lead_icon=None):
    label = label.upper()
    pad = 16
    lead = 26 if lead_icon else 0
    gw = 18 if kind else 0
    tw = _tw(label)
    w = int(pad + (gw if kind == "prev" else 0) + lead + tw + (gw if kind and kind != "prev" else 0) + pad)
    x, y = 1.5, 1.5
    cy = y + H / 2
    seed = zlib.crc32(label.encode()) % 1000 / 1000.0
    nud = {"next": "translateX(3px)", "prev": "translateX(-3px)", "up": "translateY(-2px)",
           "out": "translate(2px,-2px)"}.get(kind, "none")
    primary = style == "primary"
    face = SIG if primary else BG1
    ink = INKK if primary else INK
    gcol = INKK if primary else SIG
    css = ("text{font-family:%s}"
           ".nd{animation:nd 2.4s cubic-bezier(.45,0,.25,1) infinite}"
           "@keyframes nd{0%%,55%%,100%%{transform:none}75%%{transform:%s}}"
           "@keyframes beam{from{stroke-dashoffset:100}to{stroke-dashoffset:0}}"
           ".bm{animation:beam 4.5s linear %.2fs infinite}" % (MONO, nud, -seed * 4.5))
    per = _perimeter(x, y, w, H, R)
    parts = [svg_open(w + 3, H + 3), "<style>%s</style>" % css]
    if primary:
        parts.append(f'<path d="{per}" fill="{face}"/>')
    else:
        parts.append(f'<path d="{per}" fill="{face}" stroke="#ffffff" stroke-opacity="0.14" stroke-width="1"/>')
        parts.append(f'<path class="bm" d="{per}" fill="none" stroke="{SIG}" stroke-width="1.3" '
                     f'stroke-linecap="round" pathLength="100" stroke-dasharray="14 86" stroke-dashoffset="0"/>')
    tx = x + pad
    if kind == "prev":
        parts.append(f'<g class="nd">{_glyph("prev", tx, cy, gcol)}</g>')
        tx += gw
    if lead_icon:
        parts.append(icon(lead_icon, tx, cy - 9, 18, ink if primary else SIG, 1.8, 1))
        tx += lead
    parts.append(f'<text x="{tx:.1f}" y="{cy + FS * 0.36:.1f}" font-size="{FS}" font-weight="700" '
                 f'letter-spacing="{LS}" fill="{ink}" textLength="{tw:.1f}" lengthAdjust="spacing">{esc(label)}</text>')
    if kind and kind != "prev":
        parts.append(f'<g class="nd">{_glyph(kind, tx + tw + 9, cy, gcol)}</g>')
    parts.append("</svg>")
    return "\n".join(parts)


def chip(numeral, label):
    """Sector-select chip: the sector number in amber, a hairline divider,
    then the sector name."""
    label = label.upper()
    nw = 38
    tw = _tw(label)
    w = int(nw + 12 + tw + 16)
    x, y = 1.5, 1.5
    cy = y + H / 2
    per = _perimeter(x, y, w, H, R)
    css = "text{font-family:%s}" % MONO
    return "\n".join([
        svg_open(w + 3, H + 3), "<style>%s</style>" % css,
        f'<path d="{per}" fill="{BG1}" stroke="#ffffff" stroke-opacity="0.14" stroke-width="1"/>',
        f'<text x="{x + nw / 2 + 3:.1f}" y="{cy + 4.6:.1f}" text-anchor="middle" font-size="13" font-weight="700" '
        f'fill="{SIG}">{esc(numeral)}</text>',
        f'<rect x="{x + nw + 4}" y="{y + 11}" width="1" height="{H - 22}" fill="#ffffff" opacity="0.14"/>',
        f'<text x="{x + nw + 16}" y="{cy + FS * 0.36:.1f}" font-size="{FS}" font-weight="700" fill="{INK}" '
        f'letter-spacing="{LS}" textLength="{tw:.1f}" lengthAdjust="spacing">{esc(label)}</text>',
        "</svg>"])


# anchors and labels, in story order
STOPS = [("prologue", "Prologue", None),
         ("origin", "Origin", "01"), ("arsenal", "Arsenal", "02"),
         ("builds", "Builds", "03"), ("battle-log", "Battle log", "04"),
         ("trophies", "Trophies", "05"), ("quest", "Quest", "06"),
         ("epilogue", "Epilogue", None)]


def build_all(write):
    write("btn/start.svg", button("Press start", kind="next", style="primary"))
    write("btn/menu.svg", button("Menu", kind="up"))
    for anchor, label, num in STOPS:
        write("btn/prev-%s.svg" % anchor, button(label, kind="prev"))
        write("btn/next-%s.svg" % anchor, button(label, kind="next", style="primary"))
        if num:
            write("btn/ch-%s.svg" % anchor, chip(num, label))
    for key, label, sub, col in P.VOTE_OPTIONS:
        write("btn/vote-%s.svg" % key, button("Vote · " + label, kind="out"))
    for name, label, ic in [("github", "GitHub", "github"), ("linkedin", "LinkedIn", "linkedin"),
                            ("portfolio", "Portfolio", "code"), ("instagram", "Instagram", "instagram"),
                            ("email", "Email", "mail")]:
        write("btn/social-%s.svg" % name, button(label, kind="out", lead_icon=ic))
