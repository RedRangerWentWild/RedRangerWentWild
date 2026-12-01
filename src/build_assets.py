"""Generates every SVG in ../assets. Run:  python3 src/build_assets.py

Design system: red #E10600 / ink #0B0B0C / paper #F4F0E6.
Styles mixed on purpose: pixel (block font, sprite), dot-matrix (LED ticker),
sketch (notebook PM notes), collectible cards, game-inventory UI.
"""
import base64
import os
import random

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(ROOT, "assets")

RED, RED_D, RED_DD, RED_L = "#E10600", "#8A0000", "#3A0000", "#FF5A4D"
INK, INK2, LINE, MUTED, WHITE = "#0B0B0C", "#141416", "#2A2A2E", "#8B8B93", "#FFFFFF"
PAPER = "#F4F0E6"
SANS = "'Inter','Segoe UI','Helvetica Neue',Helvetica,Arial,sans-serif"
MONO = "'JetBrains Mono','SFMono-Regular',Consolas,Menlo,monospace"
HAND = "'Segoe Print','Bradley Hand','Chalkboard SE','Comic Sans MS',cursive"

# ---------------------------------------------------------------- 5x7 font
_G = """
A .###. #...# #...# ##### #...# #...# #...#
B ####. #...# #...# ####. #...# #...# ####.
C .###. #...# #.... #.... #.... #...# .###.
D ####. #...# #...# #...# #...# #...# ####.
E ##### #.... #.... ####. #.... #.... #####
F ##### #.... #.... ####. #.... #.... #....
G .###. #...# #.... #.### #...# #...# .###.
H #...# #...# #...# ##### #...# #...# #...#
I .###. ..#.. ..#.. ..#.. ..#.. ..#.. .###.
J ..### ...#. ...#. ...#. ...#. #..#. .##..
K #...# #..#. #.#.. ##... #.#.. #..#. #...#
L #.... #.... #.... #.... #.... #.... #####
M #...# ##.## #.#.# #.#.# #...# #...# #...#
N #...# #...# ##..# #.#.# #..## #...# #...#
O .###. #...# #...# #...# #...# #...# .###.
P ####. #...# #...# ####. #.... #.... #....
Q .###. #...# #...# #...# #.#.# #..#. .##.#
R ####. #...# #...# ####. #.#.. #..#. #...#
S .#### #.... #.... .###. ....# ....# ####.
T ##### ..#.. ..#.. ..#.. ..#.. ..#.. ..#..
U #...# #...# #...# #...# #...# #...# .###.
V #...# #...# #...# #...# #...# .#.#. ..#..
W #...# #...# #...# #.#.# #.#.# #.#.# .#.#.
X #...# #...# .#.#. ..#.. .#.#. #...# #...#
Y #...# #...# .#.#. ..#.. ..#.. ..#.. ..#..
Z ##### ....# ...#. ..#.. .#... #.... #####
0 .###. #...# #..## #.#.# ##..# #...# .###.
1 ..#.. .##.. ..#.. ..#.. ..#.. ..#.. .###.
2 .###. #...# ....# ...#. ..#.. .#... #####
3 ####. ....# ....# .###. ....# ....# ####.
4 ...#. ..##. .#.#. #..#. ##### ...#. ...#.
5 ##### #.... ####. ....# ....# #...# .###.
6 .###. #.... #.... ####. #...# #...# .###.
7 ##### ....# ...#. ..#.. .#... .#... .#...
8 .###. #...# #...# .###. #...# #...# .###.
9 .###. #...# #...# .#### ....# ....# .###.
. ..... ..... ..... ..... ..... .##.. .##..
: ..... .##.. .##.. ..... .##.. .##.. .....
- ..... ..... ..... ##### ..... ..... .....
> .#... ..#.. ...#. ....# ...#. ..#.. .#...
/ ....# ....# ...#. ..#.. .#... #.... #....
! ..#.. ..#.. ..#.. ..#.. ..#.. ..... ..#..
+ ..... ..#.. ..#.. ##### ..#.. ..#.. .....
' ..#.. ..#.. .#... ..... ..... ..... .....
& .##.. #..#. #.#.. .#... #.#.# #..#. .##.#
( ...#. ..#.. .#... .#... .#... ..#.. ...#.
) .#... ..#.. ...#. ...#. ...#. ..#.. .#...
* ..... #.#.# .###. ##### .###. #.#.# .....
# .#.#. ##### .#.#. .#.#. .#.#. ##### .#.#.
? .###. #...# ....# ...#. ..#.. ..... ..#..
"""
FONT = {" ": ["....."] * 7}
for ln in _G.strip("\n").split("\n"):
    ch, *rows = ln.split(" ")
    FONT[ch] = rows


def ptext_w(s, px, gap=1):
    return len(s) * (5 + gap) * px - gap * px


def pixel_text(s, x, y, px, fill, gap=1, extra=""):
    """Block-font text as merged rects (one rect per horizontal run)."""
    out = []
    for i, ch in enumerate(s.upper()):
        g = FONT.get(ch, FONT["?"])
        ox = x + i * (5 + gap) * px
        for r, row in enumerate(g):
            c = 0
            while c < 5:
                if row[c] == "#":
                    s0 = c
                    while c < 5 and row[c] == "#":
                        c += 1
                    out.append(f'<rect x="{ox + s0 * px}" y="{y + r * px}" width="{(c - s0) * px}" height="{px}"/>')
                else:
                    c += 1
    return f'<g fill="{fill}" {extra}>' + "".join(out) + "</g>"


def sprite(rows, x, y, px, pal):
    out = []
    for r, row in enumerate(rows):
        c = 0
        while c < len(row):
            k = row[c]
            if k == ".":
                c += 1
                continue
            s0 = c
            while c < len(row) and row[c] == k:
                c += 1
            out.append(f'<rect x="{x + s0 * px}" y="{y + r * px}" width="{(c - s0) * px}" height="{px}" fill="{pal[k]}"/>')
    return "".join(out)


def svg(w, h, body, defs="", style="", title=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
            f'width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img">'
            + (f"<title>{title}</title>" if title else "")
            + f"<defs>{defs}<style>{style}</style></defs>{body}</svg>")


def save(name, data):
    p = os.path.join(A, name)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w") as f:
        f.write(data)
    print(f"{name:34s} {len(data) / 1024:6.1f} KB")


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def wrap(s, n):
    words, lines, cur = s.split(), [], ""
    for w_ in words:
        if len(cur) + len(w_) + 1 > n and cur:
            lines.append(cur)
            cur = w_
        else:
            cur = (cur + " " + w_).strip()
    lines.append(cur)
    return lines


def cube(cx, cy, w, top, left, right):
    h = w / 2
    return (f'<polygon points="{cx},{cy - h} {cx + w},{cy} {cx},{cy + h} {cx - w},{cy}" fill="{top}"/>'
            f'<polygon points="{cx - w},{cy} {cx},{cy + h} {cx},{cy + h + w} {cx - w},{cy + w}" fill="{left}"/>'
            f'<polygon points="{cx + w},{cy} {cx},{cy + h} {cx},{cy + h + w} {cx + w},{cy + w}" fill="{right}"/>')


DOTS_BG = (f'<pattern id="dots" width="18" height="18" patternUnits="userSpaceOnUse">'
           f'<circle cx="2" cy="2" r="1.1" fill="#fff" fill-opacity=".07"/></pattern>')

