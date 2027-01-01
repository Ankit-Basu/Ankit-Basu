"""Six project cards. Each is a building that acts out what the project does."""
from math import cos, pi, sin

from kit import (CREAM, DEEP, MARIGOLD, NIGHT, PINK, TEAL, TOMATO, WALK, circle, group, line, lines,
                 mix, n, person, poly, rect, save, squares, text)

W, H = 600, 440
LEAF = "#1E7F4F"


def words(name, rows, tech, ink):
    return (text(name, 30, 326, 56, ink, "d") + lines(rows, 31, 360, 23.5, ink, 1.2)
            + text(tech, 31, 418, 18.5, ink, fit=538))


# ------------------------------------------------------------ SheShield
def sheshield():
    """Street lamps come on one by one as she and her walker pass, until the door."""
    out = [circle(520, 54, 22, CREAM) + circle(529, 47, 20, NIGHT)]
    out += [circle(x, y, 2, CREAM) for x, y in ((40, 40), (130, 70), (214, 30), (300, 62), (384, 34), (452, 88))]
    far = mix(NIGHT, TEAL, 0.22)
    out += [rect(x, 236 - h, w, h, far) for x, w, h in ((0, 60, 90), (72, 50, 130), (150, 80, 74), (250, 44, 116), (316, 84, 92))]
    out.append(rect(452, 104, 148, 132, TOMATO) + rect(444, 92, 156, 14, CREAM))
    out += [rect(470 + c * 44, 118 + r * 34, 24, 20, MARIGOLD) for r in range(2) for c in range(3) if (r, c) != (1, 1)]
    out.append(rect(508, 166, 42, 70, DEEP) + rect(511, 169, 36, 67, MARIGOLD, 0, 'class="door"'))
    for i, x in enumerate((70, 176, 282, 388)):
        glow = poly([(x + 13, 86), (x + 31, 86), (x + 62, 236), (x - 18, 236)], MARIGOLD, 'opacity=".34"') + circle(x + 22, 86, 9, CREAM)
        out.append(line("M%d 236V82q0 -10 10 -10h12" % x, CREAM, 5) + group(glow, cls="lamp%d" % i))
    pair = person(0, 236, PINK, long_hair=True, walk=True, s=1.08) + person(36, 236, TEAL, legs=CREAM, walk=True, s=1.14)
    out.append(group(pair, (440, 0), "stroll") + rect(0, 236, W, 8, CREAM))
    css = WALK + """
    .stroll{animation:go 11s linear infinite}
    @keyframes go{0%{transform:translateX(-470px)}64%,100%{transform:none}}
    .door{animation:lt 11s steps(1) infinite}.lamp0{animation:l0 11s steps(1) infinite}
    .lamp1{animation:l1 11s steps(1) infinite}.lamp2{animation:l2 11s steps(1) infinite}
    .lamp3{animation:l3 11s steps(1) infinite}
    @keyframes l0{0%{opacity:.12}13%,100%{opacity:1}}@keyframes l1{0%{opacity:.12}27%,100%{opacity:1}}
    @keyframes l2{0%{opacity:.12}42%,100%{opacity:1}}@keyframes l3{0%{opacity:.12}56%,100%{opacity:1}}
    @keyframes lt{0%{opacity:0}63%,100%{opacity:1}}"""
    out.append(words("SheShield", ["SOS in one tap, without signing in, and a", "verified walker to see you home."],
                     "PHP, MySQL, React Native, Expo", CREAM))
    return save("card-sheshield", W, H, "".join(out), css, "SheShield: street lamps come on one by one as a woman "
                "and her walking companion head home", NIGHT, 14)


