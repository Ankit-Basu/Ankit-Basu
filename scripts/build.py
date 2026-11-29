"""
Render every SVG panel of the profile README.

    python scripts/fetch_stats.py   # refresh data/stats.json from the GitHub API
    python scripts/build.py         # redraw the panels from that data

Layout lives here, wording lives in profile.py, numbers live in data/stats.json.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import profile as P  # noqa: E402
from design import (SIG, RAMP, LIME,  # noqa: E402
                    BG0, BG2, INK, DIM, FAINT, CREAM, ROSE, MINT, VIOLET,
                    RARITY, esc, rr, card, chip_row, xpbar, ring, page,
                    section_header, uid, ev, lighten)
from icons import icon  # noqa: E402
import story  # noqa: E402
import arcade  # noqa: E402
import game  # noqa: E402
import chapters  # noqa: E402
import buttons  # noqa: E402
import viz  # noqa: E402
from design import sticker, brut, INKK  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W = 1200
PAD = 46

LANG_COLORS = {
    "Python": "#3572A5", "JavaScript": "#f1e05a", "TypeScript": "#3178c6",
    "Java": "#b07219", "C++": "#f34b7d", "C": "#555555", "C#": "#178600",
    "HTML": "#e34c26", "CSS": "#563d7c", "SCSS": "#c6538c", "PHP": "#4F5D95",
    "Blade": "#f7523f", "Shell": "#89e051", "Go": "#00ADD8", "Rust": "#dea584",
    "Kotlin": "#A97BFF", "Swift": "#F05138", "Ruby": "#701516", "Dart": "#00B4AB",
    "Vue": "#41b883", "Jupyter Notebook": "#DA5B0B", "Dockerfile": "#384d54",
}

TIERS = [(3000, "GRANDMASTER"), (1500, "ARCHITECT"), (700, "ENGINEER"),
         (250, "BUILDER"), (0, "INITIATE")]


def load():
    p = os.path.join(ROOT, "data", "stats.json")
    if not os.path.exists(p):
        raise SystemExit("data/stats.json missing - run scripts/fetch_stats.py first")
    return json.load(open(p, encoding="utf-8"))


def fmt(n):
    return "-" if n is None else format(int(n), ",")


def write(name, svg):
    path = os.path.join(ROOT, name)
    with open(path, "w", encoding="utf-8") as f:
        f.write(svg)
    print("  %-16s %6.1f KB" % (name, len(svg) / 1024.0))


# ================================================================ loadout
def build_loadout():
    """How sharp each skill is, plus certifications.

    Credentials (CGPA, LeetCode, hackathons) live in the Trophy Hall and the
    tool list lives in the tech tree right below this panel, so neither is
    repeated here."""
    s = "l"
    body = [section_header(s, PAD, 62, "PLAYER LOADOUT", "How sharp each skill is")]

    body.append('<g class="ev2">')
    body.append(card(s, PAD, 112, W - 2 * PAD, 156, r=20, tint=VIOLET, tint_op=0.08))
    colw = (W - 2 * PAD - 52 - 60) / 2.0
    for i, (label, pct, col) in enumerate(P.PROFICIENCY):
        cx = PAD + 26 + (i % 2) * (colw + 60)
        y = 160 + (i // 2) * 62
        body.append(f'<text x="{cx}" y="{y}" font-size="13" font-weight="600" fill="{INK}">{esc(label)}</text>')
        body.append(f'<text class="mono" x="{cx + colw}" y="{y}" text-anchor="end" font-size="11" '
                    f'font-weight="700" fill="{col}">{pct}%</text>')
        body.append(xpbar(s, cx, y + 12, colw, pct, col, h=5, delay=0.6 + i * 0.14, track=0.08))
    body.append("</g>")

    # certifications
    body.append('<g class="ev4">')
    body.append(card(s, PAD, 292, W - 2 * PAD, 46, r=15, tint=MINT, tint_op=0.08, shadow=False))
    body.append(icon("medal", PAD + 22, 304, 21, MINT, 1.7, 0.9))
    body.append(f'<text class="mono" x="{PAD + 54}" y="320" font-size="10" letter-spacing="2.4" '
                f'fill="{MINT}" fill-opacity="0.9" font-weight="600">CERTIFIED</text>')
    cx = PAD + 150
    for i, (issuer, title) in enumerate(P.CERTS):
        if i:
            body.append(f'<circle cx="{cx - 16}" cy="317" r="1.6" fill="{FAINT}"/>')
        body.append(f'<text x="{cx}" y="321" font-size="11.6">'
                    f'<tspan fill="{CREAM}" font-weight="600">{esc(issuer)}</tspan>'
                    f'<tspan fill="{DIM}">  {esc(title)}</tspan></text>')
        cx += int((len(issuer) + len(title)) * 6.4) + 44
    body.append("</g>")
    return page(s, W, 366, "", "\n  ".join(body), None)


# ================================================================ stats
def build_stats(d):
    s = "s"
    body = [section_header(s, PAD, 62, "LIVE TELEMETRY", "GitHub Activity & Reach", MINT)]

    # sync badge
    body.append(f"""<g class="ev1">
    {card(s, 900, 40, 254, 30, r=15, tint=MINT, tint_op=0.14, shadow=False)}
    <circle cx="922" cy="55" r="3.8" fill="{MINT}"><animate attributeName="opacity"
            values="1;.25;1" dur="1.9s" repeatCount="indefinite"/></circle>
    <text class="mono" x="936" y="59" font-size="9.4" letter-spacing="1.5" fill="{DIM}">
      SYNCED {esc(d.get('synced_at', ''))}</text>
  </g>""")

    tiles = [("pulse", fmt(d.get("total_contributions")), "TOTAL CONTRIBUTIONS",
              "since " + d["created_at"][:7], SIG),
             ("flame", fmt(d.get("longest")), "LONGEST STREAK", "consecutive days", SIG),
             ("repo", fmt(d["repos"]), "PUBLIC REPOSITORIES", "%s forks" % d["forks"], SIG),
             ("star", fmt(d["stars"]), "STARS EARNED", "%s followers" % d["followers"], SIG)]
    tw, gap = 262, 20
    for i, (ic, val, lab, sub, col) in enumerate(tiles):
        x = PAD + i * (tw + gap)
        body.append(f'<g class="{ev(1 + i)}">')
        body.append(card(s, x, 116, tw, 118, r=18, tint=col, tint_op=0.16,
                         sheen=True, sheen_delay=i * 0.7))
        body.append(icon(ic, x + 22, 138, 22, col, 1.8, 0.9))
        body.append(f'<text class="sans" x="{x + 22}" y="{194}" font-size="38" font-weight="800" '
                    f'fill="{INK}" letter-spacing="-1.4">{val}</text>')
        body.append(f'<text class="mono" x="{x + 22}" y="{214}" font-size="9.2" letter-spacing="1.9" '
                    f'fill="{col}" fill-opacity="0.9" font-weight="600">{esc(lab)}</text>')
        body.append(f'<text class="mono" x="{x + tw - 22}" y="{155}" text-anchor="end" '
                    f'font-size="9.6" fill="{DIM}" fill-opacity="0.85">{esc(sub)}</text>')
        body.append("</g>")

    # -- a full year of contributions, edge to edge. Languages moved to their
    #    own panel (the orbit), so this card is all calendar.
    body.append('<g class="ev5">')
    body.append(card(s, PAD, 258, W - 2 * PAD, 180, r=14, tint=SIG))
    cal = d.get("calendar") or []
    weeks = 52
    recent = cal[-weeks * 7:]
    peak = max([n for _, n in recent] or [1]) or 1
    # quartiles of the active days, so one huge day can't flatten the grid
    active = sorted(n for _, n in recent if n > 0)
    cuts = [active[int(len(active) * q)] for q in (0.25, 0.5, 0.75)] if active else [1, 2, 3]
    body.append(f'<text class="mono" x="{PAD + 24}" y="286" font-size="10.5" letter-spacing="2.4" '
                f'fill="{SIG}" font-weight="600">CONTRIBUTION HEATMAP &#183; LAST 52 WEEKS</text>')
    body.append(f'<text class="mono" x="{W - PAD - 24}" y="286" text-anchor="end" font-size="10" '
                f'fill="{DIM}">PEAK {peak}/DAY</text>')
    step = (W - 2 * PAD - 48) / weeks
    cell = step - 3.2
    fills = ["#ffffff"] + RAMP
    ops = [0.05, 1, 1, 1, 1]
    for idx, (day, n) in enumerate(recent):
        cx = PAD + 24 + (idx // 7) * step
        cy = 300 + (idx % 7) * step
        lvl = 0 if n == 0 else 1 + sum(1 for c in cuts if n > c)
        body.append(f'<rect x="{cx:.1f}" y="{cy:.1f}" width="{cell:.1f}" height="{cell:.1f}" rx="2.5" '
                    f'fill="{fills[lvl]}" fill-opacity="{ops[lvl]}" class="{ev(6 + idx // 14)}"/>')
    body.append("</g>")

    body.append(f'<text class="mono" x="{W // 2}" y="462" text-anchor="middle" font-size="9.6" '
                f'letter-spacing="1.6" fill="{FAINT}">'
                f'PULLED STRAIGHT FROM THE GITHUB API &#183; REBUILT DAILY BY GITHUB ACTIONS</text>')

    blobs = [(200, 180, 250, MINT, 0.20, "drift"),
             (700, 380, 250, CREAM, 0.18, "drift2"),
             (1050, 200, 230, VIOLET, 0.20, "drift3")]
    return page(s, W, 480, "", "\n  ".join(body), blobs)


# ================================================================ trophies
def build_trophies(d):
    s = "t"
    css = """
    @keyframes halo{0%,100%{opacity:.20}50%{opacity:.55}}
    """
    body = [section_header(s, PAD, 62, "UNLOCKED", "Achievements & milestones", VIOLET)]

    tw, gap = 262, 20
    for i, (ic, title, sub, val, unit, col) in enumerate(P.TROPHIES):
        x = PAD + i * (tw + gap)
        cx = x + tw // 2
        body.append(f'<g class="{ev(1 + i)}">')
        body.append(card(s, x, 112, tw, 196, r=20, tint=col, tint_op=0.18,
                         sheen=True, sheen_delay=i * 0.85))
        # medallion
        body.append(f'<circle cx="{cx}" cy="158" r="30" fill="{col}" fill-opacity="0.09" '
                    f'stroke="{col}" stroke-opacity="0.38" stroke-width="1.3"/>')
        body.append(f'<circle cx="{cx}" cy="158" r="35" fill="none" stroke="{col}" '
                    f'stroke-width="1" stroke-opacity="0.3" stroke-dasharray="3 7" '
                    f'style="animation:halo 3.6s ease-in-out {i * 0.35}s infinite"/>')
        body.append(icon(ic, cx - 14, 144, 28, col, 1.6, 1.0))
        body.append(f'<text class="sans" x="{cx}" y="{206}" text-anchor="middle" font-size="15.5" '
                    f'font-weight="700" fill="{INK}">{esc(title)}</text>')
        body.append(f'<text x="{cx}" y="{225}" text-anchor="middle" font-size="10.8" '
                    f'fill="{DIM}">{esc(sub)}</text>')
        body.append(f'<rect x="{x + 42}" y="238" width="{tw - 84}" height="1" fill="#ffffff" opacity="0.09"/>')
        body.append(f'<text class="sans" x="{cx}" y="{278}" text-anchor="middle" font-size="30" '
                    f'font-weight="800" fill="{col}" letter-spacing="-1">{esc(val)}</text>')
        body.append(f'<text class="mono" x="{cx}" y="{294}" text-anchor="middle" font-size="8.8" '
                    f'letter-spacing="2.2" fill="{DIM}">{esc(unit)}</text>')
        body.append("</g>")

    # -- achievement toasts: slide in, hold, slide out, one after another.
    # Resting state is the first toast, fully shown.
    stars = {r["name"]: r["stars"] for r in d.get("top_repos", [])}
    toasts = [("flame", "%s-day streak" % fmt(d.get("longest")), "Longest run without missing a day", MINT),
              ("star", "SheShield hit %s stars" % stars.get("SheShield", d["stars"]), "Most-starred build", CREAM),
              ("pulse", "%s contributions" % fmt(d.get("total_contributions")), "And still counting", ROSE)]
    T, n = 15.0, len(toasts)
    slot = 100.0 / n
    tx, ty, tw, th = 806, 30, 348, 58
    for k, (ic, name, sub, col) in enumerate(toasts):
        a = k * slot
        css += ("@keyframes tst%d{0%%,%.2f%%{transform:translateX(40px);opacity:0}"
                "%.2f%%,%.2f%%{transform:translateX(0);opacity:1}%.2f%%,100%%{transform:translateX(40px);opacity:0}}"
                ".tst%d{animation:tst%d %.0fs cubic-bezier(.22,1,.36,1) infinite}\n"
                % (k, a, a + 3, a + slot - 3, a + slot, k, k, T))
        body.append(f'<g class="tst{k}" opacity="{1 if k == 0 else 0}">'
                    f'{brut(tx, ty, tw, th, BG2, col, r=29, off=4, bw=2.4)}'
                    f'<circle cx="{tx + 29}" cy="{ty + 29}" r="19" fill="{col}"/>'
                    f'{icon(ic, tx + 19, ty + 19, 20, INKK, 2.2, 1)}'
                    f'<text class="mono" x="{tx + 60}" y="{ty + 24}" font-size="9" letter-spacing="2" '
                    f'fill="{col}" font-weight="700">ACHIEVEMENT UNLOCKED</text>'
                    f'<text class="sans" x="{tx + 60}" y="{ty + 45}" font-size="15" font-weight="700" '
                    f'fill="{INK}">{esc(name)}</text></g>')

    return page(s, W, 336, css, "\n  ".join(body), None)


# ================================================================ quest log
def build_questlog():
    s = "q"
    prompt = "cat now_building.md"
    css = """
    @keyframes type{0%,22%{width:0}100%{width:176px}}
    .tyw{animation:type 2.4s steps(22,end);}
    @keyframes scan{0%{transform:translateY(-40px)}100%{transform:translateY(320px)}}
    """

    body = [card(s, 40, 40, 1120, 296, r=22, tint=MINT, tint_op=0.09)]

    # window chrome
    for i, c in enumerate(["#ff5f57", "#febc2e", "#28c840"]):
        body.append(f'<circle cx="{72 + i * 20}" cy="72" r="5.5" fill="{c}" opacity="0.9"/>')
    body.append(f'<text class="mono" x="600" y="76" text-anchor="middle" font-size="11.2" '
                f'letter-spacing="1.2" fill="{DIM}">ankit@system: ~/production</text>')
    body.append(f'<text class="mono" x="1128" y="76" text-anchor="end" font-size="9.6" '
                f'letter-spacing="1.6" fill="{MINT}" fill-opacity="0.8">&#9679; LIVE</text>')
    body.append('<rect x="40" y="94" width="1120" height="1" fill="#ffffff" opacity="0.09"/>')

    # prompt with typing reveal
    cid = uid("ty")
    body.append(f"""<g>
    <text class="mono" x="72" y="128" font-size="12.8">
      <tspan fill="{MINT}">ankit@system</tspan><tspan fill="{DIM}">:</tspan
      ><tspan fill="{VIOLET}">~/production</tspan><tspan fill="{DIM}">$ </tspan></text>
    <clipPath id="{cid}"><rect class="tyw" x="280" y="112" width="176" height="24"/></clipPath>
    <text class="mono" x="280" y="128" font-size="12.8" fill="{CREAM}"
          clip-path="url(#{cid})">{prompt}</text>
  </g>""")

    for i, (title, desc, pct, col) in enumerate(P.QUESTS):
        y = 172 + i * 34
        body.append(f'<g class="{ev(9 + i)}">')
        body.append(f'<text class="mono" x="72" y="{y}" font-size="12.4" fill="{col}" '
                    f'font-weight="600">&#9656; {esc(title)}</text>')
        body.append(f'<text x="268" y="{y}" font-size="11.6" fill="{DIM}">{esc(desc)}</text>')
        body.append(xpbar(s, 800, y - 9, 250, pct, col, h=6, delay=1.8 + i * 0.14, track=0.09))
        body.append(f'<text class="mono" x="1128" y="{y}" text-anchor="end" font-size="11" '
                    f'font-weight="700" fill="{col}">{pct}%</text>')
        body.append("</g>")

    body.append(f'<text class="mono" x="72" y="316" font-size="12.8">'
                f'<tspan fill="{MINT}">ankit@system</tspan><tspan fill="{DIM}">:</tspan>'
                f'<tspan fill="{VIOLET}">~/production</tspan><tspan fill="{DIM}">$</tspan>'
                f'<tspan fill="{CREAM}" style="animation:blink 1.1s steps(1) infinite"> &#9646;</tspan></text>')

    # CRT scanline
    scid = uid("sc")
    body.append(f'<clipPath id="{scid}"><path d="{rr(40, 40, 1120, 296, 22)}"/></clipPath>'
                f'<g clip-path="url(#{scid})" opacity="0.5">'
                f'<rect x="40" y="40" width="1120" height="34" fill="url(#sheen_{s})" '
                f'style="animation:scan 7s linear infinite"/></g>')

    # currently learning
    body.append('<g class="ev21">')
    body.append(card(s, 40, 352, 1120, 44, r=15, tint=VIOLET, tint_op=0.08, shadow=False))
    body.append(icon("cpu", 66, 364, 20, VIOLET, 1.7, 0.9))
    body.append(f'<text class="mono" x="98" y="379" font-size="10" letter-spacing="2.4" '
                f'fill="{VIOLET}" fill-opacity="0.9" font-weight="600">LEVELLING UP</text>')
    row, _ = chip_row(s, 240, 363, P.LEARNING, cols=[CREAM, ROSE, MINT, VIOLET],
                      gap=8, fs=10.8, h=22)
    body.append(row)
    body.append("</g>")

    blobs = [(240, 150, 240, MINT, 0.18, "drift"),
             (820, 260, 250, VIOLET, 0.20, "drift2")]
    return page(s, W, 416, css, "\n  ".join(body), blobs)


# ================================================================ footer
def build_footer():
    """The closing card: motto, quote, location and a quiet sign-off. The
    socials are not drawn here - they are real, clickable buttons in the
    README right under this panel, and drawing them twice read as clutter."""
    s = "f"
    body = [f'<g class="ev2">']
    body.append(f'<text class="mono" x="{W // 2}" y="66" text-anchor="middle" font-size="12" '
                f'letter-spacing="5.6" fill="{CREAM}" font-weight="600">{esc(P.MOTTO)}</text>')
    body.append(f'<rect x="{W // 2 - 190}" y="80" width="380" height="1" fill="url(#spec_{s})"/>')
    body.append(f'<text x="{W // 2}" y="112" text-anchor="middle" font-size="15" '
                f'font-style="italic" fill="{DIM}">&#8220;{esc(P.QUOTE)}&#8221;</text>')
    body.append("</g>")
    st, stw = sticker(0, 0, "TO BE CONTINUED", CREAM, fs=10, h=26)
    body.append('<g class="ev4" transform="translate(%d 164)"><g style="animation:breathe2 3s ease-in-out infinite">%s</g></g>'
                % (W // 2 - stw // 2, st))
    css = "@keyframes breathe2{0%,100%{opacity:1}50%{opacity:.6}}"
    return page(s, W, 214, css, "\n  ".join(body), None, use_particles=10)


# ================================================================ main
def main():
    d = load()
    print("building panels from data synced %s" % d.get("synced_at"))
    write("banner.svg", story.build_hero(d))
    write("hud.svg", game.build_hud(d))
    write("marquee.svg", arcade.build_marquee())
    write("marquee2.svg", arcade.build_marquee(flip=True))
    write("credits.svg", arcade.build_credits(d))
    for i in range(len(P.CHAPTERS)):
        write("chapter%d.svg" % (i + 1), chapters.build_chapter(i, d))
    write("timeline.svg", story.build_timeline())
    write("loadout.svg", build_loadout())
    write("skilltree.svg", game.build_skilltree())
    write("projects.svg", story.build_vault(d))
    write("stats.svg", build_stats(d))
    write("city.svg", story.build_city(d))
    write("companion.svg", arcade.build_companion(d))
    write("ticker.svg", arcade.build_ticker(d))
    write("radar.svg", viz.build_radar(d))
    write("orbit.svg", viz.build_orbit(d))
    write("trophies.svg", build_trophies(d))
    boss_pct = next((q[2] for q in P.QUESTS if q[0] == P.BOSS["quest"]), 0)
    write("boss.svg", game.build_boss(boss_pct))
    write("questlog.svg", build_questlog())
    write("votes.svg", arcade.build_votes())
    write("footer.svg", build_footer())
    os.makedirs(os.path.join(ROOT, "btn"), exist_ok=True)
    buttons.build_all(write)
    print("done")


if __name__ == "__main__":
    main()