# ------------------------------------------------- original pixel hero sprite
# Left half of an original 32x43 armoured hero (swept-back crest horns, slit
# visor, vent grille, shoulder pads, knee guards). Mirrored + re-lit below.
_HERO_LEFT = [
    "...............K",
    "......K.......KR",
    "......KK.....KRH",
    "......KRK...KRRH",
    ".......KRK.KRRRH",
    ".......KRRKRRRRH",
    "......KRLHRRRRRR",
    ".....KRLHRRRRRRR",
    ".....KRHRRRRRRRR",
    "....KRHRRRRRRRRR",
    "....KRRKKKKKKKKK",
    "....KRKVVVVVVVVV",
    "....KRKKKKKKKKKK",
    "....KRRRRRRRRRRR",
    "....KDRRRRRRKKKK",
    ".....KDRRRRRRRRR",
    "......KDDRRRRRRR",
    ".......KKKKKKKKK",
    "..........KGGGGG",
    "....KKKKKKKKKKKK",
    "...KRHHHRRKRRRRR",
    "..KRHHRRRRKRRRRR",
    "..KRHRRRRDKRRRRR",
    "..KRRRRRDKGKRRRR",
    "..KDRRRDKGGKRRRR",
    "...KDDDKGGGKRRRR",
    "...KGGGKGGGKRRRR",
    "...KGgGKGGKRRRRR",
    "...KGgGKGKRRRRRR",
    "...KGGGKGKRRRRRR",
    "...KSSSKKKSSSSSS",
    "...KRHRK.KGGGGGG",
    "...KRRRK.KRRRRRR",
    "....KDK..KRHRRK.",
    ".........KRHRRK.",
    ".........KRHRDK.",
    ".........KRRRDK.",
    ".........KSSSSK.",
    ".........KRHRDK.",
    ".........KRHRDK.",
    "........KGGGGGK.",
    ".......KGgGGGGK.",
    ".......KKKKKKKK.",
]


def _mirror_lit(left):
    rows = []
    for ln in left:
        assert len(ln) == 16, ln
        r = ["R" if c == "H" else "H" if c == "L" else c for c in ln[::-1]]
        for i in range(len(r) - 1):  # light from top-left: shade right-hand edges
            if r[i] == "R" and r[i + 1] in "K.":
                r[i] = "D"
        rows.append(ln + "".join(r))
    return rows


HERO = _mirror_lit(_HERO_LEFT)
# chest bolt emblem (row, col)
for _r, _c in [(23, 17), (24, 16), (24, 17), (25, 14), (25, 15), (25, 16), (25, 17),
               (26, 15), (26, 16), (27, 14), (27, 15), (28, 14)]:
    HERO[_r] = HERO[_r][:_c] + "W" + HERO[_r][_c + 1:]
# scarf wrap at the neck
HERO[18] = HERO[18][:9] + "DRRHRRRRRRRRD" + HERO[18][22:]
# two flutter frames for the scarf tail; strings cover cols -10..9 (20 wide)
SCARF = {
    "a": {16: "....DRR.............", 17: "..DRHRRRR...........", 18: "DRR......DDRRHRRRRR.", 19: ".D.......DD........."},
    "b": {16: "....................", 17: "DRR.....RRR.........", 18: ".DRRRHRRRHRRRRHRRRR.", 19: "....DD....D........."},
}
HERO_PAL = {"R": RED, "H": RED_L, "L": "#FFB3AB", "D": RED_D, "K": "#0e0e10", "G": "#26262b",
            "g": "#3d3d45", "S": "#C9CDD2", "W": WHITE, "V": "#FF2A2A"}

ICONS = {
    "coin": ["...######...", ".##hhhhhh##.", ".#hh####hh#.", "#hh##..##hd#", "#h##.##.##d#",
             "#h##.##.##d#", "#h##.##.##d#", "#hh##..##dd#", ".#hd####dd#.", ".##dddddd##.", "...######..."],
    "heart": ["............", "..###..###..", ".#hh##.####.", "#hh#########", "#h##########",
              "############", ".##########.", "..########..", "...######...", "....####....", ".....##....."],
    "pulse": ["............", "......#.....", "......#.....", ".....#.#....", ".....#.#....",
              "####.#..#.##", "...##...#.#.", ".........#..", "............"],
    "lens": ["...####.....", "..#hhh.#....", ".#hh....#...", ".#h.....#...", ".#......#...",
             "..#....#....", "...####.#...", "........##..", ".........##.", "..........##"],
    "rocket": [".....##.....", "....#hh#....", "....#hh#....", "...#hhhh#...", "...#h##h#...",
               "...#h##h#...", "...#hhhh#...", "..##hhhh##..", ".#.#hhhh#.#.", "#..##..##..#",
               "....d..d....", "...dd..dd..."],
    "castle": ["#.#.#..#.#.#", "#####..#####", ".###....###.", ".###.##.###.", ".##########.",
               ".####..####.", ".###....###.", ".###....###.", "############"],
    "flag": ["#hhhh...", "#hhhhh..", "#hhhh...", "#.......", "#.......", "#.......", "#.......", "###....."],
    "board": ["########", "#hhhhhh#", "#h#hh#h#", "#hhhhhh#", "#h##hhh#", "#hhhhhh#", "########", ".#....#."],
    "ship": ["...##...", "..#hh#..", "..#hh#..", ".#hhhh#.", ".#h##h#.", "#.#hh#.#", "..d..d..", ".dd..dd."],
    "branch": ["#.....#.", "#.....#.", "#....#..", "#...#...", "#..#....", "##......", "#.......", "#......."],
}
ICON_PAL = {"#": RED, "h": WHITE, "d": RED_D}


