"""The Washingbear Workshop raccoon, redrawn as vectors from the 80 x 44 pixel bitmap in the Paw60 display code (wabe_logo_bits).

Five variants, and the coin's face alone for printing in white on a dark ground. All are filled shapes on one 100 unit wide face, even-odd, x to the right and y down, centred on the nose line.
usage: python3 first.py                      writes one SVG per variant beside this file
       loops(name, width)                    the same outlines as closed point lists, for the housing and the circuit board
"""
import math, pathlib, re

HERE = pathlib.Path(__file__).parent


def circle(x, y, r):
    k = 0.5523 * r
    return f"M{x + r},{y} C{x + r},{y + k} {x + k},{y + r} {x},{y + r} C{x - k},{y + r} {x - r},{y + k} {x - r},{y} C{x - r},{y - k} {x - k},{y - r} {x},{y - r} C{x + k},{y - r} {x + r},{y - k} {x + r},{y} Z"


def parse(d): return [(c, [tuple(map(float, p.split(","))) for p in a.split()]) for c, a in re.findall(r"([MLCZ])([^MLCZ]*)", d)]
def mirror(d): return " ".join(c + " ".join(f"{-x:g},{y:g}" for x, y in p) for c, p in parse(d))
def both(*ds): return [e for d in ds for e in (d, mirror(d))]


# --- shared features of the face, right half
NOSE = "M-6,20 L6,20 C9,20 9.6,22.4 8,24.4 L2.4,31 C1,32.6 -1,32.6 -2.4,31 L-8,24.4 C-9.6,22.4 -9,20 -6,20 Z"
HEAD = "M-20,-33 L20,-33 C24,-40 30,-46 38,-46 C46,-46 49,-40 49,-33 C49,-25 46,-17 42,-11 C46,-2 50,8 54,17 C55,19 54,21 52,22 L14,40 C11,41.4 -11,41.4 -14,40 L-52,22 C-54,21 -55,19 -54,17 C-50,8 -46,-2 -42,-11 C-46,-17 -49,-25 -49,-33 C-49,-40 -46,-46 -38,-46 C-30,-46 -24,-40 -20,-33 Z"
HEAD_IN = "M-18,-29.6 L18,-29.6 C20.5,-29.6 22,-30.8 23,-32.4 C26.4,-38 31,-42.6 38,-42.6 C43.6,-42.6 45.6,-38 45.6,-33 C45.6,-25 42,-17 38,-11 C42,-3 46,7 50,17.4 C50.6,18.8 50.2,19.4 49.2,19.9 L12.6,36.9 C10,37.9 -10,37.9 -12.6,36.9 L-49.2,19.9 C-50.2,19.4 -50.6,18.8 -50,17.4 C-46,7 -42,-3 -38,-11 C-42,-17 -45.6,-25 -45.6,-33 C-45.6,-38 -43.6,-42.6 -38,-42.6 C-31,-42.6 -26.4,-38 -23,-32.4 C-22,-30.8 -20.5,-29.6 -18,-29.6 Z"

EAR_IN = "M27,-31 C30,-35.5 33.6,-38.6 37.6,-38.6 C41,-38.6 41.8,-36 41.6,-32.6 C41.3,-27.4 39.6,-22.6 37,-18.4 C34.4,-23.6 31,-27.8 27,-31 Z"
MASK_L = "M11,-11 C18,-16.5 29,-13 34,-5.5 C38.6,1.4 42,8 45.4,15.4 C39,20 29,21.6 22.6,18 C15.6,14 12.6,12.4 9,8 C5.6,3.6 6,-7 11,-11 Z"

EAR = "M23.4,-30.6 C27,-37.6 32.6,-43 39.4,-43 C45.4,-43 47.6,-38 47.2,-31.4 C46.8,-24 44,-17.6 40.4,-12.4 C36,-20.4 30.4,-26.4 23.4,-30.6 Z"
BAND = "M0,-32 C2.6,-32 4,-31 4.4,-28.4 C5.2,-23 5.6,-18.6 7.4,-13.4 C11,-16 15.4,-17.4 20.6,-17.4 C29,-17.4 36.4,-12.6 41.6,-3.6 C45.4,3 48.6,9.6 52,18 C39.4,25.6 22.4,25.6 14.4,17.6 C10.4,13.4 6,10.4 0,10.4 C-6,10.4 -10.4,13.4 -14.4,17.6 C-22.4,25.6 -39.4,25.6 -52,18 C-48.6,9.6 -45.4,3 -41.6,-3.6 C-36.4,-12.6 -29,-17.4 -20.6,-17.4 C-15.4,-17.4 -11,-16 -7.4,-13.4 C-5.6,-18.6 -5.2,-23 -4.4,-28.4 C-4,-31 -2.6,-32 0,-32 Z"
BAND_IN = "M0,-29.6 C2.4,-29.6 3.8,-28.6 4.2,-26 C5,-21 5.4,-17 7,-12.6 C10.6,-15 15,-16.4 20,-16.4 C28,-16.4 34.6,-11.8 39.6,-3.4 C43,2.6 45.8,8.6 48.8,16 C37.6,23 22.4,23.4 14.4,16 C10.4,12.2 6,9.6 0,9.6 C-6,9.6 -10.4,12.2 -14.4,16 C-22.4,23.4 -37.6,23 -48.8,16 C-45.8,8.6 -43,2.6 -39.6,-3.4 C-34.6,-11.8 -28,-16.4 -20,-16.4 C-15,-16.4 -10.6,-15 -7,-12.6 C-5.4,-17 -5,-21 -4.2,-26 C-3.8,-28.6 -2.4,-29.6 0,-29.6 Z"
BROW = "M6.4,-11.6 C5.4,-18.6 10.4,-24.4 18.6,-24.4 C29.4,-24.4 38.4,-16 42,-2.6 C35.6,-11.6 28.4,-15.4 20.6,-15.4 C15,-15.4 10.4,-14.2 6.4,-11.6 Z"
MUZZLE = "M0,9 C6.4,9 10.6,12.4 14.6,16.6 C20.6,23 30.4,25 44.6,20.4 L12.6,35.4 C10,36.4 -10,36.4 -12.6,35.4 L-44.6,20.4 C-30.4,25 -20.6,23 -14.6,16.6 C-10.6,12.4 -6.4,9 0,9 Z"
DOTS = ["....##..", "....###.", "....###.", ".....#..", "..###...", ".#####..", ".## ###.", "..#####.", "..######", "##..##..", "#.......", "........"]      # right half of the face: columns from the nose line outward


