"""The skills metro. Lines cross where skills really meet, and dashed stations are still being learned."""
from math import atan2, degrees, hypot

from kit import (CREAM, MARIGOLD, NIGHT, TEAL, TOMATO, circle, group, line, measure, mix, poly, rect, save, text)

W, H = 1200, 690
GREY = mix(CREAM, NIGHT, 0.42)

# name: colour, route in running order, how many points are open, name tag position
LINES = {
    "Frontend": (TOMATO, [(130, 590), (160, 590), (480, 270), (900, 270)], None, (130, 656)),
    "Backend": (TEAL, [(130, 410), (810, 410), (1070, 410)], 1, (130, 350)),
    "AI and ML": (MARIGOLD, [(410, 560), (560, 410), (680, 530), (860, 530), (1070, 530)], 3, (305, 560)),
    "Cloud": (NIGHT, [(560, 640), (960, 640), (1070, 530), (1070, 250)], 1, (478, 640)),
}
# name, x, y, label offset and anchor, lines that stop here, open?
STATIONS = [
    ("HTML and CSS", 130, 590, (0, 40, "m"), 1, True), ("JavaScript", 240, 510, (22, 24, "l"), 1, True),
    ("React", 540, 270, (0, -24, "m"), 1, True), ("Next.js", 720, 270, (0, -24, "m"), 1, True),
    ("Three.js", 900, 270, (0, -24, "m"), 1, True),
    ("Java and DSA", 130, 410, (0, 40, "m"), 1, True), ("Node.js", 340, 410, (18, 44, "l"), 2, True),
    ("FastAPI", 560, 410, (0, -28, "m"), 2, True), ("Django", 760, 410, (0, -24, "m"), 1, True),
    ("Distributed systems", 1070, 410, (-28, -24, "r"), 2, False),
    ("Python", 410, 560, (0, 40, "m"), 1, True), ("PyTorch", 720, 530, (0, -24, "m"), 1, True),
    ("LangChain", 860, 530, (0, 40, "m"), 1, True), ("Speech ML", 965, 530, (0, -24, "m"), 1, False),
    ("MLOps", 1070, 530, (30, 8, "l"), 2, False),
    ("Linux", 560, 640, (0, -24, "m"), 1, True), ("Docker", 700, 640, (0, -24, "m"), 1, True),
    ("Kubernetes", 840, 640, (0, -24, "m"), 1, True), ("AWS", 960, 640, (26, 26, "l"), 1, True),
    ("Rust", 1070, 250, (0, -24, "m"), 1, False),
]


def route(pts):
    return "M" + "L".join("%d %d" % p for p in pts)


def trip(pts, name, seconds):
    """Keyframes that carry a train along a route and back."""
    steps = [(a, b, hypot(b[0] - a[0], b[1] - a[1])) for a, b in zip(pts, pts[1:])]
    total, done, stops = sum(s[2] for s in steps), 0, []
    for a, b, d in steps:
        turn = degrees(atan2(b[1] - a[1], b[0] - a[0]))
        stops += [(done / total, a, turn), ((done + d) / total - 0.004, b, turn)]
        done += d
    frames = [(t * 48, p, a) for t, p, a in stops] + [(100 - t * 48, p, a) for t, p, a in reversed(stops)]
    return "@keyframes %s{%s}.%s{animation:%s %ds linear infinite}" % (name, "".join(
        "%.2f%%{transform:translate(%dpx,%dpx) rotate(%.0fdeg)}" % (t, x, y, a) for t, (x, y), a in frames), name, name, seconds)


def draw():
    out, css = [], ""
    water = mix(CREAM, TEAL, 0.24)
    out.append(line("M-20 470H180Q260 470 310 420L420 310Q470 250 560 250H640Q700 250 740 205L800 140Q850 90 940 90H1240", water, 58))
    for i, (name, (colour, pts, open_until, tag)) in enumerate(LINES.items()):
        k = len(pts) if open_until is None else open_until + 1
        if k < len(pts):
            out.append(line(route(pts[k - 1:]), colour, 15, 'stroke-dasharray="3 24"'))
        out.append(line(route(pts[:k]), colour, 15))
        w = measure(name, 22) + 28
        ink = NIGHT if colour == MARIGOLD else CREAM
        out.append(rect(tag[0] - w / 2, tag[1] - 18, w, 36, colour, 7) + text(name, tag[0], tag[1] + 8, 22, ink, anchor="m"))
        css += trip(pts[:k], "t%d" % i, 15 + i * 2)
    for i, (colour, pts, _, _) in enumerate(LINES.values()):
        cars = rect(-35, -10, 33, 20, CREAM, 5) + rect(2, -10, 33, 20, CREAM, 5)
        cars = rect(-38, -13, 76, 26, NIGHT, 7) + cars + "".join(rect(x, -5, 8, 10, NIGHT, 2) for x in (-29, -16, 8, 21))
        x, y = pts[0]
        # the class moves it from the page corner, so the still picture starts at the first station
        out.append('<g class="t%d" style="transform:translate(%dpx,%dpx)">%s</g>' % (i, x, y, cars))
    for name, x, y, (dx, dy, anchor), joins, is_open in STATIONS:
        r = 17 if joins > 1 else 12
        if is_open:
            out.append(circle(x, y, r + 4.5, NIGHT) + circle(x, y, r - 1, CREAM))
        else:
            out.append(circle(x, y, r + 2, CREAM, 'stroke="%s" stroke-width="5" stroke-dasharray="7 6"' % GREY))
            out.append(poly([(x - 7, y + 7), (x + 7, y + 7), (x + 2, y - 8), (x - 2, y - 8)], TOMATO) + rect(x - 5, y - 1, 10, 3.5, CREAM))
        out.append(text(name, x + dx, y + dy, 22, NIGHT, anchor=anchor))
    out.append(text("The skills metro", 50, 92, 62, NIGHT, "d"))
    out.append(text("Solid lines are open and running.", 52, 134, 24, NIGHT))
    out.append(text("I\u2019m still building the dashed ones.", 52, 166, 24, NIGHT))
    return save("metro", W, H, "".join(out), css, "Skills as a metro map. Frontend: HTML and CSS, JavaScript, React, Next.js, Three.js. "
                "Backend: Java and DSA, Node.js, FastAPI, Django. AI and ML: Python, PyTorch, LangChain. Cloud: Linux, Docker, "
                "Kubernetes, AWS. Under construction: distributed systems, speech ML, MLOps, Rust.", CREAM)


if __name__ == "__main__":
    print(draw())
