"""The contribution city: a year of commits, one tower per day, rebuilt every morning."""
import datetime as dt

from kit import (CREAM, DEEP, MARIGOLD, NIGHT, PINK, TEAL, TOMATO, byte, circle, group, led, led_width, line,
                 measure, mix, n, number, number_width, poly, rect, save, text)

W, H = 1200, 766
WEEK, DAY = (20.2, 3.5), (-11.5, 11.5)   # one step along the avenue, one step towards you
OX, OY = 110, 340
PARK = "#1E7F4F"
SKYLINE = 186   # nothing grows above this line, where the title and airship are
MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
LEVELS = [TEAL, PINK, MARIGOLD, TOMATO]
FACES = [(mix(c, CREAM, 0.38), c, mix(c, NIGHT, 0.45)) for c in LEVELS]


def at(week, day, up=0):
    return OX + week * WEEK[0] + day * DAY[0], OY + week * WEEK[1] + day * DAY[1] - up


def path(pts):
    return "M%sZ" % "L".join("%s %s" % (n(x), n(y)) for x, y in pts)


def last_year(calendar):
    """[(date, count, week, weekday)] for the past 53 calendar weeks, Sunday first."""
    days = [(dt.date.fromisoformat(d), c) for d, c in calendar]
    if not days:
        return []
    end = days[-1][0]
    start = end - dt.timedelta(days=52 * 7 + (end.weekday() + 1) % 7)
    return [(d, c, (d - start).days // 7, (d - start).days % 7) for d, c in days if d >= start]


def tallest(days, most):
    """Height of the busiest day. Lower when busy days sit at the far left, so every
    tower keeps the same scale and none reaches the title."""
    room = [(at(week, day)[1] - SKYLINE) / (count / most) ** 0.75 for _, count, week, day in days if count]
    return min([241] + room) - 9


def tower(week, day, count, most, scale):
    """One day. A quiet day is a small park."""
    a, b = 0.1, 0.9
    if not count:
        x, y = at(week + 0.5, day + 0.5)
        tree = '<path fill="%s" d="M%s %sl4.5 0l-4.5 -10z"/>' % (mix(PARK, CREAM, 0.3), n(x - 2), n(y)) if (week * 3 + day * 5) % 4 == 0 else ""
        return '<path fill="%s" d="%s"/>' % (PARK, path([at(week + a, day + a), at(week + b, day + a), at(week + b, day + b), at(week + a, day + b)])) + tree, 0
    share = count / most
    top, front, side = FACES[min(3, max(0, -int(-4 * share ** 0.5 // 1) - 1))]
    h = 9 + scale * share ** 0.75
    ring = [(week + a, day + a), (week + b, day + a), (week + b, day + b), (week + a, day + b)]
    roof = [at(w, d, h) for w, d in ring]
    base = [at(w, d) for w, d in ring]
    out = ('<path fill="%s" d="%s"/><path fill="%s" d="%s"/><path fill="%s" d="%s"/>'
           % (front, path([roof[3], roof[2], base[2], base[3]]), side, path([roof[2], roof[1], base[1], base[2]]), top, path(roof)))
    if h > 34:
        panes = ""
        (x0, y0), (x1, y1) = roof[3], roof[2]
        for r in range(int((h - 10) // 12)):
            for c, u in enumerate((0.16, 0.58)):
                if (week * 7 + day * 3 + r * 5 + c * 2) % 5 < 3:
                    panes += "M%s %sl4.2 .7v5l-4.2 -.7z" % (n(x0 + (x1 - x0) * u), n(y0 + (y1 - y0) * u + 6 + r * 12))
        glow = NIGHT if front != TEAL else CREAM
        cls = ' class="tw%d"' % (week % 2) if h > 90 and (week + day) % 3 == 0 else ""
        out += '<path fill="%s"%s d="%s"/>' % (glow, cls, panes)
    return out, h


def blimp(total):
    w = max(led_width(format(total, ","), 7) + 34, 176)
    return ('<path fill="%s" d="M138 -26L190 -58V58L138 26z"/>' % MARIGOLD
            + '<ellipse rx="164" ry="62" fill="%s"/><path fill="%s" d="M-159 14A164 62 0 0 0 159 14z"/>' % (TOMATO, mix(TOMATO, NIGHT, 0.25))
            + rect(-w / 2, -36, w, 69, DEEP, 9) + led(format(total, ","), 0, -25, 7, MARIGOLD, "m")
            + rect(-34, 60, 68, 20, CREAM, 8) + rect(-24, 65, 48, 8, NIGHT, 3))


def train():
    cars = ""
    for i in range(4):
        x = i * 76
        cars += rect(x, 0, 73, 25, CREAM, 6) + rect(x, 17, 73, 4, TOMATO) + "".join(rect(x + 7 + j * 16, 5, 11, 9, NIGHT, 2) for j in range(4))
    return '<g transform="matrix(1 %.4f 0 1 0 0)">%s</g>' % (WEEK[1] / WEEK[0], cars)


def draw(stats, name="city"):
    days = last_year(stats.get("calendar") or [])
    counts = [c for _, c, _, _ in days]
    most, total, active = max(counts + [1]), sum(counts), sum(1 for c in counts if c)
    streak, best = int(stats.get("current") or 0), int(stats.get("longest") or 0)

    out = [circle(70, 250, 2, CREAM)] + [circle(x, y, r, CREAM) for x, y, r in (
        (40, 180, 2), (212, 236, 1.6), (388, 214, 2), (530, 246, 1.5), (640, 178, 2), (700, 60, 2), (1168, 60, 2), (1150, 210, 1.6), (784, 214, 1.5))]
    weeks = 53
    slab = [at(-0.6, -0.5), at(weeks + 0.5, -0.5), at(weeks + 0.5, 7.4), at(-0.6, 7.4)]
    ground = mix(NIGHT, TEAL, 0.22)
    out.append('<path fill="%s" d="%s"/>' % (ground, path(slab)))
    out.append('<path fill="%s" d="%s"/>' % (mix(NIGHT, TEAL, 0.1), path([slab[3], slab[2], (slab[2][0], slab[2][1] + 15), (slab[3][0], slab[3][1] + 15)])))

    peak, scale = None, tallest(days, most)
    for d, c, week, day in sorted(days, key=lambda v: (v[2], v[3])):
        art, h = tower(week, day, c, most, scale)
        out.append(art)
        if c == most and c and days:
            peak = (d, c, week, day, h)

    # the elevated line in front, with a train on it
    a, b = at(-0.8, 9.0), at(weeks + 7, 9.0)
    slope = WEEK[1] / WEEK[0]
    deck = mix(NIGHT, CREAM, 0.35)
    for i in range(15):
        x = a[0] + 40 + i * 82
        out.append(rect(x, a[1] + (x - a[0]) * slope, 7, 22, mix(NIGHT, CREAM, 0.2)))
    out.append(group(train(), (a[0] + 330, a[1] + 330 * slope - 25), "train"))
    out.append(line("M%s %sL%s %s" % (n(a[0]), n(a[1] + 3), n(b[0]), n(b[1] + 3)), deck, 7))

    seen = set()
    for d, _, week, day in days:
        key = (d.year, d.month)
        if d.day <= 7 and day == 0 and key not in seen and week < weeks - 1:
            seen.add(key)
            x, y = at(week, 9.0)
            out.append(text(MONTHS[d.month - 1], x + 20, y + 46, 20, CREAM))

    if peak:
        d, c, week, day, h = peak
        x, y = at(week + 0.5, day + 0.5, h)
        label = text("Busiest day", 16, 27, 20, NIGHT) + text(MONTHS[d.month - 1], 16, 52, 20, NIGHT)
        mw = measure(MONTHS[d.month - 1] + " ", 20)
        label += number(d.day, 16 + mw, 52, 20, NIGHT, "b")
        bw = 16 + measure("Busiest day", 20) + 18 + number_width(c, 44) + 16
        label = rect(0, 0, bw, 64, CREAM, 8) + label + number(c, bw - 16, 48, 44, TOMATO, anchor="r")
        if y - 80 > SKYLINE - 10:
            lx = min(max(x - bw / 2, 20), W - 20 - bw)
            out.append(line("M%s %sV%s" % (n(x), n(y), n(y - 20)), CREAM, 4) + group(label, (lx, y - 80)))
        else:   # no room above it, so the sign hangs beside the tower
            out.append(line("M%s %sh24" % (n(x), n(y)), CREAM, 4) + group(label, (x + 22, y - 10)))

    out.append(group(blimp(total), (940, 92), "blimp"))
    out.append(text("My year, one tower a day", 40, 78, 58, CREAM, "d"))
    out.append(text("Taller means a busier day, and quiet days are parks.", 42, 116, 23, CREAM))
    out.append(text("My last 12 months on GitHub, redrawn every morning.", 42, 146, 23, CREAM))

    mood, lead = (("happy", "We\u2019re on a roll!") if streak >= 3 else ("awake", "Keep building.") if streak
                  else ("asleep", "Zzz. Wake me with a commit."))
    bx, by = 40, 624
    robot = byte(0, 0, 8, mood, ink="#3C62B8")
    out.append(group(robot, (bx, by + 14), "bob" if mood != "asleep" else None))
    out.append(rect(bx + 152, by - 8, 372, 132, CREAM, 14) + poly([(bx + 154, by + 44), (bx + 134, by + 60), (bx + 154, by + 72)], CREAM))
    out.append(text(lead, bx + 174, by + 30, 30, TOMATO, "d", fit=328))
    y = by + 64
    for label, value, unit in (("Streak now:", streak, "day" if streak == 1 else "days"), ("Best streak:", best, "day" if best == 1 else "days")):
        x = bx + 174
        out.append(text(label, x, y, 21, NIGHT))
        x += measure(label + " ", 21)
        out.append(number(value, x, y, 21, NIGHT, "b"))
        out.append(text(unit, x + number_width(value, 21, "b") + 6, y, 21, NIGHT))
        y += 24
    x = bx + 174
    out.append(text("Days with a commit:", x, y, 21, NIGHT))
    out.append(number(active, x + measure("Days with a commit: ", 21), y, 21, NIGHT, "b"))

    run = b[0] - a[0]
    css = """
    .blimp{animation:bl 12s ease-in-out infinite}@keyframes bl{0%%,100%%{transform:none}50%%{transform:translate(-26px,9px)}}
    .bob{animation:bb 2.4s ease-in-out infinite}@keyframes bb{0%%,100%%{transform:none}50%%{transform:translateY(-6px)}}
    .tw0{animation:tw 6s steps(1) infinite}.tw1{animation:tw 7s steps(1) -3s infinite}@keyframes tw{0%%,80%%{opacity:1}81%%,92%%{opacity:.2}93%%{opacity:1}}
    .train{animation:tr 16s linear infinite}
    @keyframes tr{0%%{transform:none}55%%{transform:translate(%dpx,%.1fpx)}55.01%%{transform:translate(%dpx,%.1fpx)}100%%{transform:none}}
    """ % (run - 250, (run - 250) * slope, -760, -760 * slope)
    return save(name, W, H, "".join(out), css, "My last 12 months on GitHub as a city at night, one tower per day: %s contributions, "
                "%d days with a commit, best streak %d days" % (format(total, ","), active, best), DEEP)


if __name__ == "__main__":
    import json
    import os
    from kit import ROOT
    print(draw(json.load(open(os.path.join(ROOT, "data", "stats.json"), encoding="utf-8"))))
