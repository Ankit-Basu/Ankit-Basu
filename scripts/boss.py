"""The boss fight: BYTE against The Voice Clone, which is what Pratirodh is being built to stop.

Pratirodh is a private repository, so nothing here says how it works."""
import profile as P
from kit import (CREAM, DEEP, MARIGOLD, NIGHT, TEAL, TOMATO, byte, circle, group, line, measure, mix, number, number_width,
                 poly, rect, save, text)

W, H, ROOF = 1200, 640, 486
SKY = mix(NIGHT, TOMATO, 0.34)


def clone():
    """A phone wearing somebody's smile. Origin is the middle of its feet."""
    b = [line("M-58 -60L-96 0M58 -60L96 0", DEEP, 24), rect(-122, -12, 52, 14, DEEP, 7), rect(70, -12, 52, 14, DEEP, 7)]
    b.append(group(line("M-100 -200L-160 -148L-214 -174", DEEP, 24) + line("M-214 -174l-30 -14M-214 -174l-32 8M-214 -174l-20 26", DEEP, 9),
                   cls="claw", extra='style="transform-origin:-100px -200px"'))
    b.append(line("M100 -210L172 -170L186 -232", DEEP, 24) + line("M186 -232l-18 -24M186 -232l4 -30M186 -232l24 -18", DEEP, 9))
    b.append(poly([(-92, -336), (-64, -398), (-40, -336)], DEEP) + poly([(92, -336), (64, -398), (40, -336)], DEEP))
    b.append(rect(-112, -346, 224, 300, DEEP, 30) + rect(-96, -324, 192, 250, TOMATO, 10) + rect(-26, -62, 52, 8, mix(DEEP, CREAM, 0.4), 4))
    b.append(text("Mummy", 0, -288, 32, CREAM, "d", "m") + text("is calling", 0, -264, 19, CREAM, anchor="m"))
    b.append(circle(-42, -210, 23, CREAM) + circle(42, -210, 23, CREAM) + circle(-36, -206, 10, DEEP) + circle(36, -206, 10, DEEP)
             + line("M-72 -246L-22 -228M72 -246L22 -228", DEEP, 11))
    bars = "".join(rect(-66 + i * 15, -140 - h / 2, 9, h, CREAM, 4.5, 'class="j%d" style="transform-origin:0 -140px"' % (i % 3))
                   for i, h in enumerate((16, 34, 54, 70, 42, 74, 50, 30, 18)))
    return "".join(b) + bars


def draw():
    out = [circle(892, 250, 215, mix(SKY, TOMATO, 0.28)), circle(892, 250, 150, mix(SKY, TOMATO, 0.5))]
    far = mix(SKY, DEEP, 0.5)
    out += [rect(x, ROOF - h, w, h, far) for x, w, h in ((0, 90, 80), (110, 60, 130), (190, 110, 60), (330, 70, 104), (560, 90, 74), (1060, 80, 150), (1150, 60, 96))]
    out.append(group(clone(), (892, ROOF), "loom"))

    bubble = rect(0, 0, 250, 78, CREAM, 14) + poly([(232, 24), (272, 40), (232, 56)], CREAM)
    bubble += text("Beta, it\u2019s urgent.", 22, 34, 23, NIGHT) + text("Send money now!", 22, 62, 23, TOMATO)
    out.append(group(bubble, (494, 180), "say"))

    bx, by = 330, ROOF - 120
    out.append(poly([(bx + 150, by + 52), (790, 300), (790, 400), (bx + 150, by + 68)], TEAL, 'class="beam" opacity=".55"'))
    out.append(byte(bx, by, 8, "fierce", ink=DEEP))
    shield = '<path fill="%s" d="M0 -46C18 -34 34 -34 42 -34C44 8 30 36 0 52C-30 36 -44 8 -42 -34C-34 -34 -18 -34 0 -46z"/>'
    out.append(group(shield % DEEP + '<g transform="scale(.82)">' + shield % MARIGOLD + "</g>" + line("M-14 2L-3 14L17 -12", DEEP, 8), (bx + 158, by + 62)))

    out.append(text("Boss fight: The Voice Clone", 50, 90, 60, CREAM, "d"))
    hp = 100 - P.PRATIRODH_DONE
    out.append(rect(50, 114, 420, 30, DEEP, 8) + rect(55, 119, 410 * hp / 100, 20, TOMATO, 5) + "".join(rect(55 + i * 41 - 1.5, 119, 3, 20, DEEP) for i in range(1, 10)))
    out.append(number(hp, 486, 139, 30, CREAM) + text("% health left", 486 + number_width(hp, 30) + 3, 138, 22, CREAM))
    out.append(text("It copies a family member\u2019s voice,", 52, 190, 23, CREAM) + text("calls, and asks for money.", 52, 219, 23, CREAM))

    out.append(rect(0, ROOF, W, H - ROOF, DEEP) + rect(0, ROOF, W, 9, mix(DEEP, CREAM, 0.35)))
    out.append(text("My answer is Pratirodh. It will listen to a call and say safe, fraud or unsure.", 50, ROOF + 54, 25, CREAM, fit=1100))
    x = 50
    for label, state in P.PRATIRODH_ROUNDS:
        colour, ink = {"Done": (TEAL, CREAM), "Now": (MARIGOLD, NIGHT), "Next": (mix(DEEP, CREAM, 0.22), CREAM)}[state]
        w = measure(label, 24) + measure(state, 20) + 62
        out.append(rect(x, ROOF + 82, w, 46, mix(DEEP, CREAM, 0.12), 9) + text(label, x + 18, ROOF + 113, 24, CREAM))
        sw = measure(state, 20) + 22
        out.append(rect(x + w - sw - 8, ROOF + 90, sw, 30, colour, 6) + text(state, x + w - 8 - sw / 2, ROOF + 112, 20, ink, anchor="m"))
        x += w + 18
    css = """
    .loom{animation:lo 5s ease-in-out infinite}@keyframes lo{0%,100%{transform:none}50%{transform:translateY(-9px)}}
    .claw{animation:cw 2.5s ease-in-out infinite}@keyframes cw{0%,100%{transform:none}50%{transform:rotate(-8deg)}}
    .j0,.j1,.j2{animation:jw .9s ease-in-out infinite}.j1{animation-delay:-.3s}.j2{animation-delay:-.6s}
    @keyframes jw{0%,100%{transform:scaleY(1)}50%{transform:scaleY(.3)}}
    .beam{animation:be 3s ease-in-out infinite}@keyframes be{0%,100%{opacity:.55}50%{opacity:.15}}
    .say{animation:sa 6s steps(1) infinite}@keyframes sa{0%,72%{opacity:1}73%,92%{opacity:0}93%{opacity:1}}
    """
    return save("boss", W, H, "".join(out), css, "Boss fight: The Voice Clone, a phone that copies a family member's voice and asks for "
                "money, against BYTE with a shield. %d%% health left. Ankit is building Pratirodh to say whether a call is safe, fraud or "
                "unsure." % hp, SKY)


if __name__ == "__main__":
    print(draw())