# ------------------------------------------------------------ Vyapaar
def vyapaar():
    """A shopping robot goes through nine gates. Each turns green, then the till rings."""
    out, css = [rect(26, 100, 351, 12, NIGHT, 3) + "".join(
        '<path fill="%s" d="M%d 112h33v4a16.5 16.5 0 0 0 -33 0z"/>' % (NIGHT, 45 + i * 40) for i in range(8))], ""
    for i in range(9):
        x = 38 + i * 40
        out.append(rect(x, 92, 7, 144, NIGHT) + circle(x + 3.5, 84, 11, NIGHT) + circle(x + 3.5, 84, 7, TOMATO)
                   + circle(x + 3.5, 84, 7.5, TEAL, 'class="g%d"' % i))
        css += (".g%d{animation:k%d 10s steps(1) infinite}@keyframes k%d{0%%{opacity:0}%d%%,100%%{opacity:1}}"
                % (i, i, i, 7 + i * 6))
    bot = (line("M0 -62V-74", NIGHT, 3) + circle(0, -77, 4, TOMATO) + rect(-19, -62, 38, 27, CREAM, 7) + rect(-13, -56, 26, 14, NIGHT, 4)
           + rect(-8, -52, 5, 6, MARIGOLD) + rect(3, -52, 5, 6, MARIGOLD) + rect(-15, -33, 30, 22, CREAM, 5)
           + rect(13, -30, 17, 20, TOMATO, 2) + line("M17 -30q4 -9 9 0", TOMATO, 2.5)
           + circle(-8, -6, 6, NIGHT) + circle(8, -6, 6, NIGHT))
    shop = (rect(432, 112, 150, 124, CREAM) + "".join(
        '<path fill="%s" d="M%d 84h27v26a13.5 13.5 0 0 1 -27 0z"/>' % ((TOMATO, CREAM)[i % 2], 426 + i * 27) for i in range(6))
        + "".join(rect(446 + c * 25, 138 + r * 30, 15, 20, k, 2) for r in range(2) for c, k in enumerate((TEAL, TOMATO, PINK, NIGHT, TEAL)))
        + "".join(rect(442, 158 + r * 30, 130, 4, NIGHT) for r in range(2)) + rect(426, 200, 162, 36, NIGHT, 3))
    paid = group(rect(-50, -25, 100, 50, TEAL, 8) + text("Paid", 0, 14, 40, CREAM, "d", "m"), cls="paid")
    out += [shop, group(bot, (410, 236), "roll"), group(paid, (506, 218)), rect(0, 236, W, 8, NIGHT)]
    css += """.roll{animation:ro 10s linear infinite}@keyframes ro{0%{transform:translateX(-390px)}62%,100%{transform:none}}
    .paid{animation:pd 10s cubic-bezier(.3,1.6,.6,1) infinite}@keyframes pd{0%,66%{transform:scale(0)}70%,100%{transform:scale(1)}}"""
    out.append(words("Vyapaar", ["An AI agent can shop here, once it proves", "a person agreed and passes nine checks."],
                     "Python, FastAPI, Next.js, Razorpay test mode", NIGHT))
    return save("card-vyapaar", W, H, "".join(out), css, "Vyapaar: a robot shopper passes nine gates that turn green "
                "one by one before the shop takes its payment", MARIGOLD, 14)


# ------------------------------------------------------------ KrishiVaani
def krishivaani():
    """A phone checks a sick plant, speaks the cure, and the leaves turn green."""
    out = [circle(70, 64, 34, MARIGOLD)]
    soil = mix(LEAF, NIGHT, 0.45)
    out.append('<path fill="%s" d="M0 210Q300 170 600 210V244H0z"/>' % mix(LEAF, MARIGOLD, 0.25))
    out += [line("M300 190L%d 244" % x, soil, 4) for x in range(-60, 700, 84)]
    fresh, sick = mix(LEAF, CREAM, 0.55), "#D9A521"
    leaves = [(-58, -66, -38), (58, -66, 38), (-66, -112, -62), (66, -112, 62), (-34, -150, -28), (34, -150, 28)]
    shape = "M0 26C-26 8 -22 -26 0 -44C22 -26 26 8 0 26z"
    plant = line("M0 0V-140M0 -50L-46 -62M0 -50L46 -62M0 -90L-46 -106M0 -90L46 -106M0 -130L-24 -142M0 -130L24 -142", soil, 7)
    for x, y, a in leaves:
        plant += '<path transform="translate(%d %d) rotate(%d)" fill="%s" d="%s"/>' % (x, y, a, fresh, shape)
    spots = ""
    for i, (x, y, a) in enumerate(leaves):
        spots += ('<g transform="translate(%d %d) rotate(%d)"><path fill="%s" d="%s"/>%s%s%s</g>'
                  % (x, y, a, sick, shape, circle(-7, -8, 5, "#7A4A1C"), circle(6, 3, 6, "#7A4A1C"), circle(4, -22, 4, "#7A4A1C")))
    out.append(group(plant + group(spots, cls="sick"), (214, 232)))
    out.append('<path fill="%s" d="M150 232h128l-14 12h-100z"/>' % soil)
    out.append(group(rect(112, 40, 204, 5, CREAM, 2), cls="scan"))
    out.append(line("M112 62V36H138M290 36H316V62M316 196V222H290M138 222H112V196", CREAM, 6))
    mini = '<g transform="translate(0 -8) scale(.95)"><path fill="%s" d="%s"/></g>' % (fresh, shape)
    phone = (rect(-46, -92, 92, 176, NIGHT, 14) + rect(-38, -78, 76, 140, CREAM, 4) + mini + rect(-26, 32, 52, 7, TEAL, 3)
             + rect(-26, 45, 36, 7, mix(CREAM, NIGHT, 0.3), 3) + circle(0, 73, 5, CREAM))
    out.append(group(phone, (432, 128)))
    for i, r in enumerate((20, 38, 56)):
        out.append(line("M%s %sA%d %d 0 0 1 %s %s" % (n(494 + r * 0.6), n(104 - r * 0.8), r, r, n(494 + r * 0.6), n(104 + r * 0.8)),
                        CREAM, 7, 'class="v%d"' % i))
    css = """
    .scan{animation:sc 8s ease-in-out infinite}@keyframes sc{0%{transform:none}28%{transform:translateY(174px)}56%,100%{transform:none}}
    .sick{opacity:0;animation:si 8s ease-in-out infinite}@keyframes si{0%,52%{opacity:1}66%,94%{opacity:0}100%{opacity:1}}
    .v0,.v1,.v2{animation:vo 1.6s ease-in-out infinite}.v1{animation-delay:-1.35s}.v2{animation-delay:-1.1s}
    @keyframes vo{0%,100%{opacity:1}50%{opacity:.2}}"""
    out.append(words("KrishiVaani", ["Farmers photograph a sick leaf and hear", "what to do, in any of 13 languages."],
                     "Python, Flask, PyTorch, ONNX Runtime", CREAM))
    return save("card-krishivaani", W, H, "".join(out), css, "KrishiVaani: a phone scans a sick plant, speaks the cure, "
                "and the leaves turn green", LEAF, 14)