# =================================================================== HERO
def build_hero():
    W, H = 1200, 470
    ticker_y = 396  # multiple of 6
    msg = ("NOW BUILDING > BLUETRACE > INDIA GCC PLANNER > PM SESSIONS: PRODUCT BREAKDOWN & RCA "
           "> FINZO > TRAINING ARC: AI/ML > OPEN SOURCE > ")
    D = len(msg) * 36  # one copy, 6 cols x 6px per char
    steps = D // 6
    tick = pixel_text(msg, 30, ticker_y + 6, 6, RED) + pixel_text(msg, 30 + D, ticker_y + 6, 6, RED)

    defs = DOTS_BG + f"""
    <pattern id="led" width="6" height="6" patternUnits="userSpaceOnUse"><circle cx="3" cy="3" r="2.3" fill="#fff"/></pattern>
    <pattern id="ledDim" width="6" height="6" patternUnits="userSpaceOnUse"><circle cx="3" cy="3" r="2.1" fill="#2a0a0a"/></pattern>
    <mask id="ledMask"><rect x="24" y="{ticker_y}" width="1152" height="54" fill="url(#led)"/></mask>
    <radialGradient id="glow" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{RED}" stop-opacity=".45"/><stop offset="1" stop-color="{RED}" stop-opacity="0"/></radialGradient>
    <linearGradient id="fade" x1="0" x2="1"><stop offset="0" stop-color="{INK}"/><stop offset=".55" stop-color="{INK}" stop-opacity="0"/></linearGradient>
    <filter id="soft" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="3"/></filter>
    <filter id="bloom"><feGaussianBlur stdDeviation="2.5" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
    <clipPath id="frame"><rect width="{W}" height="{H}" rx="22"/></clipPath>"""
    style = f"""
    text{{font-family:{SANS}}} .mono{{font-family:{MONO}}}
    .bob{{animation:bob 1.2s steps(1) infinite}} @keyframes bob{{50%{{transform:translateY(-6px)}}}}
    .shadow{{animation:sh 1.2s steps(1) infinite;transform-origin:1016px 352px}} @keyframes sh{{50%{{transform:scaleX(.86)}}}}
    .sa{{animation:sa .5s steps(1) infinite}} @keyframes sa{{50%{{opacity:0}}}}
    .sb{{animation:sb .5s steps(1) infinite}} @keyframes sb{{0%{{opacity:0}}50%{{opacity:1}}}}
    .pt{{opacity:0;animation:pt 2.6s linear infinite}} @keyframes pt{{0%{{opacity:0;transform:translateY(0)}}15%{{opacity:1}}100%{{opacity:0;transform:translateY(-170px)}}}}
    .ring{{animation:ring 1.8s ease-out infinite;transform-origin:1016px 352px}} @keyframes ring{{from{{transform:scale(.4);opacity:.9}}to{{transform:scale(1.5);opacity:0}}}}
    .visor{{animation:visor 2.2s ease-in-out infinite}} @keyframes visor{{0%,100%{{opacity:.55}}50%{{opacity:1}}}}
    .p1{{animation:p1 .9s ease-in-out infinite alternate}} @keyframes p1{{to{{transform:translateY(8px)}}}}
    .fl{{animation:fl 6s ease-in-out infinite alternate}} .f2{{animation-duration:7.5s;animation-delay:-2s}} .f3{{animation-duration:5s;animation-delay:-4s}}
    @keyframes fl{{from{{transform:translateY(0)}}to{{transform:translateY(-22px)}}}}
    .tick{{animation:tick {steps * 0.055:.2f}s steps({steps}) infinite}} @keyframes tick{{to{{transform:translateX(-{D}px)}}}}
    .role{{opacity:0;animation:role 9s infinite}} .r2{{animation-delay:3s}} .r3{{animation-delay:6s}}
    @keyframes role{{0%{{opacity:0;transform:translateY(10px)}}4%,29%{{opacity:1;transform:translateY(0)}}33%,100%{{opacity:0;transform:translateY(-10px)}}}}
    .live{{animation:live 1s steps(1) infinite}} @keyframes live{{50%{{opacity:.2}}}}
    .in{{animation:in .9s cubic-bezier(.2,.8,.2,1) both}} .d1{{animation-delay:.15s}} .d2{{animation-delay:.3s}} .d3{{animation-delay:.45s}}
    @keyframes in{{from{{opacity:0;transform:translateX(-24px)}}}}
    .scan{{animation:scan 6s linear infinite}} @keyframes scan{{from{{transform:translateY(-60px)}}to{{transform:translateY({H}px)}}}}
    """
    rnd = random.Random(7)
    # ground blocks (side-view pixel terrain)
    ground = []
    gx0, gy = 860, 352
    for b in range(8):
        bx = gx0 + b * 40
        ground.append(f'<rect x="{bx}" y="{gy}" width="40" height="40" fill="#1a1a1d"/>')
        ground.append(f'<rect x="{bx}" y="{gy}" width="40" height="10" fill="{RED}"/>')
        for px_ in range(0, 40, 5):
            if rnd.random() < .5:
                ground.append(f'<rect x="{bx + px_}" y="{gy + 10}" width="5" height="5" fill="{RED_D}"/>')
            if rnd.random() < .25:
                ground.append(f'<rect x="{bx + px_}" y="{gy + 20 + rnd.choice([0, 5, 10])}" width="5" height="5" fill="#26262a"/>')
        ground.append(f'<rect x="{bx}" y="{gy}" width="40" height="40" fill="none" stroke="#000" stroke-opacity=".5"/>')

    name = "AADI KALRA"
    nx, ny, npx = 64, 104, 10
    name_svg = (pixel_text(name, nx + 10, ny + 10, npx, RED_DD) + pixel_text(name, nx + 5, ny + 5, npx, RED)
                + pixel_text(name, nx, ny, npx, WHITE))

    chips, cx = [], 64
    for label in ["PRODUCT", "ENGINEERING", "AI / ML", "OPEN SOURCE"]:
        w = len(label) * 9.2 + 30
        chips.append(f'<g class="in d3"><rect x="{cx}" y="318" width="{w:.0f}" height="30" rx="15" fill="none" stroke="{RED}" stroke-opacity=".7"/>'
                     f'<text x="{cx + w / 2:.0f}" y="338" text-anchor="middle" class="mono" font-size="13" fill="#e9e9ee" letter-spacing="1.5">{esc(label)}</text></g>')
        cx += w + 10

    roles = ["I break products down.", "I ship the prototype.", "I'm on my AI/ML training arc."]
    role_svg = "".join(f'<text class="role r{i + 1}" x="64" y="290" font-size="32" font-weight="800" fill="{WHITE}">{esc(r)}</text>'
                       for i, r in enumerate(roles))

    floaters = (f'<g class="fl" opacity=".9">{cube(800, 110, 16, RED_L, RED, RED_D)}</g>'
                f'<g class="fl f2" opacity=".55">{cube(1150, 80, 12, "#3a3a40", "#26262a", "#161618")}</g>'
                f'<g class="fl f3" opacity=".8">{cube(1140, 250, 20, RED_L, RED, RED_D)}</g>'
                f'<g class="fl f2" opacity=".35">{cube(870, 270, 10, "#3a3a40", "#26262a", "#161618")}</g>')

    hpx = 6
    hero_x, hero_y = 1016 - 16 * hpx, 352 - len(HERO) * hpx
    visor_row = "".join("V" if c == "V" else "." for c in HERO[11])

    def scarf(frame):
        rows = SCARF[frame]
        return sprite([rows[r] for r in sorted(rows)], hero_x - 10 * hpx, hero_y + min(rows) * hpx, hpx, HERO_PAL)

    prnd = random.Random(11)
    particles = "".join(
        f'<rect class="pt" style="animation-delay:{-prnd.uniform(0, 2.6):.2f}s" x="{prnd.choice(range(900, 1130, 6))}" '
        f'y="{prnd.choice(range(300, 346, 6))}" width="{prnd.choice([4, 6, 6, 8])}" height="{prnd.choice([4, 6, 6, 8])}" '
        f'fill="{prnd.choice([RED, RED, RED_L, WHITE])}"/>' for _ in range(16))
    body = f"""
  <g clip-path="url(#frame)">
    <rect width="{W}" height="{H}" fill="{INK}"/>
    <rect width="{W}" height="{H}" fill="url(#dots)"/>
    <circle cx="1010" cy="230" r="230" fill="url(#glow)"/>
    <path d="M760 0 H800 L700 {H} H660 Z" fill="{RED}" opacity=".06"/>
    {floaters}
    <text x="64" y="72" class="mono in" font-size="14" fill="{RED}" letter-spacing="4">// PLAYER 01 · PORTFOLIO · 2026</text>
    <g class="in d1">{name_svg}</g>
    <text x="64" y="228" font-size="21" fill="#b4b4bc" class="in d2">Engineering student who thinks like a product manager.</text>
    {role_svg}
    {''.join(chips)}
    <g>{''.join(ground)}</g>
    <ellipse class="ring" cx="1016" cy="352" rx="120" ry="16" fill="none" stroke="{RED}" stroke-width="3"/>
    <rect class="shadow" x="950" y="346" width="132" height="8" fill="#000" opacity=".6"/>
    {particles}
    <g class="bob">
      <g class="sa">{scarf("a")}</g><g class="sb">{scarf("b")}</g>
      {sprite(HERO, hero_x, hero_y, hpx, HERO_PAL)}
      <g class="visor" filter="url(#bloom)">{sprite([visor_row], hero_x, hero_y + 11 * hpx, hpx, HERO_PAL)}</g>
      <g class="p1">{pixel_text("P1", 994, hero_y - 52, 4, WHITE)}<path d="M1004 {hero_y - 18} h24 l-12 12 z" fill="{RED}"/></g>
    </g>
    <rect class="scan" x="0" y="0" width="{W}" height="50" fill="{RED}" opacity=".04"/>
    <!-- dot-matrix ticker -->
    <rect x="24" y="{ticker_y - 6}" width="1152" height="66" rx="10" fill="#070707" stroke="{LINE}"/>
    <rect x="24" y="{ticker_y}" width="1152" height="54" fill="url(#ledDim)"/>
    <g mask="url(#ledMask)" filter="url(#bloom)"><g class="tick">{tick}</g></g>
    <rect x="24" y="{ticker_y - 6}" width="96" height="66" rx="10" fill="#070707"/>
    <rect x="114" y="{ticker_y}" width="6" height="54" fill="url(#fade)"/>
    <circle class="live" cx="48" cy="{ticker_y + 27}" r="6" fill="{RED}"/>
    <text x="62" y="{ticker_y + 32}" class="mono" font-size="13" fill="#fff" letter-spacing="2">LIVE</text>
    <g stroke="{RED}" stroke-width="3" fill="none" opacity=".8">
      <path d="M24 46 V24 H46"/><path d="M1154 24 H1176 V46"/>
    </g>
  </g>"""
    save("hero.svg", svg(W, H, body, defs, style, "Aadi Kalra · Red Ranger Went Wild"))


