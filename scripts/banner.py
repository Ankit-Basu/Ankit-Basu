"""The banner: ANKIT BASU as nine tower blocks at sunset, and BYTE flying a kite."""
import random

from kit import (CREAM, DEEP, MARIGOLD, NIGHT, PINK, SKIN, TEAL, TOMATO, byte, circle, group, line, mix,
                 n, poly, rect, save, text)

W, H, GROUND = 1200, 640, 516
T = 42  # wall thickness of a letter


def letter(ch, w, h):
    """A letter as solid parts, each a convex polygon, with (0, 0) at its top left."""
    def box(x, y, bw, bh):
        return [(x, y), (x + bw, y), (x + bw, y + bh), (x, y + bh)]
    t, c = T, 20
    if ch == "A":
        bar = h * 0.52
        return [[(0, h), (0, c), (c, 0), (t, 0), (t, h)], [(w - t, 0), (w - c, 0), (w, c), (w, h), (w - t, h)],
                box(t - 1, 0, w - 2 * t + 2, t), box(t - 1, bar, w - 2 * t + 2, t * 0.9)]
    if ch == "N":
        return [box(0, 0, t, h), box(w - t, 0, t, h), [(t - 8, 0), (t + 6, 0), (w - t + 8, h), (w - t - 6, h)],
                [(t - 1, 0), (t + 6, 0), (w - t + 1, h * 0.72), (w - t + 1, h), (w - t - 6, h), (t - 1, h * 0.28)]]
    if ch == "K":
        return [box(0, 0, t, h), [(w - t * 1.12, 0), (w, 0), (t - 1, h * 0.62), (t - 1, h * 0.36)],
                [(w, h), (w - t * 1.12, h), (t + 4, h * 0.52), (t + (w - t) * 0.3, h * 0.38)]]
    if ch == "I":
        return [box(0, 0, w, h)]
    if ch == "T":
        return [box(0, 0, w, t * 1.05), box((w - t) / 2, t, t, h - t)]
    if ch == "B":
        mid = h * 0.45
        return [box(0, 0, t, h), box(t - 1, 0, w - t - c + 1, t), box(t - 1, mid, w - t - c + 1, t),
                box(t - 1, h - t, w - t - c + 1, t),
                [(w - t, t - 1), (w - t, 0), (w - c, 0), (w, c), (w, mid + t / 2 - 9), (w - 9, mid + t / 2),
                 (w - t, mid + t / 2)],
                [(w - t, mid + t / 2 - 1), (w - 9, mid + t / 2), (w, mid + t / 2 + 9), (w, h - c), (w - c, h),
                 (w - t, h)]]
    if ch == "S":
        mid = h * 0.45
        return [[(c, 0), (w - c, 0), (w, c), (w, t), (0, t), (0, c)], box(0, t - 1, t, mid - t + 2),
                [(0, mid), (w - c, mid), (w, mid + c), (w, mid + t), (c, mid + t), (0, mid + t - c)],
                box(w - t, mid + t - 1, t, h - mid - 2 * t + 2), box(0, h - t - 26, t, 27),
                [(0, h - t), (w, h - t), (w, h - c), (w - c, h), (c, h), (0, h - c)]]
    if ch == "U":
        return [box(0, 0, t, h - c), box(w - t, 0, t, h - c),
                [(0, h - t - 4), (w, h - t - 4), (w, h - c), (w - c, h), (c, h), (0, h - c)]]


def inside(pts, x, y, pad=5):
    """Is (x, y) inside a convex polygon, at least `pad` from every edge?"""
    sign = 0
    for (x1, y1), (x2, y2) in zip(pts, pts[1:] + pts[:1]):
        length = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5
        d = ((x2 - x1) * (y - y1) - (y2 - y1) * (x - x1)) / length
        if abs(d) < pad or (sign and d * sign < 0):
            return False
        sign = sign or (1 if d > 0 else -1)
    return True


