"""
Drawing kit for the city: palette, lettering, the LED board, BYTE and the page frame.

GitHub shows each picture through <img>, so an SVG here can't load a font or run
a script. Lettering is therefore stored as outlines in lettering.json, one entry
per phrase. New phrases are traced from the fonts below the first time they are
drawn, so add wording on a machine that has them; the daily job only reads the
file. Numbers that change every day use the LED board, which is drawn in code.
"""
import json
import os
from html import escape

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS = os.path.join(ROOT, "assets")
LETTERING = os.path.join(os.path.dirname(os.path.abspath(__file__)), "lettering.json")

NIGHT, TOMATO, MARIGOLD = "#14285A", "#F2502B", "#FFBE2E"
TEAL, PINK, CREAM = "#0B9A8D", "#FFB3C1", "#FFF3DF"
DEEP = "#0C1A40"   # the sky after dark
SKIN, HAIR = "#B9744A", "#2A1710"

# d: titles, b: everything else
FONTS = {"d": "GILLUBCD.TTF", "b": "GILB____.TTF"}


def mix(a, b, t):
    """Colour t of the way from a to b."""
    pa, pb = (tuple(int(c[i:i + 2], 16) for i in (1, 3, 5)) for c in (a, b))
    return "#%02X%02X%02X" % tuple(round(x + (y - x) * t) for x, y in zip(pa, pb))


def n(v):
    """Shortest text for a coordinate."""
    return ("%.1f" % v).rstrip("0").rstrip(".") or "0"


# ------------------------------------------------------------ lettering
_baked = json.load(open(LETTERING, encoding="utf-8")) if os.path.exists(LETTERING) else {}
_used, _fonts = set(), {}


def _trace(face, phrase):
    """Outline a phrase at 1000 units per em. Returns [width, path]."""
    path = os.path.join("C:/Windows/Fonts", FONTS[face])
    if not os.path.exists(path):
        raise SystemExit("No lettering for %r. Run scripts/build.py on a computer with %s, "
                         "then commit scripts/lettering.json." % (phrase, FONTS[face]))
    from fontTools.pens.svgPathPen import SVGPathPen
    from fontTools.pens.transformPen import TransformPen
    from fontTools.ttLib import TTFont
    if face not in _fonts:
        f = TTFont(path)
        kern = {}
        for t in f["kern"].kernTables if "kern" in f else []:
            kern.update(getattr(t, "kernTable", {}))
        _fonts[face] = (f.getGlyphSet(), f.getBestCmap(), 1000 / f["head"].unitsPerEm, kern)
    glyphs, cmap, k, kern = _fonts[face]
    pen, x, prev = SVGPathPen(glyphs, ntos=lambda v: str(round(v))), 0, None
    for ch in phrase:
        if ord(ch) not in cmap:
            raise SystemExit("%s has no %r (in %r)" % (FONTS[face], ch, phrase))
        g = cmap[ord(ch)]
        if "space" not in (prev, g):  # the font pulls letters over word spaces
            x += kern.get((prev, g), 0) * k
        glyphs[g].draw(TransformPen(pen, (k, 0, 0, -k, x, 0)))
        x += glyphs[g].width * k
        prev = g
    return [round(x), pen.getCommands()]


def lettering(face, phrase):
    key = face + ":" + phrase
    _used.add(key)
    if key not in _baked:
        _baked[key] = _trace(face, phrase)
    return _baked[key]


def save_lettering():
    """Keep only phrases that are still drawn, so old wording doesn't pile up."""
    with open(LETTERING, "w", encoding="utf-8", newline="\n") as f:
        json.dump({k: _baked[k] for k in sorted(_used)}, f, indent=0, ensure_ascii=False)


def number(value, x, y, size, fill, face="d", anchor="l"):
    """A live number, set digit by digit so any value works without new lettering."""
    s = format(int(value), ",")
    x -= {"l": 0, "m": 0.5, "r": 1}[anchor] * number_width(value, size, face)
    out = ""
    for ch in s:
        out += text(ch, x, y, size, fill, face)
        x += measure(ch, size, face)
    return out


def number_width(value, size, face="d"):
    return sum(measure(ch, size, face) for ch in format(int(value), ","))


def measure(phrase, size, face="b"):
    return lettering(face, phrase)[0] * size / 1000


def text(phrase, x, y, size, fill, face="b", anchor="l", fit=None):
    """One line of lettering on baseline y. `fit` shrinks it to a maximum width."""
    w, d = lettering(face, phrase)
    if fit and w * size / 1000 > fit:
        size = fit * 1000 / w
    x -= {"l": 0, "m": 0.5, "r": 1}[anchor] * w * size / 1000
    return ('<path transform="translate(%s %s) scale(%.4f)" fill="%s" d="%s"/>'
            % (n(x), n(y), size / 1000, fill, d))


