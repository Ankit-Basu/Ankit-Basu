"""Hoardings on the rooftops: open source, hackathons, LeetCode and CGPA."""
from kit import (CREAM, MARIGOLD, NIGHT, PINK, TEAL, TOMATO, circle, drive, group, line, measure, mix, number, number_width, poly,
                 rect, save, text)

W, H, GROUND = 1200, 500, 500


def bulbs(x, y, w, h):
    """Lights round the frame. Two sets take turns, so they seem to run."""
    across, down = round(w / 24), round(h / 24)
    dots = [(x + w * i / across, y) for i in range(across)] + [(x + w, y + h * i / down) for i in range(down)]
    dots += [(x + w - w * i / across, y + h) for i in range(across)] + [(x, y + h - h * i / down) for i in range(down)]
    return "".join(line("".join("M%.1f %.1fh.01" % d for d in dots[k::2]), CREAM, 6, 'class="bulb%d"' % (k + 1)) for k in (0, 1))


def plane():
    """A small aeroplane, nose to the right, with its trail."""
    return (line("M-96 23h26M-56 23h20M-22 23h12", mix(TEAL, CREAM, 0.55), 4) + poly([(4, 2), (18, 2), (32, 18), (6, 20)], TOMATO)
            + rect(2, 14, 92, 20, CREAM, 10) + poly([(40, 26), (58, 26), (38, 46), (28, 46)], MARIGOLD)
            + "".join(circle(44 + i * 11, 22, 2.8, NIGHT) for i in range(4)))


