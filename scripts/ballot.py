"""Four ballot boxes. Each is a link that casts a vote, and shows its live count."""
import profile as P
from kit import (CREAM, DEEP, MARIGOLD, NIGHT, PINK, TEAL, circle, group, line, mix, number, number_width, poly, rect, save,
                 text, measure)

W, H = 300, 300


def count(votes, ink):
    if not votes:
        return text("No votes yet", 150, 280, 21, ink, anchor="m")
    word = "vote" if votes == 1 else "votes"
    w = number_width(votes, 30) + 8 + measure(word, 21)
    x = 150 - w / 2
    return number(votes, x, 282, 30, ink) + text(word, x + number_width(votes, 30) + 8, 280, 21, ink)


def draw(votes):
    for i, (key, label, (top, bottom), colour) in enumerate(P.VOTE_OPTIONS):
        total = int((votes.get(key) or {}).get("votes") or 0)
        ink = NIGHT if colour in (MARIGOLD, PINK) else CREAM
        side = mix(colour, NIGHT, 0.55)
        slip = rect(-36, -52, 72, 84, CREAM, 3) + line("M-20 -24L-7 -10L20 -38", TEAL, 9) + rect(-22, 8, 44, 6, mix(CREAM, NIGHT, 0.3), 3)
        body = group(slip, (150, 62), "slip")
        body += poly([(52, 92), (248, 92), (268, 116), (32, 116)], side) + rect(96, 99, 108, 10, DEEP, 5)
        body += rect(32, 116, 236, 128, NIGHT, 0) + rect(32, 116, 236, 8, mix(NIGHT, CREAM, 0.25))
        body += text(top, 150, 168, 38, CREAM, "d", "m", fit=212) + text(bottom, 150, 212, 38, CREAM, "d", "m", fit=212)
        body += circle(46, 134, 4, side) + circle(254, 134, 4, side) + circle(46, 232, 4, side) + circle(254, 232, 4, side)
        body += count(total, ink)
        css = (".slip{animation:sl 6s ease-in-out %ss infinite}@keyframes sl{0%%,55%%{transform:none}72%%,84%%{transform:translateY(66px)}"
               "84.1%%{transform:translateY(-110px)}100%%{transform:none}}" % (-i * 1.5))
        save("vote-" + key, W, H, body, css, "Vote: %s. %d so far." % (label, total), colour, 14)


if __name__ == "__main__":
    import json
    import os
    from kit import ROOT
    draw(json.load(open(os.path.join(ROOT, "data", "votes.json"), encoding="utf-8")))