def dots():                                 # big dots draw the face and small dots fill the head, on the square lattice of the purifier's front
    p, out = 100 / 15, []; h = flat(HEAD)
    for r, row in enumerate(DOTS):
        for c in range(-7, 8):
            x, y = c * p, (r - 6) * p + 1; inside = False
            for a, b in zip(h, h[1:] + h[:1]):
                if (a[1] > y) != (b[1] > y) and x < (b[0] - a[0]) * (y - a[1]) / (b[1] - a[1]) + a[0]: inside = not inside
            k = row[abs(c)]
            if k == "#" or inside: out.append(circle(round(x, 2), round(y, 2), 2.9 if k == "#" else 1.0))
    return out


def scaled(k, dy, ds): return [" ".join(c + " ".join(f"{x * k:.3f},{y * k + dy:.3f}" for x, y in p) for c, p in parse(d)) for d in ds]


def flat(d, step=16):                        # one closed outline as points
    out = []
    for c, p in parse(d):
        if c in "ML": out += p
        for i in range(0, len(p) if c == "C" else 0, 3):
            a, (b, e, f) = out[-1], p[i:i + 3]
            out += [tuple((1 - t) ** 3 * a[k] + 3 * (1 - t) ** 2 * t * b[k] + 3 * (1 - t) * t * t * e[k] + t ** 3 * f[k] for k in (0, 1)) for t in (j / step for j in range(1, step + 1))]
    return out if out[0] != out[-1] and math.dist(out[0], out[-1]) > 1e-6 else out[:-1]


EYES = both(circle(18.6, 1, 6.2), circle(18.6, 1, 4), circle(19.6, 0, 1.35))
LIGHT = [HEAD, *both(EAR_IN), BAND_IN, *EYES, NOSE]
VARIANTS = {
    "line": ("Line", [HEAD, HEAD_IN, *both(EAR_IN, MASK_L, circle(17.5, 2, 7), circle(17.5, 2, 4.4), circle(18.6, .9, 1.5)), NOSE]),
    "solid": ("Solid", [HEAD, *both(BROW, EAR_IN), *EYES, MUZZLE, NOSE]),
    "mask": ("Mask", [*both(EAR), BAND, *EYES, NOSE]),
    "coin": ("Coin", [circle(0, 0, 50), *scaled(.78, 2, LIGHT)]),
    "dots": ("Dots", dots()),
    "light": ("Light on dark", LIGHT),      # the face of the coin without its disc: white ink on the green circuit board
}


def loops(name, width, step=8):
    pts = [flat(d, step) for d in VARIANTS[name][1]]; w = max(x for l in pts for x, _ in l) * 2
    return [[(x * width / w, y * width / w) for x, y in l] for l in pts]


def grow(loop, d):                          # moves an outline outward by d, or inward if negative
    n = len(loop); s = math.copysign(1, sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(loop, loop[1:] + loop[:1]))); out = []
    for i, (x, y) in enumerate(loop):
        (ax, ay), (bx, by) = loop[i - 1], loop[(i + 1) % n]; u = math.atan2(y - ay, x - ax); v = math.atan2(by - y, bx - x); m = (u + math.remainder(v - u, math.tau) / 2); k = d * s / math.cos(m - u)
        out.append((x + k * math.sin(m), y - k * math.cos(m)))
    return out


def svg(name):
    title, ds = VARIANTS[name]
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-58 -52 116 104"><title>Washingbear Workshop, {title.lower()}</title><path fill-rule="evenodd" d="{" ".join(ds)}"/></svg>\n'


if __name__ == "__main__":
    for n in VARIANTS: (HERE / f"{n}.svg").write_text(svg(n))