def lines(rows, x, y, size, fill, lead=1.25, **kw):
    return "".join(text(r, x, y + i * size * lead, size, fill, **kw) for i, r in enumerate(rows))


# ------------------------------------------------------------ shapes
def rect(x, y, w, h, fill, r=0, extra=""):
    return '<rect x="%s" y="%s" width="%s" height="%s"%s fill="%s"%s/>' % (
        n(x), n(y), n(w), n(h), ' rx="%s"' % n(r) if r else "", fill, " " + extra if extra else "")


def circle(x, y, r, fill, extra=""):
    return '<circle cx="%s" cy="%s" r="%s" fill="%s"%s/>' % (
        n(x), n(y), n(r), fill, " " + extra if extra else "")


def poly(pts, fill, extra=""):
    return '<path d="M%sZ" fill="%s"%s/>' % (
        "L".join("%s %s" % (n(x), n(y)) for x, y in pts), fill, " " + extra if extra else "")


def line(d, stroke, width, extra=""):
    return ('<path d="%s" fill="none" stroke="%s" stroke-width="%s" stroke-linecap="round" '
            'stroke-linejoin="round"%s/>' % (d, stroke, n(width), " " + extra if extra else ""))


def group(body, move=None, cls=None, extra=""):
    """`move` is (x, y) or (x, y, scale). Animated classes go on an inner group,
    because a CSS transform would replace the placement."""
    inner = '<g class="%s"%s>%s</g>' % (cls, " " + extra if extra else "", body) if cls else body
    if not move:
        return inner
    s = " scale(%s)" % move[2] if len(move) > 2 else ""
    return '<g transform="translate(%s %s)%s">%s</g>' % (n(move[0]), n(move[1]), s, inner)


def drive(vehicle, x, y, cls, width, lap, seconds):
    """Starts at x, leaves on the right and comes back on the left. With motion off it waits at x."""
    css = (".%s{animation:%s %ss linear -%ss infinite}@keyframes %s{from{transform:translateX(%spx)}to{transform:translateX(%spx)}}"
           % (cls, cls, seconds, n((lap - width + x) * seconds / lap), cls, n(width - lap - x), n(width - x)))
    return group(vehicle, (x, y), cls), css


def squares(cells, px, fill, x=0, y=0, gap=0, extra=""):
    """Many equal squares as one path. cells are (col, row)."""
    s = n(px - gap)
    return '<path fill="%s"%s d="%s"/>' % (fill, " " + extra if extra else "", "".join(
        "M%s %sh%sv%sh-%sz" % (n(x + c * px), n(y + r * px), s, s, s) for c, r in cells))


# ------------------------------------------------------------ LED board
_LED = {
    "0": "01110 10001 10011 10101 11001 10001 01110", "1": "00100 01100 00100 00100 00100 00100 01110",
    "2": "01110 10001 00001 00110 01000 10000 11111", "3": "01110 10001 00001 00110 00001 10001 01110",
    "4": "00010 00110 01010 10010 11111 00010 00010", "5": "11111 10000 11110 00001 00001 10001 01110",
    "6": "01110 10000 10000 11110 10001 10001 01110", "7": "11111 00001 00010 00100 01000 01000 01000",
    "8": "01110 10001 10001 01110 10001 10001 01110", "9": "01110 10001 10001 01111 00001 00001 01110",
    ",": "00 00 00 00 01 01 10", "+": "00000 00100 00100 11111 00100 00100 00000",
    ".": "0 0 0 0 0 0 1", " ": "00 00 00 00 00 00 00",
}


def led_width(value, px):
    return (sum(len(_LED[c].split()[0]) + 1 for c in value) - 1) * px


def led(value, x, y, px, fill, anchor="l"):
    """A number in lit squares, top left at (x, y), seven squares tall."""
    x -= {"l": 0, "m": 0.5, "r": 1}[anchor] * led_width(value, px)
    cells, col = [], 0
    for ch in value:
        rows = _LED[ch].split()
        cells += [(col + c, r) for r, row in enumerate(rows) for c, v in enumerate(row) if v == "1"]
        col += len(rows[0]) + 1
    return squares(cells, px, fill, x, y, gap=px * 0.14)


