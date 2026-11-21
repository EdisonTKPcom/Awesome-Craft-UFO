#!/usr/bin/env python3
"""Night-sky pixel banner for Awesome Craft UFO. Original scene, no brand marks."""
from pathlib import Path

P = 8
W = 100
H = 34  # 800x272
out = []


def r(x, y, w, h, c, cls=None, extra=""):
    a = f' class="{cls}"' if cls else ""
    out.append(
        f'<rect x="{x*P}" y="{y*P}" width="{w*P}" height="{h*P}" fill="{c}"{a}{extra}/>'
    )


F = {
    "A": ["010", "101", "111", "101", "101"],
    "C": ["011", "100", "100", "100", "011"],
    "F": ["111", "100", "110", "100", "100"],
    "O": ["111", "101", "101", "101", "111"],
    "R": ["110", "101", "110", "101", "101"],
    "T": ["111", "010", "010", "010", "010"],
    "U": ["101", "101", "101", "101", "011"],
    " ": ["000", "000", "000", "000", "000"],
}

style = """
<style>
.tw{animation:tw 2.4s steps(2) infinite}
.tw2{animation:tw 3.1s steps(2) infinite .8s}
.tw3{animation:tw 1.9s steps(2) infinite 1.4s}
@keyframes tw{0%,100%{opacity:1}50%{opacity:.15}}
.glow{animation:glow 1.6s steps(3) infinite}
.glow2{animation:glow 1.8s steps(3) infinite .5s}
.glow3{animation:glow 2s steps(3) infinite 1s}
@keyframes glow{0%,100%{opacity:.35}50%{opacity:1}}
.led{animation:led 1.2s steps(2) infinite}
.led2{animation:led 1.6s steps(2) infinite .4s}
@keyframes led{0%,100%{opacity:1}50%{opacity:.2}}
</style>
"""


def glyph(ch, x, y, col="#e8f0e8"):
    rows = F[ch]
    for dy, row in enumerate(rows):
        for dx, bit in enumerate(row):
            if bit == "1":
                r(x + dx, y + dy, 1, 1, col)


# Deep night sky (no workshop floor — this is a rooftop / field)
sky = ["#07080e", "#0a0c16", "#0d1020", "#101428", "#141830", "#181c36"]
for i, c in enumerate(sky):
    r(0, i * 4, W, 4 if i < 5 else 10, c)
# ground / roof
r(0, 26, W, 8, "#1a1620")
r(0, 26, W, 1, "#2a2430")
for x in range(0, W, 10):
    r(x, 27, 1, 7, "#140e18")

title = "CRAFT UFO"
tx, ty = 32, 2
for i, ch in enumerate(title):
    glyph(ch, tx + i * 4, ty, "#e8f0e8")

# Stars
stars = [
    (6, 8, "tw"), (12, 11, "tw2"), (18, 7, "tw3"), (24, 13, "tw"),
    (30, 9, "tw2"), (38, 12, "tw3"), (48, 8, "tw"), (56, 11, "tw2"),
    (64, 7, "tw3"), (72, 10, "tw"), (80, 8, "tw2"), (88, 12, "tw3"),
    (94, 9, "tw"), (8, 16, "tw2"), (22, 18, "tw"), (44, 16, "tw3"),
    (68, 15, "tw2"), (84, 17, "tw"), (96, 16, "tw3"),
]
for x, y, cls in stars:
    r(x, y, 1, 1, "#e8f0e8", cls)

# Meteor / fireball streak (observational, not a craft claim)
r(14, 10, 1, 1, "#f4e0a0", "glow")
r(15, 11, 1, 1, "#f4e0a0")
r(16, 12, 2, 1, "#e8c84a", "glow2")
r(18, 13, 2, 1, "#c8a060")
r(20, 14, 1, 1, "#8a6040")

# Ambiguous distant light (a point, not a saucer)
r(60, 11, 2, 2, "#d8e0f0", "glow")
r(59, 12, 1, 1, "#8a9ab0", "glow2")

# Rooftop all-sky camera dome on a short mount (generic)
r(40, 24, 8, 2, "#4a4638")
r(42, 22, 4, 2, "#3a444c")
r(41, 19, 6, 3, "#c8d0d4")
r(42, 18, 4, 1, "#d8e0e4")
r(43, 20, 2, 2, "#7ec8c0", "glow3")
r(44, 21, 1, 1, "#5ae07a", "led")

# Small satellite dish / antenna to the right (identification gear)
r(70, 23, 3, 5, "#4a5560")
r(69, 20, 5, 3, "#6a7a84")
r(70, 19, 3, 1, "#8a9aa4")
r(71, 18, 1, 1, "#5ae07a", "led2")

# Low building silhouette on the left
r(4, 22, 14, 6, "#241820")
r(6, 20, 4, 2, "#2a2018")
r(16, 18, 2, 8, "#241820")
r(8, 23, 1, 1, "#e8c84a", "led")
r(12, 23, 1, 1, "#e8c84a", "led2")

svg = (
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W*P} {H*P}" '
    f'width="{W*P}" height="{H*P}" shape-rendering="crispEdges">'
    f"{style}{''.join(out)}</svg>\n"
)
dest = Path(__file__).resolve().parent / "assets" / "craft-ufo.svg"
dest.parent.mkdir(exist_ok=True)
dest.write_text(svg)
print("wrote", dest, "rects", len(out))
