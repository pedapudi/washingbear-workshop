"""Draws the Washingbear Workshop raccoon and writes it as SVG files beside this one.

usage: python3 draw.py      (needs numpy and manifold3d)
  raccoon.svg          line drawing
  raccoon_light.svg    face filled in, for light ink on a dark ground
All shapes are arcs and straight lines, y down. The raccoon is about 105 units wide with its nose line at x = 0.
"""
import math, pathlib
import numpy as np
from manifold3d import CrossSection as X, JoinType

HERE = pathlib.Path(__file__).parent; HEAD_LINE = 3.8          # width of the line around the raccoon's head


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


def tangent(e, r, t, R, upper):              # from the eye circle (centre e, radius r) to the corner t: arc of radius R that leaves the circle without a kink
    a, b, d = R - r, R, math.dist(e, t); m = (d * d + a * a - b * b) / (2 * d); h = math.sqrt(a * a - m * m); u = ((t[0] - e[0]) / d, (t[1] - e[1]) / d)
    c = (max if upper else min)([(e[0] + m * u[0] - s * h * u[1], e[1] + m * u[1] + s * h * u[0]) for s in (1, -1)], key=lambda p: p[1])
    k = r / math.dist(c, e); return sweep(c, b, ang(c, (e[0] + (e[0] - c[0]) * k, e[1] + (e[1] - c[1]) * k)), ang(c, t))


def raccoon(w=HEAD_LINE, gap=2.8):                 # w: width of the line around the head; gap: between that line and the ear fill
    # What makes it cute: large eyes low in the face, a small nose close below them, a short chin and soft corners.
    m = lambda p: (-p[0], p[1]); top, cheek, chin = (22, -31), (54, 15), (15, 37.5)
    f = poly(arc(m(top), top, 1) + arc(top, cheek, 1.5)[1:] + arc(cheek, chin, 1)[1:] + [m(chin)] + arc(m(chin), m(cheek), 1)[1:] + arc(m(cheek), m(top), 1.5)[1:-1])
    low = poly([(-28, 24), (28, 24), (28, 99), (-28, 99)]); face = (rnd(f, 10) - low) + (rnd(f, 11) ^ low)
    ear = rnd(poly(arc((16, -27), (47, -49), 4) + arc((47, -49), (38, 3), 6)[1:] + [(0, 20)]), 11.5)
    head = rnd(face + two(ear - circ(0, 20, 46)), .01, 2.5)
    inner = rnd(off(ear, -w - gap) - circ(0, 20, 51) - poly([(-99, -99), (8, -99), (8, 99), (-99, 99)]), 1.8)
    e, t = (17.5, 2), (43.5, 14); patch = rnd(poly(tangent(e, 14, t, 45, True) + tangent(e, 14, t, 42, False)[::-1][1:] + [e]) + circ(*e, 14), 2)
    nose = rnd(poly(arc((-6.2, 18), (6.2, 18), 1) + arc((6.2, 18), (0, 25.4), .6)[1:] + arc((0, 25.4), (-6.2, 18), .6)[1:-1]), 2.7)
    marks = two(patch - circ(17.5, 2.4, 8.4) + circ(17.5, 2.4, 6.3) + inner) + nose - circ(-19.5, .1, 2.2) - circ(15.5, .1, 2.2)      # both eyes catch the light from the same side
    return head - off(head, -w) + marks, head - marks


def write(name, s, tol=.02):
    s = s.simplify(tol); x0, y0, x1, y1 = s.bounds(); m = 4; d = " ".join("M" + " ".join(f"{x:.3f},{y:.3f}" for x, y in p) + "Z" for p in sorted(s.to_polygons(), key=lambda p: -np.ptp(p[:, 0]) * np.ptp(p[:, 1])))
    (HERE / f"{name}.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0 - m:.2f} {y0 - m:.2f} {x1 - x0 + 2 * m:.2f} {y1 - y0 + 2 * m:.2f}"><title>Washingbear Workshop</title><path fill-rule="evenodd" d="{d}"/></svg>\n')
    print(f"{name}: {x1 - x0:.1f} x {y1 - y0:.1f}, {s.num_contour()} outlines, {s.num_vert()} points")


if __name__ == "__main__":
    line, light = raccoon(); write("raccoon", line); write("raccoon_light", light)
