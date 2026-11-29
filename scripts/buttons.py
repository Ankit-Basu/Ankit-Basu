"""
The README's clickable links, drawn as terminal commands.

GitHub keeps an <img> wrapped in a link clickable, so each link is a small
SVG inside a link. They have no box and no background: just a prompt, a
command and an exit arrow in the panels' mono type, so a row of them reads
like a line typed into the same terminal rather than a row of buttons.

    $ vote --pratirodh  ->      $ open github  ->

A hairline under the command fills in amber on a slow loop, and the arrow
nudges outward.

    python scripts/build.py   # writes btn/*.svg alongside the panels
"""
import zlib

import profile as P
from design import INK, DIM, FAINT, SIG, MONO, esc, svg_open

H = 34
FS = 13.5
CW = FS * 0.6     # mono advance


def command(verb, arg):
    """`$ verb arg` with an exit arrow. Returns the svg."""
    seed = zlib.crc32((verb + arg).encode()) % 1000 / 1000.0
    head = "$ "
    text_w = (len(head) + len(verb) + 1 + len(arg)) * CW
    w = int(10 + text_w + 14 + 14 + 8)
    base = H / 2 + FS * 0.36
    ux0, ux1 = 10 + len(head) * CW, 10 + text_w
    css = ("text{font-family:%s}"
           "@keyframes ul{0%%,15%%{transform:scaleX(0)}55%%,85%%{transform:scaleX(1)}100%%{transform:scaleX(0)}}"
           ".ul{animation:ul 5s cubic-bezier(.16,1,.3,1) %.2fs infinite;transform-origin:%.1fpx 0}"
           "@keyframes nd{0%%,60%%,100%%{transform:none}80%%{transform:translate(2px,-2px)}}"
           ".nd{animation:nd 2.6s ease-in-out infinite}"
           # no background of their own, so on a light page the text switches
           # to GitHub's light-theme ink instead of vanishing into white
           "@media (prefers-color-scheme: light){.ink{fill:#1f2328}.dim{fill:#57606a}"
           ".sig{fill:#b35c00}.sigs{stroke:#b35c00}.hair{fill:#1f2328}}" % (MONO, -seed * 5, ux0))
    ax = 10 + text_w + 12
    return "\n".join([
        svg_open(w, H), "<style>%s</style>" % css,
        f'<text x="10" y="{base:.1f}" font-size="{FS}" textLength="{text_w:.1f}" lengthAdjust="spacing">'
        f'<tspan class="sig" fill="{SIG}" font-weight="700">$ </tspan><tspan class="ink" fill="{INK}" font-weight="600">{esc(verb)}</tspan>'
        f'<tspan class="dim" fill="{DIM}"> {esc(arg)}</tspan></text>',
        f'<rect class="hair" x="{ux0:.1f}" y="{H - 7}" width="{ux1 - ux0:.1f}" height="1" fill="#ffffff" opacity="0.14"/>',
        f'<rect class="ul sig" x="{ux0:.1f}" y="{H - 7}" width="{ux1 - ux0:.1f}" height="1.4" fill="{SIG}"/>',
        f'<g class="nd"><path class="sigs" d="M{ax} {H / 2 + 5:.1f}l8-8M{ax + 2} {H / 2 - 3:.1f}h6v6" fill="none" stroke="{SIG}" '
        f'stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></g>',
        "</svg>"])


def build_all(write):
    for key, label, sub, col in P.VOTE_OPTIONS:
        write("btn/vote-%s.svg" % key, command("vote", "--" + key))
    for name, verb, arg in [("github", "open", "github"), ("linkedin", "open", "linkedin"),
                            ("portfolio", "open", "portfolio"), ("instagram", "open", "instagram"),
                            ("email", "mail", "ankit")]:
        write("btn/social-%s.svg" % name, command(verb, arg))