def tower(ch, x, w, h, rng):
    top = GROUND - h
    parts = letter(ch, w, h)
    d = "".join("M%sZ" % "L".join("%s %s" % (n(x + px), n(top + py)) for px, py in p) for p in parts)
    lit, dim, blink = [], [], []
    ww, wh, sx, sy = 8, 12, 15, 22
    cols = max(1, int((w - 10) // sx))
    left = (w - (cols - 1) * sx - ww) / 2
    for r in range(int((h - 16) // sy)):
        for c in range(cols):
            wx, wy = left + c * sx, 13 + r * sy
            corners = [(wx, wy), (wx + ww, wy), (wx + ww, wy + wh), (wx, wy + wh)]
            if any(all(inside(p, a, b) for a, b in corners) for p in parts):
                roll = rng.random()
                (blink if roll < 0.12 else lit if roll < 0.62 else dim).append((x + wx, top + wy))
    def panes(pts):
        return "".join("M%s %sh%dv%dh-%dz" % (n(a), n(b), ww, wh, ww) for a, b in pts)
    out = '<path fill="%s" d="%s"/><path fill="%s" d="%s"/><path fill="%s" d="%s"/>' % (
        NIGHT, d, mix(NIGHT, TEAL, 0.32), panes(dim), MARIGOLD, panes(lit))
    half = len(blink) // 2
    for cls, pts in (("w1", blink[:half]), ("w2", blink[half:])):
        if pts:
            out += '<path class="%s" fill="%s" d="%s"/>' % (cls, CREAM, panes(pts))
    return out


def kite(x, y, s, a, b):
    """A patang: a diamond with a small tail."""
    return (poly([(x, y - s), (x + s, y), (x, y + s), (x - s, y)], a) + poly([(x, y - s), (x + s, y), (x, y + s)], b)
            + poly([(x, y + s * 0.8), (x + s * 0.34, y + s * 1.34), (x - s * 0.34, y + s * 1.34)], a))


def back_street():
    """Far rooftops in one darker red: water tanks, a dome, a mast, a crane."""
    c = mix(TOMATO, NIGHT, 0.24)
    out = [rect(x, GROUND - h, w, h, c) for x, w, h in (
        (0, 74, 150), (70, 96, 110), (170, 70, 190), (246, 110, 130), (350, 84, 210), (440, 60, 150),
        (505, 120, 120), (620, 70, 200), (696, 104, 140), (806, 66, 220), (876, 110, 130), (990, 76, 185),
        (1070, 130, 120))]
    out.append(circle(930, GROUND - 130, 40, c) + rect(927, GROUND - 200, 6, 40, c))          # dome
    for tx, ty in ((22, 150), (190, 190), (1006, 185)):                                       # water tanks
        out.append(rect(tx, GROUND - ty - 24, 30, 20, c, 4) + rect(tx + 3, GROUND - ty - 6, 4, 8, c)
                   + rect(tx + 23, GROUND - ty - 6, 4, 8, c))
    out.append(rect(1120, GROUND - 250, 7, 140, c) + rect(1046, GROUND - 250, 150, 7, c)      # crane
               + line("M1123 %dL1060 %dM1123 %dL1190 %d" % (GROUND - 276, GROUND - 248, GROUND - 276, GROUND - 248), c, 3)
               + rect(1120, GROUND - 276, 7, 30, c) + rect(1064, GROUND - 245, 3, 46, c) + rect(1056, GROUND - 202, 19, 14, c))
    return "".join(out)


# Traffic: everything drives at one speed round one loop, so nothing ever overtakes.
LAP, LAP_SECONDS = 1700, 17


def wheel(x, y, r, cls):
    """The spokes are what make the turning visible."""
    a, b = r * 0.78, r * 0.55
    spokes = line("M%s 0H%sM0 %sV%sM%s %sL%s %sM%s %sL%s %s" % tuple(n(v) for v in (
        -a, a, -a, a, -b, -b, b, b, -b, b, b, -b)), mix(DEEP, CREAM, 0.55), r * 0.14)
    return group(circle(0, 0, r, DEEP) + spokes + circle(0, 0, r * 0.38, CREAM), (x, y), cls)


def drive(vehicle, x, y, cls):
    """Starts at x, leaves on the right, comes back on the left. With motion off it waits at x."""
    css = (".%s{animation:%s %ss linear -%ss infinite}@keyframes %s{from{transform:translateX(%spx)}to{transform:translateX(%spx)}}"
           % (cls, cls, LAP_SECONDS, n((LAP - W + x) * LAP_SECONDS / LAP), cls, n(W - LAP - x), n(W - x)))
    return group(vehicle, (x, y), cls), css


def bus():
    b = [rect(0, 0, 470, 84, TEAL, 14), rect(0, 54, 470, 8, mix(TEAL, NIGHT, 0.35))]
    b.append(rect(12, 9, 384, 42, CREAM, 6))
    b.append(text("Open to SWE and AI engineering roles", 204, 38, 24, NIGHT, anchor="m", fit=364))
    b.append(rect(408, 9, 50, 36, mix(CREAM, TEAL, 0.25), 6) + circle(433, 30, 9, SKIN) + rect(422, 38, 22, 8, TOMATO, 3))
    b.append(circle(461, 66, 5, MARIGOLD) + rect(4, 62, 7, 9, TOMATO, 2))
    return group("".join(b), None, "bump") + wheel(88, 84, 17, "spin") + wheel(374, 84, 17, "spin")


def auto():
    """An auto-rickshaw in green and yellow."""
    return (poly([(6, 22), (16, 2), (74, 0), (92, 26)], MARIGOLD) + rect(0, 24, 100, 30, "#1E7F4F", 8)
            + rect(20, 8, 22, 18, NIGHT, 2) + rect(48, 8, 28, 18, mix(CREAM, TEAL, 0.25), 2) + circle(60, 18, 7, SKIN)
            + circle(97, 40, 4, CREAM) + wheel(22, 56, 11, "spin2") + wheel(82, 56, 11, "spin2"))


def draw():
    rng = random.Random(7)
    out = [circle(600, 420, 430, mix(TOMATO, MARIGOLD, 0.16)), circle(600, 420, 330, mix(TOMATO, MARIGOLD, 0.4)),
           circle(600, 420, 232, MARIGOLD), back_street()]

    specs = [("A", 120, 316), ("N", 126, 286), ("K", 126, 350), ("I", 50, 392), ("T", 122, 322), (None, 42, 0),
             ("B", 116, 344), ("A", 120, 296), ("S", 114, 326), ("U", 120, 306)]
    gap = 12
    x = (W - sum(s[1] for s in specs) - gap * (len(specs) - 1)) / 2
    at = []
    for ch, w, h in specs:
        if ch:
            out.append(tower(ch, x, w, h, rng))
        at.append((x, GROUND - h, w))
        x += w + gap

    ix, iy, iw = at[3]                                                                        # mast on the I
    out.append(rect(ix + iw / 2 - 2.5, iy - 46, 5, 46, NIGHT) + circle(ix + iw / 2, iy - 48, 6, CREAM, 'class="w1"'))
    tx, ty, tw = at[4]                                                                        # tank on the T
    out.append(rect(tx + 66, ty - 34, 44, 27, NIGHT, 6) + rect(tx + 72, ty - 9, 6, 10, NIGHT) + rect(tx + 98, ty - 9, 6, 10, NIGHT))
    bx, by, bw = at[6]                                                                        # dish on the B
    out.append(line("M%s %sl14 -22" % (n(bx + 20), n(by)), NIGHT, 5) + '<path fill="%s" d="M%s %sa22 22 0 0 0 30 30z"/>' % (NIGHT, n(bx + 18), n(by - 46)))

    sx, sy, sw = at[8]                                                                        # BYTE on the S
    px = 6.4
    rx, ry = sx + (sw - 16 * px) / 2, sy - 15 * px + 1
    hand = (rx + 16.6 * px, ry + 2.6 * px)
    kx, ky = 1096, 84
    out.append('<g class="sway" style="transform-origin:%spx %spx">' % (n(hand[0]), n(hand[1]))
               + line("M%s %sQ%s %s %s %s" % (n(hand[0]), n(hand[1]), n(hand[0] + 20), n(hand[1] - 24), n(kx), n(ky)), CREAM, 2)
               + kite(kx, ky, 40, PINK, TEAL) + "</g>")
    out.append(byte(rx, ry, px) + rect(rx + 15 * px, ry + 3 * px, 2.4 * px, 4 * px, NIGHT) + rect(rx + 15.6 * px, ry + 3.6 * px, 1.2 * px, 3 * px, CREAM))

    out.append(group(kite(0, 0, 25, CREAM, MARIGOLD) + line("M0 33Q-14 90 20 150", CREAM, 1.5), (122, 92), "drift"))
    out.append(group(kite(0, 0, 19, TEAL, CREAM) + line("M0 25Q12 70 -12 120", CREAM, 1.5), (286, 62), "drift2"))
    out.append(group(kite(0, 0, 16, NIGHT, PINK), (772, 52), "drift"))

    out.append(rect(0, GROUND, W, H - GROUND, NIGHT) + rect(0, GROUND, W, 9, mix(NIGHT, CREAM, 0.3)))
    out += [rect(20 + i * 104, 634 - 3, 56, 4, mix(NIGHT, CREAM, 0.45)) for i in range(12)]
    css = ""
    for vehicle, x, y, cls in ((auto(), 760, 554, "ride"), (bus(), 48, 537, "route")):
        drawn, moving = drive(vehicle, x, y, cls)
        out.append(drawn)
        css += moving
    css += """
    .w1{animation:w 5s steps(1) infinite}.w2{animation:w 7s steps(1) 2s infinite}
    @keyframes w{0%,70%{opacity:1}71%,92%{opacity:.15}93%{opacity:1}}
    .sway{animation:s 6s ease-in-out infinite}@keyframes s{0%,100%{transform:rotate(0)}50%{transform:rotate(-7deg)}}
    .drift{animation:d 8s ease-in-out infinite}.drift2{animation:d 10s ease-in-out -3s infinite}
    @keyframes d{0%,100%{transform:translate(0,0)}50%{transform:translate(16px,12px)}}
    .spin{animation:sp 1.07s linear infinite}.spin2{animation:sp .69s linear infinite}@keyframes sp{to{transform:rotate(360deg)}}
    .bump{animation:b .8s ease-in-out infinite}@keyframes b{0%,100%{transform:none}50%{transform:translateY(-2px)}}
    """
    return save("banner", W, H, "".join(out), css, "Ankit Basu, spelled out in tower blocks at sunset, with BYTE the "
                "pixel robot flying a kite from a rooftop. A bus reads: open to SWE and AI engineering roles.", TOMATO)


if __name__ == "__main__":
    print(draw())
