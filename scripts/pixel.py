"""Tiny pixel-art toolkit: a pixel canvas, a few sprites, clean SVG cards.

Standard library only. Pictures are pixels; words are normal type.
"""
from html import escape

P = dict(
    ink="#3b2a5c", night="#2f2150", dusk="#4a3578", plum="#6b4fa0", violet="#8e6cc4",
    lilac="#b497e0", lav="#d3c0f0", mist="#e9defa", cream="#fff8ea", butter="#f6e3bd",
    wood="#dcb993", bark="#a9805f", pink="#f2a9c8", rose="#d9739f", mint="#a6d8b8",
    leaf="#6fae8c", moss="#47806a", skin="#f2c9a8", tan="#dda583", white="#ffffff",
)

FONT = "ui-rounded,'SF Pro Rounded','Segoe UI',system-ui,-apple-system,'Helvetica Neue',Arial,sans-serif"


def text(s, x, y, size=17, fill="ink", weight=400, anchor="start"):
    """Clean, readable type. y is the baseline."""
    return (f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{P.get(fill, fill)}" '
            f'text-anchor="{anchor}">{escape(s)}</text>')


class Canvas:
    """Pixels on a grid, exported as one path per colour."""
    def __init__(self): self.px = {}
    def dot(self, x, y, c): self.px[int(x), int(y)] = P.get(c, c)
    def rect(self, x, y, w, h, c):
        for j in range(int(h)):
            for i in range(int(w)): self.dot(x + i, y + j, c)
        return self
    def box(self, x, y, w, h, c, edge="ink"):
        """Filled rectangle with a one-pixel outline and clipped corners."""
        self.rect(x + 1, y, w - 2, h, edge); self.rect(x, y + 1, w, h - 2, edge)
        return self.rect(x + 1, y + 1, w - 2, h - 2, c)
    def oval(self, cx, cy, rx, ry, c):
        for y in range(int(cy - ry), int(cy + ry) + 1):
            for x in range(int(cx - rx), int(cx + rx) + 1):
                if ((x - cx) / (rx + .3)) ** 2 + ((y - cy) / (ry + .3)) ** 2 <= 1: self.dot(x, y, c)
        return self
    def line(self, x0, y0, x1, y1, c, w=1):
        n = max(abs(x1 - x0), abs(y1 - y0), 1)
        for i in range(n + 1):
            self.rect(round(x0 + (x1 - x0) * i / n), round(y0 + (y1 - y0) * i / n), w, 1, c)
        return self
    def art(self, x, y, rows, key):
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch in key: self.dot(x + i, y + j, key[ch])
        return self
    def svg(self, s=3, cls="", style="", x=0, y=0):
        by = {}
        for (px, py), c in self.px.items(): by.setdefault(c, {}).setdefault(py, []).append(px)
        out = []
        for c, rows in by.items():
            d = []
            for py, xs in sorted(rows.items()):
                xs.sort(); start = prev = xs[0]
                for v in xs[1:] + [None]:
                    if v is None or v != prev + 1:
                        n = (prev - start + 1) * s
                        d.append(f"M{start*s} {py*s}h{n}v{s}h-{n}z"); start = v
                    prev = v
            out.append(f'<path fill="{c}" d="{"".join(d)}"/>')
        body = "".join(out)
        # Position on an outer group so CSS transforms on the inner one never override it.
        if cls or style: body = f'<g class="{cls}" style="{style}">{body}</g>'
        return f'<g transform="translate({x} {y})" shape-rendering="crispEdges">{body}</g>'


CSS = """
.tw{animation:tw 2.6s steps(2,jump-none) infinite}
.bob{animation:bob 2.4s steps(1) infinite}
.sway{animation:sway 3.6s steps(1) infinite}
.blink{animation:blink 4.6s steps(1) infinite}
.tap{animation:bob .5s steps(1) infinite}
.puff{animation:puff 3s steps(6) infinite}
@keyframes tw{0%,100%{opacity:1}50%{opacity:.25}}
@keyframes bob{0%,100%{transform:translateY(0)}50%{transform:translateY(3px)}}
@keyframes sway{0%,100%{transform:translateX(0)}25%{transform:translateX(3px)}75%{transform:translateX(-3px)}}
@keyframes blink{0%,100%{opacity:0}94%{opacity:1}}
@keyframes puff{0%{opacity:0;transform:translateY(6px)}40%{opacity:.8}100%{opacity:0;transform:translateY(-12px)}}
"""
CALM = "@media (prefers-reduced-motion:reduce){*{animation:none!important}.blink,.puff,.move{opacity:0}}"