# =========================================================== SECTION HEADERS
def build_headers():
    items = [("01", "PLAYER PROFILE", "who's behind the visor"),
             ("02", "PM FIELD NOTES", "how I think about products"),
             ("03", "FEATURED BUILDS", "live, with real screenshots"),
             ("04", "CARD COLLECTION", "more projects · tap a card"),
             ("05", "INVENTORY", "tools in the hotbar"),
             ("06", "ACHIEVEMENTS", "unlocked so far"),
             ("07", "BATTLE STATS", "auto-updated from GitHub"),
             ("08", "COMMS", "open a channel")]
    for num, title, sub in items:
        W, H = 1200, 84
        tw = ptext_w(title, 5)
        tx = 130
        dot_end = int(1176 - len(sub) * 7.9 - 24)
        dot_start = tx + tw + 40
        style = (f"text{{font-family:{MONO}}} .cur{{animation:c 1s steps(1) infinite}}@keyframes c{{50%{{opacity:0}}}}"
                 f".run{{animation:run 3.5s cubic-bezier(.6,0,.4,1) infinite}}@keyframes run{{from{{transform:translateX(0)}}to{{transform:translateX({dot_end - dot_start - 6}px)}}}}")
        dots = "".join(f'<rect x="{x}" y="40" width="4" height="4" fill="#34343a"/>' for x in range(dot_start, dot_end, 12))
        body = f"""
  <rect x="0" y="0" width="{W}" height="{H}" rx="14" fill="{INK}"/>
  <rect x="0" y="0" width="{W}" height="{H}" rx="14" fill="url(#dots)"/>
  <rect x="14" y="14" width="92" height="56" fill="{RED}"/>
  <rect x="19" y="19" width="82" height="46" fill="none" stroke="#000" stroke-opacity=".25" stroke-width="2"/>
  {pixel_text(num, 31, 21, 6, INK)}
  {pixel_text(title, tx + 3, 27, 5, RED_DD)}{pixel_text(title, tx, 24, 5, "#F2F2F2")}
  <rect class="cur" x="{tx + tw + 10}" y="24" width="12" height="35" fill="{RED}"/>
  {dots}
  <rect class="run" x="{dot_start}" y="39" width="6" height="6" fill="{RED}"/>
  <text x="1176" y="47" text-anchor="end" font-size="13" fill="{MUTED}">{esc(sub)}</text>"""
        save(f"headers/{num}.svg", svg(W, H, body, DOTS_BG, style, title.title()))


# =============================================================== PLAYER CARD
def build_player_card():
    W, H = 1200, 400
    style = (f"text{{font-family:{SANS}}} .mono{{font-family:{MONO}}}"
             ".seg{opacity:0;animation:seg .25s steps(1) both}@keyframes seg{to{opacity:1}}"
             ".hl{animation:hl 2.4s ease-in-out infinite}@keyframes hl{50%{opacity:.35}}")
    # bevelled game-UI panel
    panel = (f'<rect x="4" y="4" width="{W - 8}" height="{H - 8}" fill="{INK2}" stroke="#000" stroke-width="8"/>'
             f'<path d="M12 {H - 12} V12 H{W - 12}" stroke="#2d2d33" stroke-width="4" fill="none"/>'
             f'<path d="M{W - 12} 12 V{H - 12} H12" stroke="#050505" stroke-width="4" fill="none"/>')
    stats = [("PRODUCT SENSE", 9), ("SHIPPING SPEED", 8), ("BUILDING / FULL-STACK", 7),
             ("RESEARCH & SOURCING", 9), ("AI / ML  (TRAINING)", 5), ("TEACHING", 7)]
    bars = []
    for i, (label, v) in enumerate(stats):
        y = 106 + i * 44
        bars.append(f'<text x="48" y="{y + 15}" class="mono" font-size="13" fill="#d7d7dd" letter-spacing="1">{esc(label)}</text>')
        for s in range(10):
            on = s < v
            delay = 0.3 + i * 0.15 + s * 0.06
            fill = RED if on else "#232327"
            cls = ' class="seg"' if on else ""
            st = f' style="animation-delay:{delay:.2f}s"' if on else ""
            bars.append(f'<rect{cls}{st} x="{290 + s * 26}" y="{y}" width="22" height="18" fill="{fill}"/>')
            if on:
                bars.append(f'<rect{cls}{st} x="{290 + s * 26}" y="{y}" width="22" height="4" fill="{RED_L}"/>')
    quests = [
        ("MAIN QUEST", "Become an AI/ML developer who can also own the product."),
        ("SIDE QUESTS", "PM sessions · hackathons · case competitions · open source"),
        ("GUILDS", "SASTxNST · Arthakram"),
        ("SPECIAL MOVE", "Every number gets a source. Gaps say “not published”, never a guess."),
    ]
    q = []
    for i, (k, v) in enumerate(quests):
        y = 110 + i * 64
        q.append(f'<text x="640" y="{y}" class="mono" font-size="12" fill="{RED}" letter-spacing="3">{k}</text>')
        for j, line in enumerate(wrap(v, 58)):
            q.append(f'<text x="640" y="{y + 24 + j * 20}" font-size="17" fill="#ECECF1">{esc(line)}</text>')
    body = f"""
  {panel}
  {pixel_text("CHARACTER SHEET", 48, 44, 4, WHITE)}
  <text x="{48 + ptext_w('CHARACTER SHEET', 4) + 18}" y="68" class="mono" font-size="13" fill="{MUTED}">class: <tspan fill="{RED}">PRODUCT ENGINEER</tspan> · build: <tspan fill="#fff">PM + DEV hybrid</tspan></text>
  <rect class="hl" x="1068" y="38" width="96" height="30" fill="{RED}"/>
  {pixel_text("UNIT 01", 1075, 46, 2, INK)}
  <line x1="600" y1="96" x2="600" y2="364" stroke="#26262b" stroke-width="2" stroke-dasharray="2 8"/>
  {''.join(bars)}
  {''.join(q)}
  <text x="48" y="378" class="mono" font-size="11" fill="#55555c">stat bars are a vibe check, not a benchmark</text>"""
    save("player-card.svg", svg(W, H, body, "", style, "Character sheet"))