def board(x, y, w, h, colour, body, roof, lamps=2):
    """A hoarding with its lights, standing on a building whose roof is at `roof`."""
    steel = NIGHT
    bw = w - 24
    out = rect(x + 12, roof, bw, GROUND - roof, mix(NIGHT, TEAL, 0.18)) + rect(x + 4, roof - 8, w - 8, 12, NIGHT)
    cols = int((bw - 24) // 30)
    left = x + 12 + (bw - (cols * 30 - 14)) / 2
    for r in range(int((GROUND - roof - 20) // 34)):
        for c in range(cols):
            lit = (c * 5 + r * 3 + int(x)) % 7 < 3
            out += rect(left + c * 30, roof + 22 + r * 34, 16, 20, mix(NIGHT, TEAL, 0.45), 1)
            if lit:
                out += rect(left + c * 30, roof + 22 + r * 34, 16, 20, MARIGOLD, 1, 'class="w%d"' % ((c + r) % 3 + 1))
    for px in (x + w * 0.22, x + w * 0.78):
        out += rect(px - 5, y + h - 4, 10, roof - y - h, steel)
    out += rect(x - 10, y - 10, w + 20, h + 20, steel, 11) + bulbs(x - 5, y - 5, w + 10, h + 10) + rect(x, y, w, h, colour, 4) + group(body, (x, y))
    for i in range(lamps):
        lx = x + w * (i + 0.5) / lamps
        out += line("M%.0f %.0fV%.0f" % (lx, y - 6, y - 24), steel, 5) + rect(lx - 17, y - 32, 34, 10, steel, 5)
        out += poly([(lx - 14, y - 22), (lx + 14, y - 22), (lx + 34, y), (lx - 34, y)], CREAM, 'opacity=".4" class="lamp"')
    return out


def owasp(stats):
    """What the open-source board says, from live pull request counts."""
    o = stats.get("owasp") or {}
    merged, waiting, bugs = (int(o.get(k) or 0) for k in ("merged", "open", "issues"))
    rows = []
    if merged:
        rows.append((merged, "fix merged" if merged == 1 else "fixes merged"))
    if waiting:
        rows.append((waiting, "fix in review" if waiting == 1 else "fixes in review"))
    if bugs:
        rows.append((bugs, "bug reported" if bugs == 1 else "bugs reported"))
    return rows[:2]


def draw(stats, name="wins"):
    out = [circle(1010, 120, 70, mix(TEAL, MARIGOLD, 0.55))]
    cloud = mix(TEAL, CREAM, 0.25)
    out.append(group(rect(0, 0, 170, 30, cloud, 15) + rect(34, -22, 90, 40, cloud, 20), (470, 66), "cloud"))

    a = text("Open source at OWASP", 28, 62, 44, NIGHT, "d", fit=376)
    rows = owasp(stats)
    wide = sum(number_width(v, 56) + 10 + measure(w, 21) for v, w in rows) + 26 * (len(rows) - 1)
    k, x = min(1, 374 / wide) if rows else 1, 30
    for value, words in rows:
        a += number(value, x, 128, 56 * k, TOMATO)
        x += (number_width(value, 56) + 10) * k
        a += text(words, x, 125, 21 * k, NIGHT)
        x += (measure(words, 21) + 26) * k
    a += text("CVE Lite CLI finds known security holes in the", 30, 168 if rows else 110, 19.5, NIGHT, fit=374)
    a += text("packages a project uses. I\u2019m fixing it on Windows.", 30, 193 if rows else 136, 19.5, NIGHT, fit=374)

    b = text("5+", 24, 92, 92, CREAM, "d") + text("hackathon", 128, 56, 26, CREAM) + text("wins", 128, 88, 26, CREAM)
    b += text("Finalist at Adobe India and", 26, 130, 20, CREAM, fit=236) + text("Smart India Hackathon 2025", 26, 155, 20, CREAM, fit=236)
    c = text("1590", 95, 76, 66, NIGHT, "d", "m") + text("on LeetCode,", 95, 108, 21, NIGHT, anchor="m") + text("top 25%", 95, 134, 21, NIGHT, anchor="m")
    d = text("9.2", 79, 76, 66, NIGHT, "d", "m") + text("CGPA, B.Tech", 79, 108, 20, NIGHT, anchor="m") + text("CSE at LPU", 79, 132, 20, NIGHT, anchor="m")
    out.append(board(30, 92, 430, 216, CREAM, a, 360, 3))
    out.append(board(492, 146, 282, 176, TOMATO, b, 374, 2))
    out.append(board(806, 196, 190, 156, MARIGOLD, c, 400, 1))
    out.append(board(1024, 120, 158, 154, PINK, d, 322, 1))
    flying, css = drive(plane(), 640, 8, "plane", W, 1420, 24)
    out.insert(2, flying)
    css += """
    .bulb1,.bulb2{animation:bu 1.8s ease-in-out infinite}.bulb2{animation-delay:-.9s}@keyframes bu{0%,100%{opacity:1}50%{opacity:.2}}
    .w1{animation:w 6s steps(1) infinite}.w2{animation:w 8s steps(1) -3s infinite}.w3{animation:w 11s steps(1) -5s infinite}
    @keyframes w{0%,64%{opacity:1}65%,90%{opacity:0}91%{opacity:1}}
    .lamp{animation:la 7s steps(1) infinite}@keyframes la{0%,88%{opacity:.4}89%{opacity:.1}91%{opacity:.4}92%{opacity:.1}94%,100%{opacity:.4}}
    .cloud{animation:cl 20s ease-in-out infinite}@keyframes cl{0%,100%{transform:none}50%{transform:translateX(230px)}}"""
    said = ", ".join("%d %s" % r for r in rows)
    return save(name, W, H, "".join(out), css, "Rooftop hoardings. Open source at OWASP: %sCVE Lite CLI, which finds known security holes in "
                "packages. 5+ hackathon wins, and finalist at Adobe India and Smart India Hackathon 2025. 1590 on LeetCode, top 25%%. "
                "9.2 CGPA, B.Tech CSE at LPU." % (said + ", on " if said else ""), TEAL)


if __name__ == "__main__":
    import json
    import os
    from kit import ROOT
    print(draw(json.load(open(os.path.join(ROOT, "data", "stats.json"), encoding="utf-8"))))
