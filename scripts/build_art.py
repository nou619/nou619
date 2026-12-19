"""Draws every static panel into assets/. Run: python scripts/build_art.py"""
from pathlib import Path
from pixel import *

OUT = Path(__file__).resolve().parent.parent / "assets"
OUT.mkdir(exist_ok=True)


def save(name, *args):
    (OUT / f"{name}.svg").write_text(document(*args), encoding="utf-8", newline="\n")


def critter(x, y):
    """The default GitHub identicon of this account, adopted as a pet."""
    c = Canvas()
    for j, row in enumerate(["..#.#..", ".......", "..###..", ".#####.", "..#.#.."]):
        for i, ch in enumerate(row):
            if ch == "#": c.rect(i*2, j*2, 2, 2, "pink")
    c.rect(4, 4, 6, 1, "mist")
    return c.svg(3, "bob", "animation-duration:1.4s", x, y)


def sky(w, h, seed=7, moon=True):
    c = Canvas()
    for y in range(h):
        t = y / h * 3
        lo, hi = [("night", "dusk"), ("dusk", "plum"), ("plum", "violet")][min(2, int(t))]
        f = t - int(t)
        bayer = [[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]
        for x in range(w):
            c.dot(x, y, hi if f > (bayer[y % 4][x % 4] + .5) / 16 else lo)
    if moon:
        mx, my = w - 17, 15
        c.oval(mx, my, 9, 9, "butter"); c.oval(mx-1, my-1, 7, 7, "cream")
        for dx, dy in ((3, 2), (-3, 4), (-2, -4)): c.rect(mx+dx, my+dy, 2, 2, "butter")
    s = c.svg(3)
    r = seed
    for i in range(26):
        r = (r * 1103515245 + 12345) % 2**31; x = r // 7 % w
        r = (r * 1103515245 + 12345) % 2**31; y = r // 7 % max(8, int(h * .8))
        if moon and abs(x-(w-17)) < 13 and abs(y-15) < 13: continue
        st = Canvas()
        if i % 5 == 0:
            st.rect(1, 0, 1, 3, "cream"); st.rect(0, 1, 3, 1, "cream")
        else: st.dot(0, 0, "mist")
        s += st.svg(3, "tw", f"animation-delay:-{i*.37:.2f}s;animation-duration:{2+i%4*.7:.1f}s", x*3, y*3)
    return s


def window(w, h, x, y, moon=True):
    """Window frame with a live night sky, w x h in pixels."""
    f = Canvas(); f.rect(0, 0, w+8, h+8, "ink"); f.rect(1, 1, w+6, h+6, "cream"); f.rect(3, 3, w+2, h+2, "ink")
    sill = Canvas(); sill.box(0, 0, w+14, 6, "cream"); sill.rect(1, 4, w+12, 1, "butter")
    shoot = Canvas(); shoot.rect(0, 0, 3, 1, "white"); shoot.rect(3, 1, 4, 1, "lav"); shoot.rect(7, 2, 5, 1, "lilac")
    return (f'<g transform="translate({x} {y})">{f.svg(3)}<g transform="translate(12 12)">{sky(w, h, moon=moon)}'
            f'<g class="move shoot">{shoot.svg(3, "", "", w*3-90, 60)}</g></g>{sill.svg(3, "", "", -9, (h+7)*3)}</g>')


def crt_story():
    """On screen: messy rows -> rules sort them -> a finished report in an envelope."""
    s = ""
    for i in range(3):
        row = Canvas(); row.rect(0, 0, 5, 3, ("pink", "butter", "mint")[i]); row.rect(1, 1, 3, 1, "cream")
        s += f'<g class="packet" style="animation-delay:-{i*1.2:.1f}s">{row.svg(3, "", "", 0, 36)}</g>'
    gate = Canvas(); gate.rect(0, 0, 2, 22, "lilac"); gate.rect(0, 8, 2, 7, "cream")
    env = Canvas(); env.box(0, 0, 13, 10, "cream", "lilac")
    for i in range(5): env.dot(1+i, 1+i, "violet"); env.dot(11-i, 1+i, "violet")
    env.dot(6, 5, "violet")
    return s + gate.svg(3, "tw", "", 48, 9) + env.svg(3, "bob", "", 81, 27)


def desk_scene():
    """The right-hand side of the room: 144 x 112 pixels."""
    s = ""
    # shelf
    c = Canvas(); c.box(66, 22, 64, 5, "wood"); c.rect(67, 25, 62, 1, "bark")
    for x, h, col in ((70, 14, "violet"), (75, 12, "pink"), (80, 15, "mint"), (85, 11, "butter"), (90, 14, "lilac")):
        c.box(x, 22-h, 6, h, col); c.rect(x+2, 22-h+3, 2, 2, "cream")
    s += c.svg(3)
    v = Canvas(); pot(v, 113, 12, 12, "lav")
    for pts in (((115, 12), (110, 18), (109, 30), (111, 38)), ((122, 12), (128, 18), (127, 34), (129, 46))):
        for a, b in zip(pts, pts[1:]): v.line(*a, *b, "moss")
        for x, y in pts: v.rect(x-2, y, 3, 2, "leaf"); v.rect(x+1, y+3, 3, 2, "mint")
    v.oval(118, 9, 7, 4, "leaf"); v.rect(114, 7, 4, 2, "mint"); s += v.svg(3, "sway", "animation-duration:5s")
    # chair and character
    c = Canvas(); c.box(82, 56, 36, 40, "plum"); c.rect(85, 59, 30, 3, "violet"); s += c.svg(3)
    me = Canvas().art(0, 0, HERO, KEY)
    lids = Canvas()
    for x in (6, 15): lids.rect(x, 11, 4, 3, "skin"); lids.rect(x, 13, 3, 1, "ink")
    s += f'<g transform="translate(264 120)"><g class="bob">{me.svg(3)}{lids.svg(3, "blink")}</g></g>'
    # floor plant behind desk
    # desk
    c = Canvas(); c.box(2, 78, 138, 7, "wood"); c.rect(3, 79, 136, 2, "butter"); c.rect(3, 83, 136, 1, "bark")
    c.box(8, 84, 30, 28, "cream"); c.box(11, 88, 24, 9, "mist"); c.box(11, 99, 24, 9, "mist")
    c.rect(21, 92, 5, 1, "violet"); c.rect(21, 103, 5, 1, "violet"); c.box(128, 84, 7, 28, "wood")
    s += c.svg(3)
    # CRT
    c = Canvas(); c.box(16, 72, 34, 7, "lav"); c.box(8, 36, 54, 38, "mist"); c.rect(10, 70, 50, 2, "lav")
    c.box(12, 40, 46, 28, "night"); c.rect(53, 70, 3, 1, "leaf"); s += c.svg(3)
    s += f'<g transform="translate(39 123)">{crt_story()}</g>'
    scan = Canvas()
    for y in range(0, 26, 3): scan.rect(0, y, 44, 1, "plum")
    s += f'<g opacity=".25">{scan.svg(3, "", "", 39, 123)}</g>'
    # keyboard, hands, mug
    c = Canvas(); c.box(82, 74, 32, 6, "lav")
    for i in range(9): c.rect(84+i*3, 76, 2, 1, "cream")
    s += c.svg(3)
    for i, x in enumerate((90, 102)):
        h = Canvas(); h.box(x-1, 69, 7, 5, "lilac", "violet"); h.rect(x, 73, 5, 3, "skin"); h.rect(x, 75, 5, 1, "tan")
        s += h.svg(3, "tap", f"animation-delay:-{i*.25}s")
    c = Canvas(); c.box(122, 69, 9, 10, "pink"); c.box(130, 71, 4, 6, "pink"); c.rect(131, 73, 1, 2, "wood"); c.rect(125, 73, 3, 3, "cream")
    s += c.svg(3)
    for i in range(2):
        st = Canvas(); st.rect(1, 0, 1, 2, "cream"); st.rect(0, 2, 1, 2, "cream"); st.rect(1, 4, 1, 2, "cream")
        s += st.svg(3, "puff", f"animation-delay:-{i*1.5}s", 375+i*12, 186)
    return s + critter(150, 306)


def room(w, h, floor):
    c = Canvas(); c.rect(0, 0, w, h, "mist")
    c.rect(0, floor-3, w, 3, "cream"); c.rect(0, floor-4, w, 1, "lav")
    c.rect(0, floor, w, h-floor, "lav")
    return c.svg(3)


HERO_CSS = """
.packet{animation:pk 3.6s steps(24) infinite}
@keyframes pk{0%{transform:translateX(0);opacity:0}8%,60%{opacity:1}72%,100%{transform:translateX(84px);opacity:0}}
.shoot{animation:sh 11s steps(22) infinite;opacity:0}
@keyframes sh{0%,82%{opacity:0;transform:translate(0,0)}84%{opacity:1}94%,100%{opacity:0;transform:translate(-240px,80px)}}
"""
TITLE = ("Nour Ben Hnia's pixel room",
         "A pixel-art room at night. A character in a lilac hoodie and pink headphones types beside an old computer. "
         "On its screen, messy rows pass through a filter and become a letter. Plants sway and a pink pet bounces.")


def hero():
    s = room(280, 126, 106) + window(92, 62, 78, 72)
    c = Canvas(); potted(c, 12, 106); pot(c, 12, 106, 13); s += c.svg(3)
    c = Canvas(); potted(c, 106, 108, "flower"); pot(c, 106, 108, 12, "pink"); s += c.svg(3)
    rug = Canvas(); rug.oval(205, 122, 62, 3, "cream")
    s += rug.svg(3) + f'<g transform="translate(402 24)">{desk_scene()}</g>'
    save("room", 840, 378, *TITLE, s, HERO_CSS)


def plant(k, x, y, i, petal="lilac"):
    """Growth stage as a small pixel sprite: 1 sprout, 2 bud, 3 bloom."""
    c = Canvas()
    if k == 3: bloom(c, 6, 6, petal, {"lilac": "violet", "pink": "rose", "mint": "leaf"}[petal])
    elif k == 2: bud(c, 6, 6)
    else: sprout(c, 6, 6)
    return c.svg(2, "sway", f"animation-delay:-{i*.5}s", x-13, y-13)


def overlap():
    desc = ("Build and measure: behaviour reports. Build and decide: creator engine. Measure and decide: "
            "BreachWatch EU and microgreens research. All three: GUILT TRIP.")
    s = ""
    for i, (cx, cy, col) in enumerate(((250, 190, "lilac"), (390, 190, "pink"), (320, 306, "mint"))):
        s += f'<circle class="breathe" style="animation-delay:-{i*2}s" cx="{cx}" cy="{cy}" r="136" fill="{P[col]}" fill-opacity=".34"/>'
    s += text("Build", 100, 76, 24, "plum", 600, "middle") + text("Measure", 540, 76, 24, "plum", 600, "middle") + text("Decide", 504, 420, 24, "plum", 600, "middle")
    for ls, x, y in ((("Behaviour", "reports"), 320, 120), (("Creator", "engine"), 234, 274), (("BreachWatch,", "microgreens"), 408, 274)):
        for j, l in enumerate(ls): s += text(l, x, y+j*21, 17, "ink", 400, "middle")
    s += plant(3, 320, 206, 1, "lilac") + text("GUILT TRIP", 320, 243, 18, "ink", 700, "middle")
    save("overlap", 640, 470, "Where my work overlaps", desc, s,
         ".breathe{animation:br 8s ease-in-out infinite}@keyframes br{0%,100%{fill-opacity:.34}50%{fill-opacity:.22}}")


def impact():
    s = ""
    for i, (tag, col, big, a, b) in enumerate((("Measured", "mint", "43 → 88%", "of test fraud caught,", "after changing model"),
                                               ("By design", "lav", "469", "reports scheduled a year,", "none started by hand"),
                                               ("Estimate", "pink", "≈117 h", "a year, if each report", "took 15 min by hand"))):
        x = 28 + i*204
        s += f'<rect x="{x}" y="34" width="{len(tag)*9+26}" height="30" rx="15" fill="{P[col]}" fill-opacity=".6"/>' + text(tag, x+13, 55, 16, "ink", 600)
        s += text(big, x, 114, 34, "plum", 700) + text(a, x, 146, 16) + text(b, x, 168, 16)
    save("impact", 640, 204, "Impact", "Measured: fraud caught rose from 43 to 88 percent on test data. By design: 469 reports scheduled a year. Estimate: about 117 hours a year if each report took 15 minutes by hand.", s)


STEPS = [
    (1, "Sep 2025", "First scripts", "A meme bot and a search tool"),
    (1, "Oct 2025", "First models", "6.4 million payments, and a lesson about accuracy"),
    (2, "May 2026", "Data stories", "10,037 breach records become a GDPR brief"),
    (2, "Jun 2026", "First full automation", "A form goes in, a scored report comes out"),
    (3, "Jul 2026", "Internship system", "Three scheduled jobs for a medical learning platform"),
    (3, "Sep 2026", "My own question", "480 reviews and one hypothesis"),
]

def evolution():
    s = f'<path d="M160 52V{52+5*74}" stroke="{P["lav"]}" stroke-width="3" stroke-linecap="round"/>'
    for i, (k, d, t, b) in enumerate(STEPS):
        y = 52 + i*74
        s += f'<circle cx="160" cy="{y}" r="20" fill="#fffaf1"/>' + plant(k, 160, y, i)
        s += text(d, 124, y+6, 16, "plum", 400, "end") + text(t, 198, y-3, 19, "ink", 600) + text(b, 198, y+20, 16, "dusk")
    save("evolution", 640, 474, "How the projects grew", " ".join(f"{d}: {t}. {b}." for _, d, t, b in STEPS), s)


TREE = [
    ("Automate", "lilac", [(3, "Scheduled jobs"), (3, "n8n workflows"), (3, "Report delivery"), (2, "Reading messy APIs")]),
    ("Question", "pink", [(3, "Data cleaning"), (3, "Framing a test"), (2, "Power BI"), (2, "SQL, Postgres")]),
    ("Teach machines", "mint", [(3, "LLMs as reviewers"), (2, "Classifiers"), (1, "PyTorch"), (1, "Java, XML")]),
]

def tree():
    names = ("", "learning", "used in a project", "shipped in real work")
    desc = " ".join(f"{b}: " + ", ".join(f"{n} ({names[k]})" for k, n in items) + "." for b, _, items in TREE)
    grow = ".stem{stroke-dasharray:1;animation:grow 2.4s ease-out}@keyframes grow{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}"
    stem = lambda d: f'<path class="stem" pathLength="1" d="{d}" fill="none" stroke="{P["leaf"]}" stroke-width="3" stroke-linecap="round"/>'
    s = "".join(stem(f"M320 416C320 372 {x} 384 {x} 330V92") for x in (44, 254, 452))
    p = Canvas(); pot(p, 1, 0, 18); s += p.svg(3, "", "", 293, 412)
    for col, (name, petal, items) in enumerate(TREE):
        x = (44, 254, 452)[col]; s += text(name, x-12, 58, 21, "plum", 600)
        for i, (k, n) in enumerate(items): s += plant(k, x, 316-i*66, i+col, petal) + text(n, x+24, 322-i*66, 17)
    save("skill-tree", 640, 450, "Skill tree", desc, s, grow)
    s, y = stem("M44 750V40"), 48
    for col, (name, petal, items) in enumerate(TREE):
        s += text(name, 76, y+7, 22, "plum", 600); y += 48
        for i, (k, n) in enumerate(items): s += plant(k, 44, y, i+col, petal) + text(n, 76, y+6, 18); y += 44
        y += 16
    save("skill-tree-m", 400, 780, "Skill tree", desc, s, grow)


if __name__ == "__main__":
    hero(); overlap(); impact(); evolution(); tree()
    for k, n in ((1, "sprout"), (2, "bud"), (3, "bloom")):
        (OUT / f"{n}.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 26 26" width="26" height="26"><style>{CSS}{CALM}</style>{plant(k, 13, 13, k)}</svg>', encoding="utf-8", newline="\n")
    for f in sorted(OUT.glob("*.svg")): print(f.name, f.stat().st_size // 1024, "KB")
