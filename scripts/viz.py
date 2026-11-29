"""
Two more views of the same data, in the spirit of the commit city - a bento
pair of half-width panels:

  radar.svg   the last 365 days as a circular year: one tick per day, its
              length set by that day's contributions, under a sweeping hand
  orbit.svg   languages as planets orbiting a core, sized by share of code

Motion is transform / opacity only (see design.page()).
"""
import datetime as dt
import math

from design import (INK, DIM, FAINT, SIG, LIME, RAMP, BG1,
                    esc, page, section_header, uid, ev, mix)

HW = 600
PAD = 46   # the margin every panel shares


def fmt(n):
    return "-" if n is None else format(int(n), ",")


# ================================================================ year radar
def build_radar(d):
    s = "r"
    H = 440
    cal = (d.get("calendar") or [])[-365:]
    vals = [n for _, n in cal]
    peak = max(vals or [1]) or 1
    active = sorted(n for n in vals if n > 0)
    cuts = [active[int(len(active) * q)] for q in (0.25, 0.5, 0.75)] if active else [1, 2, 3]
    cx, cy = HW / 2, 250
    r0, rmax = 70, 156
    css = ("@keyframes sweep2{from{transform:rotate(0)}to{transform:rotate(360deg)}}"
           ".hand{animation:sweep2 9s linear infinite;transform-origin:%.0fpx %.0fpx}"
           "@keyframes core{0%%,100%%{opacity:.55}50%%{opacity:1}}.core{animation:core 2.6s ease-in-out infinite}"
           % (cx, cy))
    body = [section_header(s, PAD, 56, "YEAR RADAR", "365 days, one sweep")]
    # guide rings
    for rr_ in (r0, (r0 + rmax) / 2, rmax):
        body.append(f'<circle cx="{cx}" cy="{cy}" r="{rr_:.0f}" fill="none" stroke="#ffffff" stroke-opacity="0.06"/>')
    # one tick per day, clockwise from the top
    ticks = []
    n = max(1, len(cal))
    for i, (day, v) in enumerate(cal):
        a = math.radians(-90 + 360.0 * i / n)
        lvl = 0 if v == 0 else 1 + sum(1 for c in cuts if v > c)
        ln = 4 if v == 0 else 10 + (rmax - r0 - 10) * math.sqrt(v / peak)
        x1, y1 = cx + r0 * math.cos(a), cy + r0 * math.sin(a)
        x2, y2 = cx + (r0 + ln) * math.cos(a), cy + (r0 + ln) * math.sin(a)
        col = "#ffffff" if lvl == 0 else RAMP[lvl - 1]
        op = 0.12 if lvl == 0 else 1
        ticks.append(f'<path d="M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}" stroke="{col}" stroke-opacity="{op}"/>')
    body.append(f'<g class="ev2" stroke-width="1.6" stroke-linecap="round">{"".join(ticks)}</g>')
    # month labels on the outer ring
    seen = set()
    for i, (day, v) in enumerate(cal):
        m = day[:7]
        if day[8:] == "01" and m not in seen:
            seen.add(m)
            a = math.radians(-90 + 360.0 * i / n)
            lx, ly = cx + (rmax + 18) * math.cos(a), cy + (rmax + 18) * math.sin(a)
            name = dt.date.fromisoformat(day).strftime("%b").upper()
            body.append(f'<text class="mono" x="{lx:.0f}" y="{ly + 4:.0f}" text-anchor="middle" font-size="9" '
                        f'fill="{FAINT}">{name}</text>')
    # sweeping hand with a fading wedge
    gid = uid("rw")
    a_end = math.radians(-90 - 30)
    ex, ey = cx + rmax * math.cos(a_end), cy + rmax * math.sin(a_end)
    body.append(f'<linearGradient id="{gid}" x1="1" y1="0" x2="0" y2="0">'
                f'<stop offset="0" stop-color="{SIG}" stop-opacity="0.28"/>'
                f'<stop offset="1" stop-color="{SIG}" stop-opacity="0"/></linearGradient>'
                f'<g class="hand"><path d="M{cx} {cy}L{cx} {cy - rmax}A{rmax} {rmax} 0 0 0 {ex:.1f} {ey:.1f}Z" '
                f'fill="url(#{gid})"/><path d="M{cx} {cy}L{cx} {cy - rmax - 6}" stroke="{SIG}" stroke-width="1.6"/></g>')
    # today marker
    body.append(f'<circle cx="{cx}" cy="{cy - r0 + 0.5}" r="3" fill="{LIME}"/>')
    # core
    total = sum(vals)
    body.append(f'<circle cx="{cx}" cy="{cy}" r="{r0 - 8}" fill="{BG1}" stroke="#ffffff" stroke-opacity="0.08"/>'
                f'<circle class="core" cx="{cx}" cy="{cy}" r="{r0 - 14}" fill="none" stroke="{SIG}" stroke-opacity="0.3"/>'
                f'<text class="disp" x="{cx}" y="{cy + 6}" text-anchor="middle" font-size="26" fill="{INK}">{fmt(total)}</text>'
                f'<text class="mono" x="{cx}" y="{cy + 24}" text-anchor="middle" font-size="8.6" letter-spacing="1.4" '
                f'fill="{SIG}">LAST 365 DAYS</text>')
    return page(s, HW, H, css, "\n  ".join(body), None)