# ============================================================ PM FIELD NOTES
def rough_rect(x, y, w, h, rnd, j=2.2):
    def p():
        return rnd.uniform(-j, j)
    paths = []
    for _ in range(2):
        paths.append(f"M{x + p()},{y + p()} Q{x + w / 2 + p()},{y + p() * 1.6} {x + w + p()},{y + p()} "
                     f"Q{x + w + p() * 1.6},{y + h / 2 + p()} {x + w + p()},{y + h + p()} "
                     f"Q{x + w / 2 + p()},{y + h + p() * 1.6} {x + p()},{y + h + p()} "
                     f"Q{x + p() * 1.6},{y + h / 2 + p()} {x + p()},{y + p() + 3}")
    return paths


def build_pm_notes():
    W, H = 1200, 700
    rnd = random.Random(3)
    defs = """<filter id="rough"><feTurbulence type="fractalNoise" baseFrequency=".03" numOctaves="2" seed="4"/>
      <feDisplacementMap in="SourceGraphic" scale="3"/></filter>
      <filter id="paper"><feTurbulence type="fractalNoise" baseFrequency=".8" numOctaves="3" seed="9" result="n"/>
      <feColorMatrix in="n" type="matrix" values="0 0 0 0 .3  0 0 0 0 .25  0 0 0 0 .2  0 0 0 .06 0"/></filter>"""
    style = (f"text{{font-family:{HAND}}} .mono{{font-family:{MONO}}}"
             ".draw{stroke-dasharray:1;stroke-dashoffset:1;animation:draw 1.2s ease forwards}"
             "@keyframes draw{to{stroke-dashoffset:0}}"
             ".pop{opacity:0;animation:pop .5s ease forwards}@keyframes pop{to{opacity:1}}"
             ".wig{animation:wig 3s ease-in-out infinite;transform-origin:1000px 420px}@keyframes wig{50%{transform:rotate(-1.5deg)}}")
    lines = "".join(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}" stroke="#bcd0e6" stroke-opacity=".55"/>' for y in range(64, H, 34))
    flow = [("Who's the user?", "persona"), ("Job to be done", "JTBD"), ("Narrow it", "one real problem"),
            ("3 lenses", "biz · user · tech"), ("Pick metrics", "what should move?"), ("The fix", "fix format")]
    boxes = []
    bx, by, bw, bh, gap = 110, 196, 140, 104, 32
    for i, (a, b) in enumerate(flow):
        x = bx + i * (bw + gap)
        d0 = 0.4 + i * 0.35
        if i == 3:
            boxes.append(f'<path class="pop" style="animation-delay:{d0 + .3:.2f}s" d="M{x + 8},{by + 20} l{bw - 16},-6 l-{bw - 20},22 l{bw - 14},-4 l-{bw - 22},26 l{bw - 18},-6 l-{bw - 24},24 l{bw - 20},-4" '
                         f'stroke="{RED}" stroke-opacity=".22" stroke-width="14" fill="none" stroke-linecap="round"/>')
        for pth in rough_rect(x, by, bw, bh, rnd):
            boxes.append(f'<path class="draw" style="animation-delay:{d0:.2f}s" pathLength="1" d="{pth}" fill="none" stroke="#1d1d22" stroke-width="2"/>')
        boxes.append(f'<text class="pop" style="animation-delay:{d0 + .4:.2f}s" x="{x + bw / 2}" y="{by + 46}" text-anchor="middle" font-size="19" fill="#141418">{esc(a)}</text>')
        boxes.append(f'<text class="pop" style="animation-delay:{d0 + .5:.2f}s" x="{x + bw / 2}" y="{by + 76}" text-anchor="middle" font-size="15" fill="{RED}">{esc(b)}</text>')
        boxes.append(f'<text class="pop mono" style="animation-delay:{d0:.2f}s" x="{x + 6}" y="{by - 8}" font-size="13" fill="#77777f">step {i + 1}</text>')
        if i < len(flow) - 1:
            ax, ay = x + bw + 4, by + bh / 2
            boxes.append(f'<path class="draw" style="animation-delay:{d0 + .3:.2f}s" pathLength="1" d="M{ax},{ay + 2} Q{ax + 12},{ay - 6} {ax + gap - 8},{ay} M{ax + gap - 16},{ay - 7} L{ax + gap - 7},{ay} L{ax + gap - 15},{ay + 7}" fill="none" stroke="#1d1d22" stroke-width="2" stroke-linecap="round"/>')

    rca = ["Clarify the symptom", "Is it even real?", "What changed?", "Segment it", "Break the metric down", "Prove it, then fix"]
    rlist = []
    for i, s in enumerate(rca):
        col, row = divmod(i, 3)
        x, y = 130 + col * 330, 418 + row * 52
        rlist.append(f'<text class="pop" style="animation-delay:{2.6 + i * .2:.2f}s" x="{x}" y="{y}" font-size="23" fill="#141418"><tspan fill="{RED}">{i + 1}.</tspan> {esc(s)}</text>')
    circle = (f'<path class="draw" style="animation-delay:4.2s" pathLength="1" d="M112,516 C114,486 330,482 352,512 C372,542 150,552 116,528 C102,514 134,494 164,492" '
              f'fill="none" stroke="{RED}" stroke-width="3" stroke-linecap="round"/>'
              f'<text class="pop" style="animation-delay:4.9s" x="300" y="574" font-size="18" fill="{RED}" transform="rotate(-3 300 574)">← usually where the answer hides</text>')

    sticky = (f'<g class="wig"><g transform="rotate(3 1000 430)">'
              f'<rect x="868" y="350" width="270" height="176" fill="#FFD6D0"/>'
              f'<rect x="868" y="350" width="270" height="176" fill="none" stroke="#e6b3ab"/>'
              f'<rect x="960" y="338" width="86" height="24" fill="#fff" fill-opacity=".6" transform="rotate(-4 1003 350)"/>'
              f'<text x="888" y="392" font-size="18" fill="#3b0a0a">Real case we cracked:</text>'
              f'<text x="888" y="424" font-size="18" fill="#3b0a0a">the 4 Oct 2021</text>'
              f'<text x="888" y="452" font-size="18" fill="#3b0a0a">Facebook · Instagram ·</text>'
              f'<text x="888" y="480" font-size="18" fill="#3b0a0a">WhatsApp outage</text>'
              f'<text x="888" y="510" font-size="15" fill="{RED}">+ a made-up food-delivery case</text></g></g>')
    underline = (f'<path class="draw" pathLength="1" d="M108,104 C240,96 420,110 540,98" stroke="{RED}" stroke-width="7" stroke-opacity=".75" fill="none" stroke-linecap="round"/>')
    body = f"""
  <rect width="{W}" height="{H}" fill="{PAPER}"/>
  <rect width="{W}" height="{H}" filter="url(#paper)"/>
  {lines}
  <line x1="84" y1="0" x2="84" y2="{H}" stroke="#E88A80" stroke-width="2"/>
  {''.join(f'<circle cx="40" cy="{y}" r="11" fill="#e4ddcc" stroke="#cfc6b2"/>' for y in (120, 350, 580))}
  <g filter="url(#rough)">
  <text x="108" y="88" font-size="46" fill="#141418">PM field notes</text>
  {underline}
  <text x="560" y="88" class="mono" font-size="14" fill="#6d6d75">from the sessions I ran · repo: PM_skills</text>
  <text x="108" y="160" font-size="25" fill="#141418"><tspan fill="{RED}">①</tspan> How I break down a product</text>
  {''.join(boxes)}
  <text x="108" y="372" font-size="25" fill="#141418"><tspan fill="{RED}">②</tspan> Root-cause analysis in 6 steps</text>
  {''.join(rlist)}
  {circle}
  {sticky}
  <text class="pop" style="animation-delay:5.2s" x="108" y="640" font-size="20" fill="#141418">toolbox: <tspan fill="{RED}">5 Whys</tspan> · <tspan fill="{RED}">fishbone</tspan> · <tspan fill="{RED}">blameless postmortems</tspan> · <tspan fill="{RED}">JTBD</tspan> · <tspan fill="{RED}">metric trees</tspan></text>
  </g>"""
    save("pm-notes.svg", svg(W, H, body, defs, style, "PM field notes"))


