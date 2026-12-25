"""Four reworked versions of Line. They keep its proportions; every edge is a circular arc or a straight line, and the line around the head has one width.

usage: python3 line.py      (needs manifold3d) writes near, arcs, round and straight.svg beside this file
V[name] = (line drawing, face filled in for white ink on a dark ground), both as cross-sections on the same 108 unit wide face as in first.py, y down
"""
import math, pathlib
import numpy as np
from manifold3d import CrossSection as X, JoinType


def poly(p): return X.non_zero([np.array(p, float)])
def circ(x, y, r): return X.circle(r, 128).translate((x, y))
def off(s, d): return s.offset(d, JoinType.Round, 2.0, 96)
def rnd(s, ro, ri=.01): s = off(off(s, -ro), ro); return off(off(s, ri), -ri)          # rounds outside corners with ro and inside corners with ri
def two(s): return s + s.mirror((1, 0))
def sweep(c, r, a, b, n=60): d = math.remainder(b - a, math.tau); return [(c[0] + r * math.cos(a + d * i / n), c[1] + r * math.sin(a + d * i / n)) for i in range(n + 1)]
def ang(c, p): return math.atan2(p[1] - c[1], p[0] - c[0])


def arc(p, q, h):                            # circular arc from p to q that rises by h over the chord, to the left of the direction of travel
    if abs(h) < 1e-6: return [p, q]
    c = math.dist(p, q); r = (c * c / 4 + h * h) / (2 * abs(h)); s = math.copysign(r - abs(h), h) / c
    m = ((p[0] + q[0]) / 2 - (q[1] - p[1]) * s, (p[1] + q[1]) / 2 + (q[0] - p[0]) * s); return sweep(m, r, ang(m, p), ang(m, q))


def tangent(e, r, t, R, upper):              # from the eye circle (centre e, radius r) to the corner t: arc of radius R that leaves the circle without a kink; R < 0 bends inward, None is straight
    if R is None: g = ang(e, t) + math.acos(r / math.dist(e, t)) * (-1 if upper else 1); return [(e[0] + r * math.cos(g), e[1] + r * math.sin(g)), t]
    a, b, d = abs(R - r), abs(R), math.dist(e, t); m = (d * d + a * a - b * b) / (2 * d); h = math.sqrt(a * a - m * m); u = ((t[0] - e[0]) / d, (t[1] - e[1]) / d)
    c = (max if upper == (R > 0) else min)([(e[0] + m * u[0] - s * h * u[1], e[1] + m * u[1] + s * h * u[0]) for s in (1, -1)], key=lambda p: p[1])
    k = math.copysign(r / math.dist(c, e), R); return sweep(c, b, ang(c, (e[0] + (e[0] - c[0]) * k, e[1] + (e[1] - c[1]) * k)), ang(c, t))


def patch(e, r, t, upper, lower): return rnd(poly(tangent(e, r, t, upper, True) + tangent(e, r, t, lower, False)[::-1][1:] + [e]) + circ(*e, r), 2)
def nose(y, w, h, r=3.0, b=1.0): return rnd(poly(arc((-w, y), (w, y), b) + arc((w, y), (0, y + h), b * .6)[1:] + arc((0, y + h), (-w, y), b * .6)[1:-1]), r)
def ear(base, tip, foot, b, r): return rnd(poly(arc(base, tip, b[0]) + arc(tip, foot, b[1])[1:] + [(0, 20)]), r)


def face(top, rise, cheek, chin, b, rc, rchin):      # forehead, sides and jaw; b: how far sides and jaw bulge; the chin has its own radius
    m = lambda p: (-p[0], p[1]); f = poly(arc(m(top), top, rise) + arc(top, cheek, b[0])[1:] + arc(cheek, chin, b[1])[1:] + arc(chin, m(cheek), b[1])[1:] + arc(m(cheek), m(top), b[0])[1:-1])
    low = poly([(-32, 22), (32, 22), (32, 99), (-32, 99)]); return (rnd(f, rc) - low) + (rnd(f, rchin) ^ low)


def make(f, e, mask, eye, n, w=3.8, gap=2.8, R=51):  # w: line width; gap: between line and ear fill; R: circle around the face that ends the ear fill
    head = rnd(f + two(e - circ(0, 20, 46)), .01, 2.5); x, y = eye
    fill = rnd(off(e, -w - gap) - circ(0, 20, R) - poly([(-99, -99), (8, -99), (8, 99), (-99, 99)]), 1.6)
    parts = two(mask - circ(x, y, 6.4) + circ(x, y, 4.2) - circ(x + 1.2, y - 1.3, 1.4) + fill) + n
    return head - off(head, -w) + parts, head - parts


V = {
    "near": make(rnd(poly([(22, -32), (54.5, 18.5), (13, 40), (-13, 40), (-54.5, 18.5), (-22, -32)]), 5), ear((17, -29), (46, -51), (37, 2), (4, 5), 10),
                 patch((17, .5), 12.5, (44, 16), 55, 38), (17, 1), nose(20, 9.5, 11.5, 2.6)),
    "arcs": make(face((24, -30), 4, (54, 17), (0, 46), (3, 2.5), 5, 22), ear((17, -27), (44, -49), (39, 2), (4.5, 5), 7),
                 patch((17.5, .5), 13.5, (47, 17.5), 50, -60), (17.5, 1), nose(20.5, 9.5, 12)),
    "round": make(face((26, -29), 6, (53, 15), (0, 43), (5, 5), 8, 26), ear((17, -24), (47, -50), (41, 2), (4, 6), 11),
                  patch((17.5, 0), 13, (44.5, 15), 40, 60), (17.5, .5), nose(20, 9.5, 11.5, 3.2)),
    "straight": make(face((24, -31), 0, (54, 18), (0, 47), (0, 0), 5, 22), ear((14, -27), (47, -53), (36, 4), (0, 0), 6.5),
                     patch((17.5, .5), 13, (46, 17), None, None), (17.5, 1), nose(20.5, 9.5, 12, 2.8, 0), R=46),
}


def path(s): return " ".join("M" + " ".join(f"{x:.2f},{y:.2f}" for x, y in p) + "Z" for p in s.simplify(.01).to_polygons())


if __name__ == "__main__":
    for n, (line, _) in V.items(): (pathlib.Path(__file__).parent / f"{n}.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-60 -52 120 104"><title>Washingbear Workshop, line, {n}</title><path fill-rule="evenodd" d="{path(line)}"/></svg>\n')