# ------------------------------------------------------------ BookMyCampus
def bookmycampus():
    """Every window is a room. Red is taken, green is free, and no-shows turn green again."""
    wall = PINK
    out = [rect(0, 0, W, 236, mix(CREAM, TEAL, 0.16)), circle(528, 50, 24, MARIGOLD)]
    out.append(rect(84, 84, 432, 152, wall) + poly([(222, 84), (300, 34), (378, 84)], NIGHT) + rect(74, 78, 452, 10, NIGHT)
               + circle(300, 64, 11, CREAM) + line("M300 64V57M300 64H305", NIGHT, 2.5))
    rooms, css = [], ""
    taken = {(0, 1), (0, 4), (0, 6), (1, 0), (1, 2), (1, 7), (2, 1), (2, 6)}
    flips = {(0, 1): 0, (1, 7): 1, (2, 6): 2, (1, 2): 3}
    for r in range(3):
        for c in range(8):
            if r == 2 and c in (3, 4, 5):
                continue
            x, y = 100 + c * 51.5, 98 + r * 44
            rooms.append(rect(x, y, 38, 30, NIGHT, 3) + rect(x + 3, y + 3, 32, 24, TEAL, 2))
            if (r, c) in taken:
                cls = 'class="f%d"' % flips[(r, c)] if (r, c) in flips else ""
                rooms.append(rect(x + 3, y + 3, 32, 24, TOMATO, 2, cls))
    out += rooms
    out.append(rect(270, 182, 60, 54, NIGHT) + rect(274, 186, 25, 50, CREAM) + group(rect(301, 186, 25, 50, CREAM), cls="open",
               extra='style="transform-origin:326px 0"'))
    qr = [(0, 0), (1, 0), (2, 0), (0, 1), (2, 1), (0, 2), (1, 2), (2, 2), (4, 0), (4, 2), (3, 3), (1, 4), (4, 4), (0, 4), (2, 3)]
    out.append(rect(350, 182, 42, 42, CREAM, 4) + squares(qr, 6.6, NIGHT, 354.5, 186.5))
    out.append(group(person(0, 236, TOMATO, s=1.02) + rect(8, 196, 11, 17, NIGHT, 2) + rect(10, 198, 7, 12, MARIGOLD), (246, 0), "come"))
    out.append(rect(0, 236, W, 8, NIGHT))
    for i in range(4):
        css += ".f%d{animation:fp 9s steps(1) %ss infinite}" % (i, -i * 2.2)
    css += """@keyframes fp{0%,46%{opacity:1}46.1%,96%{opacity:0}100%{opacity:1}}
    .come{animation:co 9s ease-in-out infinite}@keyframes co{0%{transform:translateX(-300px)}35%,100%{transform:none}}
    .open{animation:op 9s ease-in-out infinite}@keyframes op{0%,42%{transform:none}52%,88%{transform:scaleX(.15)}100%{transform:none}}"""
    out.append(words("BookMyCampus", ["Book a free lab and scan in at the door.", "If nobody shows up, the room opens again."],
                     "Django, PostgreSQL, React", NIGHT))
    return save("card-bookmycampus", W, H, "".join(out), css, "BookMyCampus: a college where every window is a room, red "
                "when taken and green when free, and a student scans in at the door", CREAM, 14)


