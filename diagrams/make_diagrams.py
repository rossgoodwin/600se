#!/usr/bin/env python3
"""Draw the diagrams in img/ and the inline copy in index.html.

    python3 diagrams/make_diagrams.py

Proportions come from a photo and from memory. Nothing here is a
measurement, so please don't machine a part from these.
"""
import math, re, os
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
INK, SOFT, RED, PAPER, CARD = "#1F1C1A", "#6B6560", "#C0392B", "#F2F1EF", "#FFFFFF"
T1, T2, T3 = "#FFFFFF", "#E9E6E1", "#D5D0C9"
FONT = "font-family=\"Cousine,Menlo,Consolas,'DejaVu Sans Mono',monospace\""
C, S = math.cos(math.radians(30)), 0.5

def P(x, y, z): return ((x - z) * C, (x + z) * S - y)
def pts(ps): return " ".join(f"{a:.1f},{b:.1f}" for a, b in ps)
def poly(ps, fill, sw=1.6, st=INK): return f'<polygon points="{pts(ps)}" fill="{fill}" stroke="{st}" stroke-width="{sw}" stroke-linejoin="round"/>'
def line(a, b, st=INK, sw=1.6, extra=""): return f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="{st}" stroke-width="{sw}" {extra}/>'

def box(x, y, z, w, h, d, c=(T1, T2, T3), st=INK, sw=1.6):
    X, Y, Z = x + w, y + h, z + d
    return (poly([P(x, Y, z), P(X, Y, z), P(X, Y, Z), P(x, Y, Z)], c[0], sw, st)
          + poly([P(X, y, z), P(X, Y, z), P(X, Y, Z), P(X, y, Z)], c[2], sw, st)
          + poly([P(x, y, Z), P(X, y, Z), P(X, Y, Z), P(x, Y, Z)], c[1], sw, st))
def face(x, y, z, w, h, fill, sw=1.4, st=INK):
    return poly([P(x, y, z), P(x + w, y, z), P(x + w, y + h, z), P(x, y + h, z)], fill, sw, st)
def circ(cx, cy, z, r, n=48): return [P(cx + r * math.cos(2 * math.pi * i / n), cy + r * math.sin(2 * math.pi * i / n), z) for i in range(n)]
def hull(ps):
    ps = sorted(set(ps))
    def half(it):
        o = []
        for p in it:
            while len(o) > 1 and (o[-1][0]-o[-2][0])*(p[1]-o[-2][1]) - (o[-1][1]-o[-2][1])*(p[0]-o[-2][0]) <= 0: o.pop()
            o.append(p)
        return o[:-1]
    return half(ps) + half(ps[::-1])
def cyl(cx, cy, z, r, d, side=T3, front=T2):
    return poly(hull(circ(cx, cy, z, r) + circ(cx, cy, z + d, r)), side) + poly(circ(cx, cy, z + d, r), front)
def vcirc(cx, y, cz, r, n=40): return [P(cx + r * math.cos(2*math.pi*i/n), y, cz + r * math.sin(2*math.pi*i/n)) for i in range(n)]

# ---- the three parts, centered on x=0, y=0 ----
def back():
    g = box(-62, -46, -34, 124, 92, 34)
    g += box(-52, -38, 0, 104, 76, 5)
    g += face(-39, -28, 5, 78, 56, INK)
    for i in range(-3, 4):  # ribs on the side cover
        g += line(P(62, -34, -17 + i * 4), P(62, 34, -17 + i * 4), SOFT, 1)
    g += poly(hull(vcirc(44, 46, -17, 11) + vcirc(44, 56, -17, 11)), T3) + poly(vcirc(44, 56, -17, 11), T1)
    return g
def adapter():
    R, D = ("#E57A6E", RED, "#96281B"), "#5E1810"
    g = ""
    for sx in (-1,):  # far ear first
        g += box(-68, -20, -8, 12, 40, 8, R, D) + box(-66, -13, 0, 6, 11, 7, R, D) + box(-66, 2, 0, 6, 11, 7, R, D)
    g += box(-58, -56, -8, 116, 112, 8, R, D)
    for k, m in enumerate((5, 9)):
        g += face(-58 + m, -56 + m, 0, 116 - 2*m, 112 - 2*m, "#B5342A" if k else "none", 1.1, D)
    g += face(-44, -33, 0, 88, 66, "#96281B", 1.1, D)
    # opening, with its far inner walls showing
    o = [(-39, -28), (39, -28), (39, 28), (-39, 28)]
    g += poly([P(a, b, 0) for a, b in o], PAPER, 1.4, D)
    g += poly([P(-39, -28, 0), P(-39, 28, 0), P(-39, 28, -8), P(-39, -28, -8)], "#7A2016", 1, D)
    g += poly([P(-39, -28, 0), P(39, -28, 0), P(39, -28, -8), P(-39, -28, -8)], "#E57A6E", 1, D)
    g += box(56, -20, -8, 12, 40, 8, R, D) + box(60, -13, 0, 6, 11, 7, R, D) + box(60, 2, 0, 6, 11, 7, R, D)
    return g