# ================================================================ language orbit
def build_orbit(d):
    s = "o2"
    H = 440
    langs = sorted((d.get("languages") or {}).items(), key=lambda kv: -kv[1]["size"])[:6]
    tot = sum(v["size"] for _, v in langs) or 1
    cx, cy = 400, 250
    css = []
    body = [section_header(s, PAD, 56, "LANGUAGE ORBIT", "What the code is made of")]
    # core
    body.append(f'<circle cx="{cx}" cy="{cy}" r="26" fill="{SIG}" fill-opacity="0.12" stroke="{SIG}" stroke-opacity="0.5"/>'
                f'<text class="mono" x="{cx}" y="{cy + 4}" text-anchor="middle" font-size="9" font-weight="700" '
                f'fill="{SIG}">CODE</text>')
    # orbits, innermost = biggest share
    for k, (name, meta) in enumerate(langs):
        share = meta["size"] / tot
        rad = 46 + k * 25
        col = mix(SIG, "#5a5a5a", k / 6.0) if k else SIG
        pr = 3.5 + 13 * math.sqrt(share)
        period = 12 + k * 5
        start = (k * 67) % 360
        body.append(f'<circle cx="{cx}" cy="{cy}" r="{rad}" fill="none" stroke="#ffffff" stroke-opacity="0.07" '
                    f'stroke-dasharray="2 5"/>')
        px = cx + rad
        css.append("@keyframes orb%d{from{transform:rotate(%ddeg)}to{transform:rotate(%ddeg)}}"
                   ".orb%d{animation:orb%d %ds linear infinite;transform-origin:%dpx %dpx}"
                   # the label counter-rotates about the planet, so it stays upright
                   "@keyframes cor%d{from{transform:rotate(%ddeg)}to{transform:rotate(%ddeg)}}"
                   ".cor%d{animation:cor%d %ds linear infinite;transform-origin:%dpx %dpx}"
                   % (k, start, start + 360, k, k, period, cx, cy,
                      k, -start, -start - 360, k, k, period, px, cy))
        # resting state: the planet sits at its start angle, label upright
        body.append(f'<g class="orb{k}" transform="rotate({start} {cx} {cy})">'
                    f'<circle cx="{px}" cy="{cy}" r="{pr:.1f}" fill="{col}"/>'
                    f'<g class="cor{k}" transform="rotate({-start} {px} {cy})">'
                    f'<text class="mono" x="{px + pr + 6:.1f}" y="{cy + 4}" font-size="9" fill="{INK if k == 0 else DIM}">'
                    f'{esc(name)}</text></g></g>')
    # legend: exact shares, so the picture never has to be decoded
    for k, (name, meta) in enumerate(langs):
        share = 100.0 * meta["size"] / tot
        col = mix(SIG, "#5a5a5a", k / 6.0) if k else SIG
        y = 120 + k * 40
        body.append(f'<g class="{ev(2 + k)}"><circle cx="{PAD + 6}" cy="{y - 4}" r="5" fill="{col}"/>'
                    f'<text x="{PAD + 20}" y="{y}" font-size="13" font-weight="600" fill="{INK}">{esc(name)}</text>'
                    f'<text class="mono" x="{PAD + 20}" y="{y + 16}" font-size="10" fill="{DIM}">{share:.1f}%</text></g>')
    return page(s, HW, H, "\n    ".join(css), "\n  ".join(body), None)