# ------------------------------------------------------------ TimedInk
def timedink():
    """The post office loses power. The clock keeps time and the letters still leave."""
    out = [rect(0, 0, W, 236, mix(TEAL, NIGHT, 0.15))]
    out += [rect(x, 236 - h, w, h, mix(TEAL, NIGHT, 0.38)) for x, w, h in ((0, 70, 90), (330, 70, 70), (420, 54, 110), (500, 100, 64))]
    out.append(rect(52, 130, 250, 106, CREAM) + rect(44, 122, 266, 12, TOMATO))
    out.append(rect(116, 52, 120, 184, CREAM) + poly([(104, 54), (176, 12), (248, 54)], TOMATO) + rect(106, 50, 140, 8, NIGHT))
    dial = circle(176, 104, 40, NIGHT) + circle(176, 104, 33, CREAM)
    for a in range(12):
        dial += circle(176 + 27 * cos(a * pi / 6), 104 + 27 * sin(a * pi / 6), 2.3, NIGHT)
    hands = (group(line("M176 104V84", NIGHT, 6), cls="hour", extra='style="transform-origin:176px 104px"')
             + group(line("M176 104V77", TOMATO, 4), cls="minute", extra='style="transform-origin:176px 104px"') + circle(176, 104, 4.5, NIGHT))
    out.append(dial + hands)
    panes = "".join(rect(x, 158, 26, 34, MARIGOLD) for x in (64, 260)) + rect(146, 150, 60, 20, MARIGOLD, 3)
    out.append("".join(rect(x, 158, 26, 34, NIGHT) for x in (64, 260)) + rect(146, 150, 60, 20, NIGHT, 3) + group(panes, cls="power"))
    out.append(rect(146, 184, 60, 52, NIGHT) + rect(152, 190, 48, 46, TEAL))
    bolt = poly([(34, 20), (64, 20), (48, 58), (68, 58), (26, 118), (38, 72), (20, 72)], MARIGOLD)
    out.append(group(bolt, cls="bolt"))
    out.append(line("M310 176C400 176 430 96 610 78", CREAM, 3, 'stroke-dasharray="2 12"'))
    env = rect(-25, -16, 50, 33, CREAM, 3) + line("M-23 -13L0 4L23 -13", NIGHT, 3) + circle(16, 9, 4, TOMATO)
    for i, (x, y, rot) in enumerate(((366, 166, -12), (446, 126, -22), (536, 92, -12))):
        out.append('<g transform="translate(%d %d) rotate(%d)">%s</g>' % (x, y, rot, group(env, cls="e%d" % i)))
    out.append(rect(0, 236, W, 8, NIGHT))
    css = """
    .minute{animation:tu 6s linear infinite}.hour{animation:tu 72s linear infinite}@keyframes tu{to{transform:rotate(360deg)}}
    .power{animation:pw 9s steps(1) infinite}@keyframes pw{0%,40%{opacity:1}41%{opacity:0}43%{opacity:1}44%,62%{opacity:0}63%{opacity:1}64%{opacity:0}66%,100%{opacity:1}}
    .bolt{opacity:0;animation:bo 9s steps(1) infinite}@keyframes bo{0%,39%{opacity:0}40%{opacity:1}42%{opacity:0}43%{opacity:1}46%,100%{opacity:0}}
    .e0,.e1,.e2{animation:en 2s linear infinite}@keyframes en{0%{transform:translateX(-34px)}100%{transform:translateX(44px)}}"""
    out.append(words("TimedInk", ["Emails that leave on time, even if the", "server restarts or the queue is wiped."],
                     "TypeScript, BullMQ, Redis, MySQL", NIGHT))
    return save("card-timedink", W, H, "".join(out), css, "TimedInk: lightning cuts the power at a post office, but the "
                "clock keeps going and letters still leave on time", PINK, 14)