# ======================================================== FEATURED (mockups)
def build_featured():
    items = [
        dict(file="bluetrace", shot="shots/bluetrace.jpg", url="bluetrace-1oys.onrender.com", num="01",
             name="BlueTrace", chip="GROUP LEAD · AP 2026",
             points=["Rebuilds Bengaluru's lost lakes from the satellite record (1984–99 vs today).",
                     "Flags buildings sitting on former water and ranks them by catchment blocked.",
                     "Answers plot questions from a corpus where every number carries its source."],
             facts=["0 learned models", "works offline", "4-person team"]),
        dict(file="gcc-planner", shot="shots/india-gcc-planner.jpg", url="flexiple-chi.vercel.app", num="02",
             name="India GCC Planner", chip="PM ASSIGNMENT · FLEXIPLE",
             points=["A sourced first plan for setting up in India: model, city, cost, incentives.",
                     "Every figure links to its source; missing values say “Not published”.",
                     "260 automated checks against the live pages before every deploy."],
             facts=["TypeScript", "guided tour", "concept prototype"]),
    ]
    for it in items:
        W, H = 1200, 600
        with open(os.path.join(A, it["shot"]), "rb") as f:
            b64 = base64.b64encode(f.read()).decode()
        defs = (f'<clipPath id="scr"><rect x="40" y="76" width="800" height="500" rx="0"/></clipPath>'
                f'<filter id="sh" x="-10%" y="-10%" width="120%" height="130%"><feDropShadow dx="0" dy="18" stdDeviation="18" flood-color="{RED}" flood-opacity=".25"/></filter>'
                + DOTS_BG)
        style = (f"text{{font-family:{SANS}}} .mono{{font-family:{MONO}}}"
                 ".cur{animation:cur 7s ease-in-out infinite}"
                 "@keyframes cur{0%,10%{transform:translate(0,0)}35%,45%{transform:translate(-260px,-150px)}70%,80%{transform:translate(-120px,60px)}100%{transform:translate(0,0)}}"
                 ".rip{opacity:0;transform-box:fill-box;transform-origin:center;animation:rip 7s ease-out infinite}"
                 "@keyframes rip{0%,40%{opacity:0;transform:scale(.2)}42%{opacity:.9}55%,100%{opacity:0;transform:scale(2.4)}}"
                 ".live{animation:live 1.2s steps(1) infinite}@keyframes live{50%{opacity:.25}}"
                 ".in{opacity:0;animation:in .7s ease forwards}@keyframes in{from{opacity:0;transform:translateY(12px)}to{opacity:1;transform:none}}")
        pts = []
        y = 250
        for i, p in enumerate(it["points"]):
            for j, line in enumerate(wrap(p, 30)):
                bullet = "" if j else f'<tspan fill="{RED}">■</tspan> '
                pts.append(f'<text class="in" style="animation-delay:{.3 + i * .2:.1f}s" x="{902 if j else 880}" y="{y}" font-size="16" fill="#d9d9df">{bullet}{esc(line)}</text>')
                y += 22
            y += 14
        facts = []
        fx = 880
        for f_ in it["facts"]:
            w = len(f_) * 7.6 + 20
            facts.append(f'<rect x="{fx}" y="{y + 6}" width="{w:.0f}" height="26" rx="4" fill="#1b1b1f" stroke="#2f2f35"/>'
                         f'<text x="{fx + 10}" y="{y + 24}" class="mono" font-size="12" fill="#bdbdc5">{esc(f_)}</text>')
            fx += w + 8
            if fx > 1100:
                fx, y = 880, y + 34
        body = f"""
  <rect width="{W}" height="{H}" rx="22" fill="{INK}"/>
  <rect width="{W}" height="{H}" rx="22" fill="url(#dots)"/>
  <g filter="url(#sh)">
    <rect x="40" y="40" width="800" height="536" rx="12" fill="#1a1a1d" stroke="#2e2e33"/>
    <circle cx="64" cy="58" r="6" fill="{RED}"/><circle cx="84" cy="58" r="6" fill="{RED_D}"/><circle cx="104" cy="58" r="6" fill="#3a3a40"/>
    <rect x="300" y="47" width="280" height="22" rx="11" fill="#0f0f11"/>
    <text x="440" y="62" text-anchor="middle" class="mono" font-size="11.5" fill="#9a9aa2">{it["url"]}</text>
    <image clip-path="url(#scr)" x="40" y="76" width="800" height="500" href="data:image/jpeg;base64,{b64}" xlink:href="data:image/jpeg;base64,{b64}"/>
  </g>
  <g class="cur" transform="translate(0,0)">
    <circle class="rip" cx="590" cy="400" r="14" fill="none" stroke="{RED}" stroke-width="3"/>
    <path d="M584 390 l0 26 l7 -6 l5 11 l5 -2 l-5 -11 l9 0 z" fill="#fff" stroke="#000" stroke-width="1.5"/>
  </g>
  {pixel_text(it["num"], 880, 60, 8, RED)}
  <circle class="live" cx="1112" cy="80" r="6" fill="{RED}"/><text x="1124" y="85" class="mono" font-size="12" fill="#fff">LIVE</text>
  <text x="880" y="166" font-size="34" font-weight="800" fill="#fff">{esc(it["name"])}</text>
  <rect x="880" y="184" width="{len(it["chip"]) * 7.8 + 22:.0f}" height="26" fill="{RED}"/>
  <text x="891" y="202" class="mono" font-size="12" font-weight="700" fill="#fff" letter-spacing="1">{esc(it["chip"])}</text>
  {''.join(pts)}
  {''.join(facts)}"""
        save(f"featured-{it['file']}.svg", svg(W, H, body, defs, style, it["name"]))


# ============================================================ COLLECTIBLE CARDS
CARDS = [
    ("finzo", "Finzo", "AI · FINTECH", "coin", "AI that automates taxation end to end: parse the documents, get filing-ready reports.", ["Python", "Jupyter"]),
    ("pinder", "Pinder", "CONSUMER · WEB", "heart", "Swipe to find your study partner. Live compatibility scores, swipe physics, undo.", ["HTML", "CSS", "Vanilla JS"]),
    ("hp-pulse", "HP-Pulse", "DATA · B2B", "pulse", "B2B lead intelligence for HPCL: tenders, news and directories, scraped politely.", ["Python", "SQLite"]),
    ("arthakram", "Arthakram Research", "AI · TOOLING", "lens", "Case-competition research, sped up with Gemini 2.5 Flash.", ["Gemini", "HTML"]),
    ("ignis", "Ignis", "SIM · SPACE", "rocket", "Design, test and launch virtual rockets through mission scenarios. Built with SASTxNST.", ["TypeScript"]),
    ("clash", "Clash of Empires", "GAME DESIGN", "castle", "Turn-based strategy concept: territory, diplomacy, betrayal and legacy.", ["Design doc"]),
]