def camera():
    g = box(-60, -58, -50, 120, 116, 50)
    g += box(-60, 58, -50, 120, 44, 50)
    g += box(-14, 102, -30, 28, 4, 18)
    g += face(-50, 66, 0, 34, 27, INK) + face(-8, 66, 0, 38, 27, CARD) + face(40, 73, 0, 11, 11, INK)
    g += box(60, 14, -34, 14, 20, 18) + box(74, -56, -44, 26, 104, 36)
    for i in range(6): g += line(P(100, -46 + i*15, -42), P(100, -46 + i*15, -10), SOFT, 1)
    g += cyl(0, -6, 0, 45, 10) + cyl(0, -6, 10, 39, 20) + cyl(0, -6, 30, 45, 14)
    g += poly(circ(0, -6, 44, 34), INK) + poly(circ(0, -6, 44, 22), "#45403B", 1, SOFT)
    h = circ(-8, 2, 44, 7)
    return g + poly(h, "#8D867F", 0, "none")

PARTS = [("back", back, 1), ("adapter", adapter, 0), ("camera", camera, -1)]
TEXT = {"back": ("120 film back", "Graflok mount"), "adapter": ("The adapter", "the rare part"), "camera": ("Polaroid 600 SE", "simplified")}
GAP = 175                       # how far apart the parts sit when exploded
Z0 = {"back": -8, "adapter": 0, "camera": 57}  # resting z of each part
LAB = {"back": (-18, -122), "adapter": (40, 118), "camera": (24, 136)}

def off(z): return (-z * C, z * S)
def exploded_groups(live):
    ax0, ax1 = P(0, 0, -GAP - 60), P(0, 0, GAP + 150)
    o = line(ax0, ax1, RED, 1.4, 'stroke-dasharray="7 6" class="axis"')
    for name, fn, s in PARTS:
        dx, dy = off(Z0[name]); ex, ey = off(-s * GAP)
        lx, ly = LAB[name]
        a, b = TEXT[name]
        lab = (f'<g class="lab" text-anchor="middle" transform="translate({lx} {ly})"><text {FONT} font-size="25" font-weight="700" fill="{RED if name=="adapter" else INK}">{a}</text>'
               f'<text y="23" {FONT} font-size="19" fill="{SOFT}">{b}</text></g>')
        style = f'style="--ex:{ex:.1f}px;--ey:{ey:.1f}px"'
        o += f'<g class="part" {style}><g transform="translate({dx:.1f} {dy:.1f})">{fn()}{lab}</g></g>'
    return o

VB = "-300 -300 590 590"
CSS_ANIM = """<style>
.part{transform:translate(var(--ex),var(--ey));animation:p 12s ease-in-out infinite}
.lab,.axis{animation:l 12s linear infinite}
@keyframes p{0%,58%,100%{transform:translate(var(--ex),var(--ey))}72%,86%{transform:translate(0,0)}}
@keyframes l{0%,56%,100%{opacity:1}60%,97%{opacity:0}}
@media (prefers-reduced-motion:reduce){.part,.lab,.axis{animation:none}}
</style>"""
DESC = "Exploded view along one axis: a 120 roll film back, the adapter in red, and the Polaroid 600 SE."

def svg(vb, body, label, bg=True):
    x, y, w, h = vb.split()
    r = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{PAPER}"/>' if bg else ""
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" role="img" aria-label="{label}">{r}{body}</svg>\n'

# ---- flat view of the adapter's camera side, traced from a photo ----
def flat(line_col=INK, red=RED, fill=CARD):
    k = f'stroke="{line_col}" stroke-width="2.4" fill="none"'
    r = lambda x, y, X, Y, rx=0, f="none", sw=2.4: f'<rect x="{x}" y="{y}" width="{X-x}" height="{Y-y}" rx="{rx}" fill="{f}" stroke="{line_col}" stroke-width="{sw}"/>'
    g = ""
    for a, b in ((107, 291), (475, 661)):
        g += r(225, a, 270, b, 14, T3) + r(757, a, 803, b, 14, T3)
    g += f'<path d="M257 292h-28l-21 20v146l21 14h28z M770 292h30l20 20v146l-20 16h-30z" fill="{fill}" stroke="{line_col}" stroke-width="2.4" stroke-linejoin="round"/>'
    g += r(257, 107, 770, 661, 0, fill)
    for q in ((264, 138, 760, 626), (271, 143, 753, 619), (290, 158, 742, 610)): g += r(*q, sw=1.5)
    for i, q in enumerate(((305, 237, 721, 531), (310, 240, 717, 527), (315, 244, 712, 523))): g += r(*q, sw=1.3)
    g += r(320, 247, 707, 519, f=PAPER)
    for x, y in ((353, 204), (671, 204), (355, 560), (678, 560)): g += f'<circle cx="{x}" cy="{y}" r="13" {k} stroke-width="1.5"/>'
    for x, y in ((408, 184), (436, 184), (408, 582), (437, 582)): g += f'<circle cx="{x}" cy="{y}" r="3.4" fill="{line_col}"/>'
    for x in (213, 784): g += r(x, 302, x + 29, 467, 14.5, fill)
    for x, y in ((228, 316), (228, 453), (799, 314), (799, 450)): g += f'<circle cx="{x}" cy="{y}" r="5" {k} stroke-width="1.5"/>'
    for x, X in ((205, 230), (795, 820)):
        for y, Y in ((325, 374), (394, 443)): g += r(x, y, X, Y, 3, red)
    return f'<g transform="rotate(180 512.5 384)">{g}</g>'