# ------------------------------------------------------------ Hirehearsal
def hirehearsal():
    """A theatre: the curtain opens, Ora asks, and the three score lamps fill."""
    dark = mix(TOMATO, NIGHT, 0.62)
    out = [rect(60, 30, 480, 206, dark)]
    out.append(poly([(214, 30), (254, 30), (316, 222), (146, 222)], MARIGOLD, 'opacity=".3"'))
    out.append('<ellipse cx="231" cy="222" rx="86" ry="12" fill="%s" opacity=".5"/>' % MARIGOLD)
    out.append(rect(206, 174, 50, 8, NIGHT, 3) + rect(210, 182, 6, 40, NIGHT) + rect(246, 182, 6, 40, NIGHT) + rect(250, 138, 7, 44, NIGHT, 3))
    out.append(person(231, 220, TEAL, legs=CREAM, s=1.24))
    out.append(line("M276 222V166L262 158", CREAM, 4) + circle(260, 156, 7, CREAM))
    out.append(circle(412, 128, 44, NIGHT) + circle(412, 128, 35, TEAL))
    for i, h in enumerate((14, 30, 42, 26, 12)):
        out.append(rect(412 - 23 + i * 10, 128 - h / 2, 6, h, CREAM, 3, 'class="o%d" style="transform-origin:0 128px"' % (i % 3)))
    for i in range(3):
        x = 360 + i * 52
        out.append(circle(x, 198, 13, NIGHT) + circle(x, 198, 9.5, MARIGOLD, 'class="m%d"' % i))
    fold = "".join(rect(i * 20, 30, 10, 206, mix(PINK, TOMATO, 0.35)) for i in range(12))
    out.append(group(rect(0, 30, 240, 206, PINK) + fold, (60, 0, ), "cl", 'style="transform-origin:0 0"'))
    out.append(group('<g transform="scale(-1 1)">' + rect(0, 30, 240, 206, PINK) + fold + "</g>", (540, 0), "cr", 'style="transform-origin:0 0"'))
    out.append(rect(0, 0, 60, 236, TOMATO) + rect(540, 0, 60, 236, TOMATO) + rect(44, 24, 16, 212, CREAM) + rect(540, 24, 16, 212, CREAM))
    for i in range(12):
        out.append('<path fill="%s" d="M%d 26h42v22a21 21 0 0 1 -42 0z"/>' % ((CREAM, MARIGOLD)[i % 2], 48 + i * 42))
    out.append(rect(36, 12, 528, 18, NIGHT, 4) + "".join(circle(52 + i * 31, 21, 4, (MARIGOLD, CREAM)[i % 2], 'class="b%d"' % (i % 2)) for i in range(17)))
    out.append(rect(0, 236, W, 8, NIGHT))
    css = """
    .cl,.cr{transform:scaleX(.2);animation:cu 10s ease-in-out infinite}
    @keyframes cu{0%,4%{transform:scaleX(1)}22%,92%{transform:scaleX(.2)}100%{transform:scaleX(1)}}
    .o0,.o1,.o2{animation:ov 1.1s ease-in-out infinite}.o1{animation-delay:-.4s}.o2{animation-delay:-.75s}
    @keyframes ov{0%,100%{transform:scaleY(1)}50%{transform:scaleY(.35)}}
    .m0{animation:a0 10s steps(1) infinite}.m1{animation:a1 10s steps(1) infinite}.m2{animation:a2 10s steps(1) infinite}
    @keyframes a0{0%{opacity:0}50%,100%{opacity:1}}@keyframes a1{0%{opacity:0}60%,100%{opacity:1}}@keyframes a2{0%{opacity:0}70%,100%{opacity:1}}
    .b0{animation:bl 1.4s steps(1) infinite}.b1{animation:bl 1.4s steps(1) -.7s infinite}@keyframes bl{0%{opacity:1}50%{opacity:.35}}"""
    out.append(words("Hirehearsal", ["Rehearse the interview out loud with Ora,", "an AI that scores every answer you give."],
                     "Next.js, Java, Spring Boot, PostgreSQL", CREAM))
    return save("card-hirehearsal", W, H, "".join(out), css, "Hirehearsal: a theatre curtain opens on a candidate, and an "
                "AI interviewer lights up three score lamps", TOMATO, 14)


def draw():
    return [f() for f in (sheshield, vyapaar, krishivaani, bookmycampus, timedink, hirehearsal)]


if __name__ == "__main__":
    print(draw())