def document(w, h, title, desc, body, css="", bg="#fffaf1"):
    """A soft rounded card."""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'role="img" aria-labelledby="t d" font-family="{FONT}"><title id="t">{escape(title)}</title>'
            f'<desc id="d">{escape(desc)}</desc><style>{CSS}{css}{CALM}</style>'
            f'<clipPath id="card"><rect width="{w}" height="{h}" rx="22"/></clipPath>'
            f'<g clip-path="url(#card)"><rect width="{w}" height="{h}" fill="{bg}"/>{body}</g></svg>')


# --- sprites shared between panels -------------------------------------------------
KEY = dict(h="ink", H="plum", s="skin", t="tan", e="night", w="white", b="pink", m="rose",
           c="lilac", C="violet", o="cream", p="pink", P="rose", l="lav")
_HALF = """
.......PPPPP
.....PPhhhhh
....PhhhhhHH
...PhhhhHHHh
...hhhhHHhhh
..hhhhhhhhhh
..hhhhhhhhhh
.phhhhhhhhhs
pPhhhhshhhss
pPhhhsssshss
pPhhssssssss
pPhhsseewsss
pPhhsseeesss
pPhhsseeesss
.phhsbbsssss
..hhhbssssmm
..hhhhssssss
..hhhhhsssss
..hhhhhhtttt
..hhhhcctttt
..hhhccccooo
.hhhccccccoc
.hhcccccccoc
..hccccccccc
..cccCcccccc
..cccCcccccc
..cccCcccccc
..cccCcccccc
""".split()
HERO = [a + a[::-1] for a in _HALF]
# Both eyes catch the light from the same side.
for i in (11,):
    HERO[i] = HERO[i][:12] + "ssseewsshhPp"

def potted(c, x, y, kind="leafy"):
    """Plant whose pot sits at (x, y) = top-left of the pot."""
    if kind == "leafy":
        for dx, dy, tx, ty in ((5, 0, -3, -14), (5, 0, 3, -20), (6, 0, 10, -19), (6, 0, 15, -12)):
            c.line(x+dx, y+dy, x+tx, y+ty, "moss")
            c.oval(x+tx, y+ty, 3, 4, "moss"); c.oval(x+tx, y+ty-1, 2, 3, "leaf"); c.dot(x+tx-1, y+ty-2, "mint")
    if kind == "flower":
        c.line(x+5, y, x+5, y-9, "moss"); c.rect(x+2, y-4, 3, 2, "leaf"); c.rect(x+6, y-6, 3, 2, "leaf")
        bloom(c, x+5, y-11)
    return c

def pot(c, x, y, w=12, col="cream", edge="ink"):
    c.box(x-1, y, w+1, 4, col, edge); c.box(x, y+3, w-1, 8, col, edge)
    c.rect(x+2, y+6, w-5, 1, "pink")

def bloom(c, x, y, petal="lilac", shade="violet", mid="butter"):
    for dx, dy in ((0, -3), (3, 0), (0, 3), (-3, 0)): c.rect(x+dx-1, y+dy-1, 3, 3, petal)
    for dx, dy in ((-1, -4), (3, -1), (-1, 4), (-4, 1)): c.dot(x+dx, y+dy, shade)
    c.rect(x-1, y-1, 3, 3, mid); c.dot(x+1, y+1, "wood")

def bud(c, x, y):
    c.rect(x-1, y-3, 3, 6, "lilac"); c.rect(x-2, y-1, 5, 3, "lilac"); c.dot(x, y-4, "violet")
    c.rect(x-2, y+2, 5, 2, "leaf"); c.dot(x-1, y-2, "lav")

def sprout(c, x, y):
    c.rect(x, y-1, 1, 5, "moss"); c.rect(x-3, y-3, 3, 2, "leaf"); c.rect(x+1, y-4, 3, 2, "mint"); c.dot(x-3, y-4, "leaf")