def tag(n, x, y, tx, ty):
    return (f'<path d="M{x} {y}L{tx} {ty}" stroke="{RED}" stroke-width="2"/><circle cx="{tx}" cy="{ty}" r="4" fill="{RED}"/>'
            f'<circle cx="{x}" cy="{y}" r="19" fill="{RED}"/><text x="{x}" y="{y+7}" text-anchor="middle" {FONT} font-size="21" font-weight="700" fill="{CARD}">{n}</text>')
def flat_tagged():
    return flat() + tag(1, 172, 250, 212, 338) + tag(2, 512, 384, 590, 300) + tag(3, 330, 78, 330, 160) + tag(4, 862, 170, 779, 212)

# ---- what fits before and after, seen from the side ----
def paths():
    def cam(x, y):
        return (f'<rect x="{x}" y="{y}" width="58" height="112" fill="{T2}" stroke="{INK}" stroke-width="2"/><rect x="{x}" y="{y-36}" width="58" height="36" fill="{T1}" stroke="{INK}" stroke-width="2"/>'
                f'<path d="M{x} {y+20}h-14v-6h-24v-6h-18v96h18v-6h24v-6h14z" fill="{T3}" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>')
    t = lambda x, y, s, c=INK, z=20, w=700, a="start": f'<text x="{x}" y="{y}" {FONT} font-size="{z}" font-weight="{w}" fill="{c}" text-anchor="{a}">{s}</text>'
    o = cam(100, 90) + f'<g opacity=".55"><rect x="164" y="98" width="34" height="100" fill="{T1}" stroke="{INK}" stroke-width="2" stroke-dasharray="6 5"/><path d="M181 198v26" stroke="{INK}" stroke-width="8"/></g>'
    o += t(222, 104, "Pack film", INK, 25) + t(222, 134, "Fujifilm stopped", SOFT, 20, 400) + t(222, 160, "making it in 2016.", SOFT, 20, 400)
    o += f'<path d="M30 262H470" stroke="#D2D7D3" stroke-width="2"/>'
    y = 340
    o += cam(100, y) + f'<rect x="164" y="{y+2}" width="12" height="108" fill="{RED}"/><rect x="158" y="{y+38}" width="7" height="12" fill="{RED}"/><rect x="158" y="{y+60}" width="7" height="12" fill="{RED}"/>'
    o += f'<rect x="182" y="{y+8}" width="44" height="96" rx="12" fill="{T1}" stroke="{INK}" stroke-width="2"/><circle cx="204" cy="{y+30}" r="13" fill="{T3}" stroke="{INK}" stroke-width="2"/><circle cx="204" cy="{y+82}" r="13" fill="{T3}" stroke="{INK}" stroke-width="2"/><path d="M191 {y+30}V{y+82}" stroke="{INK}" stroke-width="3"/>'
    o += t(244, y+30, "120 film", INK, 25) + t(244, y+60, "Still made. Fits", SOFT, 20, 400) + t(244, y+86, "with the adapter.", SOFT, 20, 400)
    return o

out = lambda n, s: open(os.path.join(ROOT, "img", n), "w").write(s)
out("exploded.svg", svg(VB, CSS_ANIM + exploded_groups(False), DESC))
out("adapter.svg", svg("130 40 765 670", flat_tagged(), "Front view of the adapter's camera side, with four numbered parts."))
out("film.svg", svg("20 30 460 450", paths(), "Two side views of the camera: with a pack film back, and with the adapter and a 120 back."))

page = os.path.join(ROOT, "index.html")
if os.path.exists(page):
    h = open(page).read()
    for name, s in (("exploded", svg(VB, exploded_groups(True), DESC, False)), ("adapter", svg("130 40 765 670", flat_tagged(), "Front view of the adapter's camera side, with four numbered parts.", False)),
                    ("film", svg("20 30 460 450", paths(), "Two side views of the camera: with a pack film back, and with the adapter and a 120 back.", False))):
        h = re.sub(rf"(<!--{name}-->).*?(<!--/{name}-->)", lambda m: m[1] + s.strip() + m[2], h, flags=re.S)
    open(page, "w").write(h)