# ------------------------------------------------------------ BYTE
_BYTE = """
.......AA.......
.......KK.......
....KKKKKKKK....
...KBBBBBBBBK...
..KBSSSSSSSSBK..
..KBSSSSSSSSBK..
KKKBSSSSSSSSBKKK
KBKBSSSSSSSSBKBK
KKKBSSSSSSSSBKKK
..KBSSSSSSSSBK..
...KBBBBBBBBK...
....KKKKKKKK....
...KBBKBBKBBK...
..KBBBBBBBBBBK..
...KLK....KLK...""".split()
_OPEN = [(5, 5), (6, 5), (5, 6), (6, 6), (9, 5), (10, 5), (9, 6), (10, 6)]
_EYES = {"happy": _OPEN, "awake": _OPEN, "asleep": [(5, 6), (6, 6), (9, 6), (10, 6)],
         "fierce": [(5, 5), (5, 6), (6, 6), (10, 5), (9, 6), (10, 6)]}
_MOUTH = {"happy": [(5, 8), (6, 9), (7, 9), (8, 9), (9, 9), (10, 8)], "awake": [(6, 8), (7, 8), (8, 8), (9, 8)],
          "asleep": [(7, 8), (8, 8)], "fierce": [(6, 8), (7, 8), (8, 8), (9, 8)]}


def byte(x, y, px, mood="happy", body=CREAM, screen=TEAL, ink=NIGHT, face=CREAM):
    """The pixel robot, 16 by 15 squares, top left at (x, y)."""
    colours = {"K": ink, "B": body, "S": screen, "A": TOMATO, "L": ink}
    out = []
    for key, fill in colours.items():
        runs = []
        for r, row in enumerate(_BYTE):
            c = 0
            while c < 16:
                if row[c] != key:
                    c += 1
                    continue
                end = c
                while end < 16 and row[end] == key:
                    end += 1
                # a hair taller than one square, so no seams show between rows
                runs.append("M%s %sh%sv%sh-%sz" % (n(x + c * px), n(y + r * px), n((end - c) * px),
                                                  n(px + 0.3), n((end - c) * px)))
                c = end
        out.append('<path fill="%s" d="%s"/>' % (fill, "".join(runs)))
    out.append(squares(_EYES[mood], px, face, x, y))
    out.append(squares(_MOUTH[mood], px, face, x, y))
    return "".join(out)


# ------------------------------------------------------------ people
def person(x, y, shirt, legs=NIGHT, skin=SKIN, hair=HAIR, long_hair=False, walk=False, s=1):
    """A small figure, feet at (x, y), about 62 tall. `walk` needs the .legL/.legR rules."""
    leg = 'style="transform-origin:0 -26px"'
    a, b = (("legL", leg), ("legR", leg)) if walk else ((None, ""), (None, ""))
    out = group(line("M-3 -26L-4 -2", legs, 6.5), cls=a[0], extra=a[1]) + group(line("M3 -26L4 -2", legs, 6.5), cls=b[0], extra=b[1])
    if long_hair:
        out += '<path fill="%s" d="M-10 -52q0 -12 10 -12t10 12v14h-20z"/>' % hair
    out += poly([(-7, -44), (7, -44), (11 if long_hair else 9, -18), (-11 if long_hair else -9, -18)], shirt)
    out += circle(0, -52, 8, skin) + '<path fill="%s" d="M-8.5 -52a8.5 8.5 0 0 1 17 0q-4 -5 -8.5 -5t-8.5 5z"/>' % hair
    return group(out, (x, y, s))


WALK = (".legL{animation:la .7s ease-in-out infinite}.legR{animation:lb .7s ease-in-out infinite}"
        "@keyframes la{0%,100%{transform:rotate(16deg)}50%{transform:rotate(-16deg)}}"
        "@keyframes lb{0%,100%{transform:rotate(-16deg)}50%{transform:rotate(16deg)}}")


# ------------------------------------------------------------ page
def save(name, w, h, body, css="", label="", bg=None, r=20):
    """Write one picture. The finished frame is the resting state: every animation
    starts from and returns to what is drawn, and stops for people who ask for
    less motion."""
    still = "@media(prefers-reduced-motion:reduce){*{animation:none!important}}"
    back = rect(0, 0, w, h, bg) if bg else ""
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" role="img" aria-label="%s">'
           '<style>%s%s</style><clipPath id="edge"><rect width="%d" height="%d" rx="%d"/></clipPath>'
           '<g clip-path="url(#edge)">%s%s</g></svg>\n'
           % (w, h, escape(label, quote=True), " ".join(css.split()), still, w, h, r, back, body))
    os.makedirs(ASSETS, exist_ok=True)
    with open(os.path.join(ASSETS, name + ".svg"), "w", encoding="utf-8", newline="\n") as f:
        f.write(svg)
    return len(svg)