def build_cards():
    for n, (slug, name, typ, icon, desc, stack) in enumerate(CARDS, 1):
        W, H = 580, 340
        ic = ICONS[icon]
        ipx = 8
        iw, ih = len(ic[0]) * ipx, len(ic) * ipx
        defs = (f'<clipPath id="c"><rect x="6" y="6" width="{W - 12}" height="{H - 12}" rx="16"/></clipPath>'
                f'<clipPath id="art"><rect x="22" y="22" width="{W - 44}" height="148" rx="10"/></clipPath>'
                f'<pattern id="d" width="10" height="10" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.3" fill="{RED}" fill-opacity=".35"/></pattern>'
                f'<linearGradient id="edge" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{RED_L}"/><stop offset=".5" stop-color="{RED}"/><stop offset="1" stop-color="{RED_DD}"/></linearGradient>'
                f'<linearGradient id="holo" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".16"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'
                f'<radialGradient id="g" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{RED}" stop-opacity=".5"/><stop offset="1" stop-color="{RED}" stop-opacity="0"/></radialGradient>')
        style = (f"text{{font-family:{SANS}}} .mono{{font-family:{MONO}}}"
                 f".holo{{animation:holo 4.5s ease-in-out {-(n * .7):.1f}s infinite}}@keyframes holo{{0%{{transform:translateX(-500px) skewX(-20deg)}}60%,100%{{transform:translateX(800px) skewX(-20deg)}}}}"
                 ".bob{animation:bob 1.2s steps(1) infinite}@keyframes bob{50%{transform:translateY(-6px)}}")
        stack_svg, sx = [], 24
        for s in stack:
            w = len(s) * 7.6 + 18
            stack_svg.append(f'<rect x="{sx}" y="286" width="{w:.0f}" height="26" rx="13" fill="#1d1d21" stroke="#34343a"/>'
                             f'<text x="{sx + w / 2:.0f}" y="303" text-anchor="middle" class="mono" font-size="12" fill="#cfcfd6">{esc(s)}</text>')
            sx += w + 8
        gems_on, gems_off = "◆" * (1 + n % 3), "◆" * (2 - n % 3)
        d_lines = "".join(f'<text x="24" y="{242 + i * 22}" font-size="15.5" fill="#b7b7bf">{esc(l)}</text>' for i, l in enumerate(wrap(desc, 64)[:2]))
        body = f"""
  <rect x="2" y="2" width="{W - 4}" height="{H - 4}" rx="18" fill="url(#edge)"/>
  <g clip-path="url(#c)">
    <rect width="{W}" height="{H}" fill="#101012"/>
    <g clip-path="url(#art)">
      <rect x="22" y="22" width="{W - 44}" height="148" fill="#160707"/>
      <rect x="22" y="22" width="{W - 44}" height="148" fill="url(#d)"/>
      <circle cx="{W / 2}" cy="96" r="110" fill="url(#g)"/>
      <g class="bob">{sprite(ic, W / 2 - iw / 2, 96 - ih / 2, ipx, ICON_PAL)}</g>
    </g>
    <rect x="22" y="22" width="{W - 44}" height="148" rx="10" fill="none" stroke="#3a1010"/>
    <rect x="34" y="34" width="{len(typ) * 7.8 + 20:.0f}" height="24" fill="#000" fill-opacity=".7"/>
    <text x="44" y="51" class="mono" font-size="12" fill="#fff" letter-spacing="1">{esc(typ)}</text>
    {pixel_text(f"#{n:02d}", W - 34 - ptext_w(f"#{n:02d}", 3), 38, 3, WHITE)}
    <text x="24" y="212" font-size="28" font-weight="800" fill="#fff">{esc(name)}</text>
    <text x="{W - 24}" y="212" text-anchor="end" font-size="16" fill="{RED}">{gems_on}<tspan fill="#3a3a40">{gems_off}</tspan></text>
    {d_lines}
    {''.join(stack_svg)}
    <text x="{W - 24}" y="304" text-anchor="end" class="mono" font-size="12.5" font-weight="700" fill="{RED}">VIEW REPO →</text>
    <rect class="holo" x="0" y="-40" width="160" height="{H + 80}" fill="url(#holo)"/>
  </g>"""
        save(f"cards/{slug}.svg", svg(W, H, body, defs, style, name))


# =================================================================== HOTBAR
def build_hotbar():
    W, H = 1200, 450
    rows = [("DEV", [("PY", "PYTHON"), ("JAVA", "JAVA"), ("TS", "TYPESCRIPT"), ("JS", "JAVASCRIPT"),
                     ("UI", "HTML + CSS"), ("SQL", "SQLITE / SQL"), ("GIT", "GIT + GITHUB"), ("AI", "GEMINI / LLM APIS"), ("C++", "C / C++ (DSA)")]),
            ("PM", [("JTBD", "JOBS TO BE DONE"), ("RCA", "ROOT-CAUSE ANALYSIS"), ("KPI", "METRIC TREES"), ("USR", "PERSONAS"),
                    ("5Y", "5 WHYS"), ("FSH", "FISHBONE"), ("PRD", "PROBLEM FRAMING"), ("PRT", "PROTOTYPING"), ("SRC", "SOURCED RESEARCH")])]
    slot, pitch = 100, 112
    x0 = (W - (9 * pitch - (pitch - slot))) // 2
    period = 9 * 1.1
    style = (f"text{{font-family:{MONO}}}"
             f".sel{{animation:sel {period:.1f}s steps(9) infinite}}@keyframes sel{{to{{transform:translateX({9 * pitch}px)}}}}"
             f".tip{{opacity:0;animation:tip {period:.1f}s steps(1) infinite}}@keyframes tip{{0%{{opacity:1}}11.1%,100%{{opacity:0}}}}"
             ".xp{animation:xp 2.4s cubic-bezier(.2,.8,.2,1) both}@keyframes xp{from{transform:scaleX(0)}}"
             ".glint{animation:gl 2s ease-in-out infinite}@keyframes gl{50%{opacity:.4}}")
    out = [f'<rect width="{W}" height="{H}" rx="22" fill="{INK}"/><rect width="{W}" height="{H}" rx="22" fill="url(#dots)"/>']
    for r, (label, items) in enumerate(rows):
        y = 70 + r * 170
        out.append(f'<text x="{x0}" y="{y - 14}" font-size="13" fill="{RED}" letter-spacing="3">HOTBAR · {label}</text>')
        out.append(f'<rect x="{x0 - 10}" y="{y - 6}" width="{9 * pitch - (pitch - slot) + 20}" height="{slot + 12}" fill="#000"/>')
        for i, (ab, full) in enumerate(items):
            sx = x0 + i * pitch
            out.append(f'<rect x="{sx}" y="{y}" width="{slot}" height="{slot}" fill="#1b1b1f"/>'
                       f'<path d="M{sx} {y + slot} V{y} H{sx + slot}" stroke="#08080a" stroke-width="6" fill="none"/>'
                       f'<path d="M{sx + slot} {y} V{y + slot} H{sx}" stroke="#34343b" stroke-width="6" fill="none"/>')
            px = 5 if len(ab) <= 2 else 4 if len(ab) == 3 else 3
            tw = ptext_w(ab, px)
            out.append(pixel_text(ab, sx + slot / 2 - tw / 2 + 3, y + slot / 2 - 3.5 * px + 3, px, "#000", extra='opacity=".5"'))
            out.append(pixel_text(ab, sx + slot / 2 - tw / 2, y + slot / 2 - 3.5 * px, px, RED if r == 0 else WHITE))
            # tooltip
            tip_w = len(full) * 8.6 + 24
            tx = min(max(sx + slot / 2 - tip_w / 2, 20), W - 20 - tip_w)
            out.append(f'<g class="tip" style="animation-delay:{i * 1.1:.1f}s"><rect x="{tx:.0f}" y="{y + slot + 14}" width="{tip_w:.0f}" height="28" fill="#120016" stroke="{RED}" stroke-width="2"/>'
                       f'<text x="{tx + tip_w / 2:.0f}" y="{y + slot + 33}" text-anchor="middle" font-size="13" fill="#fff">{esc(full)}</text></g>')
        out.append(f'<g class="sel"><rect x="{x0 - 6}" y="{y - 6}" width="{slot + 12}" height="{slot + 12}" fill="none" stroke="#fff" stroke-width="5"/>'
                   f'<rect x="{x0 - 6}" y="{y - 6}" width="{slot + 12}" height="{slot + 12}" fill="none" stroke="{RED}" stroke-width="2"/></g>')
    # XP bar
    xy = 70 + 170 + slot + 92
    bw = 9 * pitch - (pitch - slot)
    out.append(f'<rect x="{x0}" y="{xy}" width="{bw}" height="14" fill="#000"/>')
    out.append(f'<g class="xp" style="transform-origin:{x0}px {xy}px"><rect x="{x0 + 2}" y="{xy + 2}" width="{bw * .42:.0f}" height="10" fill="{RED}"/>'
               f'<rect x="{x0 + 2}" y="{xy + 2}" width="{bw * .42:.0f}" height="3" fill="{RED_L}"/></g>')
    out += [f'<rect x="{x0 + k * bw / 18:.0f}" y="{xy}" width="2" height="14" fill="#000"/>' for k in range(1, 18)]
    out.append(f'<text class="glint" x="{W / 2}" y="{xy - 8}" text-anchor="middle" font-size="14" fill="{RED_L}">XP · AI/ML TRAINING ARC · 42%</text>')
    save("hotbar.svg", svg(W, H, "".join(out), DOTS_BG, style, "Inventory"))


