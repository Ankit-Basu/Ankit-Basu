"""Four shopfronts that are links: portfolio, LinkedIn, email, Instagram."""
from kit import (CREAM, DEEP, MARIGOLD, NIGHT, PINK, TEAL, TOMATO, circle, group, line, mix, poly, rect, save, text)

W, H = 300, 296


def front(name, caption, wall, sign, stripes, window, ink, scene):
    """Signboard, striped awning, shop window, caption."""
    out = [rect(18, 16, 264, 62, sign, 8), text(name, 150, 62, 46, CREAM, "d", "m", fit=236)]
    out.append(rect(30, 112, 240, 128, window) + scene)
    for i in range(8):
        x, c = 14 + i * 34, stripes[i % 2]
        out.append('<path fill="%s" d="M%d 84h34v28a17 17 0 0 1 -34 0z"/>' % (c, x))
    out.append(rect(18, 240, 264, 9, ink) + text(caption, 150, 278, 21, ink, anchor="m", fit=264))
    return "".join(out)


def gallery():
    frame = rect(-31, -25, 62, 50, MARIGOLD) + rect(-26, -20, 52, 40, TOMATO)
    return (group(frame + circle(0, 8, 13, MARIGOLD) + rect(-26, 8, 52, 12, NIGHT), (78, 182))
            + group(rect(-31, -25, 62, 50, NIGHT) + rect(-26, -20, 52, 40, TEAL) + "".join(
                rect(-22 + i * 9, 20 - h, 7, h, c) for i, (h, c) in enumerate(
                    [(12, CREAM), (22, MARIGOLD), (16, PINK), (31, CREAM), (25, MARIGOLD)])), (150, 182))
            + group(frame + poly([(0, -14), (13, 0), (0, 14), (-13, 0)], CREAM) + poly([(0, -14), (13, 0), (0, 14)], NIGHT), (222, 182))
            + "".join(group(poly([(0, 0), (30, 52), (-30, 52)], MARIGOLD, 'opacity=".45"'), (x, 130), c)
                      for x, c in ((78, "s1"), (150, "s2"), (222, "s3"))))


def chai():
    def glass(x):
        return (poly([(x - 20, 180), (x + 20, 180), (x + 15, 232), (x - 15, 232)], mix(CREAM, TEAL, 0.25))
                + poly([(x - 18, 190), (x + 18, 190), (x + 14, 228), (x - 14, 228)], "#B5652B")
                + line("M%d 196V222M%d 196V222" % (x - 7, x + 7), "#D08A4C", 3))
    steam = "".join('<g class="st%d">%s</g>' % (i % 2 + 1, line("M%d 172q-8 -10 0 -20t0 -18" % x, CREAM, 4))
                    for i, x in enumerate((98, 112, 188, 202)))
    return (group(glass(105), cls="clinkL", extra='style="transform-origin:105px 232px"')
            + group(glass(195), cls="clinkR", extra='style="transform-origin:195px 232px"') + steam + rect(30, 232, 240, 8, TOMATO))


def post():
    letter = (rect(-24, -16, 48, 32, CREAM, 3) + line("M-22 -13L0 4L22 -13", NIGHT, 3) + rect(12, 4, 8, 8, TOMATO))
    box = (rect(112, 176, 76, 70, TOMATO, 0) + '<path fill="%s" d="M106 180a44 30 0 0 1 88 0z"/>' % TOMATO
           + rect(126, 186, 48, 7, DEEP, 3) + rect(132, 204, 36, 24, CREAM, 3) + line("M138 212H162M138 220H154", NIGHT, 3))
    return group(letter, (150, 154), "post") + box


def studio():
    return (group(circle(150, 176, 74, CREAM, 'opacity=".0"'), cls="flash", extra='style="transform-origin:150px 176px"')
            + line("M150 200L124 240M150 200L176 240M150 200V240", CREAM, 6)
            + rect(108, 150, 84, 56, TOMATO, 9) + rect(122, 139, 26, 14, TOMATO, 4) + rect(108, 166, 84, 9, MARIGOLD)
            + circle(150, 180, 21, CREAM) + circle(150, 180, 15, NIGHT) + circle(145, 175, 5, TEAL)
            + circle(180, 158, 4, CREAM) + group(
                line("M150 124V114M196 138L204 130M104 138L96 130M214 172H226M86 172H74", CREAM, 5), cls="flash"))


SHOPS = [
    ("portfolio", "Portfolio", "Come in, look around", TEAL, NIGHT, (TOMATO, CREAM), mix(CREAM, MARIGOLD, 0.15), CREAM, gallery,
     ".s1,.s2,.s3{animation:s 6s steps(1) infinite}.s2{animation-delay:-4s}.s3{animation-delay:-2s}"
     "@keyframes s{0%,33%{opacity:1}33.1%,100%{opacity:.25}}"),
    ("linkedin", "LinkedIn", "Let\u2019s talk over chai", MARIGOLD, TEAL, (CREAM, TEAL), NIGHT, NIGHT, chai,
     ".clinkL{animation:cl 4s ease-in-out infinite}.clinkR{animation:cr 4s ease-in-out infinite}"
     "@keyframes cl{0%,70%,100%{transform:none}82%{transform:translateX(27px) rotate(7deg)}}"
     "@keyframes cr{0%,70%,100%{transform:none}82%{transform:translateX(-27px) rotate(-7deg)}}"
     ".st1{animation:st 3s ease-in-out infinite}.st2{animation:st 3s ease-in-out -1.5s infinite}"
     "@keyframes st{0%,100%{opacity:.85;transform:none}50%{opacity:.25;transform:translateY(-6px)}}"),
    ("email", "Email", "Drop a letter", TOMATO, NIGHT, (MARIGOLD, CREAM), TEAL, CREAM, post,
     ".post{animation:po 4.5s ease-in infinite}@keyframes po{0%,45%{transform:none}62%,80%{transform:translateY(52px)}"
     "80.1%{transform:translateY(-70px)}100%{transform:none}}"),
    ("instagram", "Instagram", "Say cheese", PINK, TOMATO, (NIGHT, CREAM), mix(TEAL, NIGHT, 0.35), NIGHT, studio,
     ".flash{animation:fl 4s steps(1) infinite}@keyframes fl{0%,60%{opacity:1}62%{opacity:.1}66%{opacity:1}68%{opacity:.1}74%,100%{opacity:1}}"),
]


def draw():
    for key, name, caption, wall, sign, stripes, window, ink, scene, css in SHOPS:
        save("shop-" + key, W, H, front(name, caption, wall, sign, stripes, window, ink, scene()), css,
             "%s: %s" % (name, caption), wall, 14)


if __name__ == "__main__":
    draw()