# ============================================================== ACHIEVEMENTS
def build_achievements():
    W, H = 1200, 300
    items = [("flag", "Squad Leader", "Led team BlueTrace (AP 2026), four builders."),
             ("board", "Teach It Back", "Ran PM sessions: product breakdown and RCA."),
             ("ship", "Show, Don't Tell", "Answered a PM assignment with a live prototype."),
             ("branch", "Open Season", "Hacktoberfest 2025: DSA and C contributions.")]
    style = (f"text{{font-family:{SANS}}} .mono{{font-family:{MONO}}}"
             ".t{opacity:0;animation:t .8s cubic-bezier(.2,.9,.2,1.2) forwards}"
             "@keyframes t{from{opacity:0;transform:translateX(60px)}to{opacity:1;transform:none}}"
             ".shine{animation:sh 3.5s ease-in-out infinite}@keyframes sh{0%{transform:translateX(-200px)}50%,100%{transform:translateX(700px)}}")
    defs = DOTS_BG + "".join(f'<clipPath id="tc{i}"><rect x="{36 + (i % 2) * 576}" y="{36 + (i // 2) * 124}" width="552" height="104"/></clipPath>' for i in range(4))
    out = [f'<rect width="{W}" height="{H}" rx="22" fill="{INK}"/><rect width="{W}" height="{H}" rx="22" fill="url(#dots)"/>']
    for i, (ic, title, desc) in enumerate(items):
        x, y = 36 + (i % 2) * 576, 36 + (i // 2) * 124
        out.append(f'<g class="t" style="animation-delay:{.2 + i * .35:.2f}s">'
                   f'<rect x="{x}" y="{y}" width="552" height="104" fill="#1c1c20" stroke="#000" stroke-width="6"/>'
                   f'<path d="M{x + 6} {y + 98} V{y + 6} H{x + 546}" stroke="#34343b" stroke-width="3" fill="none"/>'
                   f'<rect x="{x + 20}" y="{y + 20}" width="64" height="64" fill="#0f0f12" stroke="{RED}" stroke-width="2"/>'
                   f'{sprite(ICONS[ic], x + 28, y + 28, 6, ICON_PAL)}'
                   f'{pixel_text("ACHIEVEMENT UNLOCKED!", x + 104, y + 22, 2, RED)}'
                   f'<text x="{x + 104}" y="{y + 64}" font-size="22" font-weight="800" fill="#fff">{esc(title)}</text>'
                   f'<text x="{x + 104}" y="{y + 88}" font-size="14.5" fill="#a9a9b2">{esc(desc)}</text>'
                   f'<g clip-path="url(#tc{i})"><rect class="shine" style="animation-delay:{i * .6:.1f}s" x="{x}" y="{y}" width="60" height="104" fill="#fff" opacity=".06" transform="skewX(-20)"/></g>'
                   f'</g>')
    save("achievements.svg", svg(W, H, "".join(out), defs, style, "Achievements"))


# =================================================================== FOOTER
def build_footer():
    W, H = 1200, 200
    msg = "RANGER OUT"
    px = 8
    tw = ptext_w(msg, px)
    x0 = (W - tw) // 2 // 8 * 8
    style = (f"text{{font-family:{MONO}}}"
             ".sw{animation:sw 3s ease-in-out infinite}@keyframes sw{0%{transform:translateX(-300px)}100%{transform:translateX(1500px)}}"
             ".fl{animation:fl 5s ease-in-out infinite alternate}@keyframes fl{to{transform:translateY(-14px)}}")
    defs = (f'<pattern id="led" width="8" height="8" patternUnits="userSpaceOnUse"><circle cx="4" cy="4" r="3.1" fill="#fff"/></pattern>'
            f'<pattern id="dim" width="8" height="8" patternUnits="userSpaceOnUse"><circle cx="4" cy="4" r="2.8" fill="#1d0606"/></pattern>'
            f'<mask id="m"><rect width="{W}" height="{H}" fill="url(#led)"/></mask>'
            f'<linearGradient id="band" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'
            f'<filter id="bl"><feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>')
    body = f"""
  <rect width="{W}" height="{H}" rx="22" fill="{INK}"/>
  <rect x="{x0 - 48}" y="32" width="{tw + 96}" height="88" fill="url(#dim)"/>
  <g mask="url(#m)" filter="url(#bl)">
    {pixel_text(msg, x0, 48, px, RED)}
    <g mask="url(#m)"><rect class="sw" x="0" y="40" width="200" height="72" fill="url(#band)" opacity=".85"/></g>
  </g>
  <g class="fl" opacity=".9">{cube(150, 80, 16, RED_L, RED, RED_D)}</g>
  <g class="fl" style="animation-delay:-2s" opacity=".6">{cube(1060, 110, 12, RED_L, RED, RED_D)}</g>
  <text x="{W / 2}" y="160" text-anchor="middle" font-size="13" fill="{MUTED}" letter-spacing="5">COURAGE · CODE · CONSISTENCY</text>"""
    save("footer.svg", svg(W, H, body, defs, style, "Ranger out"))


if __name__ == "__main__":
    build_hero()
    build_headers()
    build_player_card()
    build_pm_notes()
    build_featured()
    build_cards()
    build_hotbar()
    build_achievements()
    build_footer()
