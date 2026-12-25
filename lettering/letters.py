"""The purifier's own monospaced lettering, after engraved nameplates: every letter is the path of one round-tipped pen, so it matches the raccoon's line and prints as whole passes of the nozzle.

line(text, letters, height, pen, pitch) sets a line of text with one letter every `pitch`. SMALL has the capitals, the figures, the point and the v of a version number; LARGE has the letters of the name.
Letters are centre lines, x to the right and y up, 0 at the baseline and 1 at the top. Each one fills the same cell: 0 to CELL for SMALL, 0 to 1 for LARGE. Narrow letters get feet, wide ones are drawn closer.
A path is a chain of straight sides with corners of radius r, shortened by a at its start and by b at its end.
"""
import math
import numpy as np
from manifold3d import CrossSection as X

CELL = .72


def cut(p, d):                               # takes the length d off the start of a path
    while len(p) > 2 and math.dist(p[0], p[1]) <= d: d -= math.dist(p[0], p[1]); p = p[1:]
    k = d / math.dist(p[0], p[1]); return [tuple(p[0][i] + (p[1][i] - p[0][i]) * k for i in (0, 1))] + p[1:]


def path(*p, r=0, a=0, b=0):
    out = [p[0]]
    for i, q in enumerate(p[1:-1], 1):
        u, v = (np.subtract(o, q) for o in (p[i - 1], p[i + 1])); lu, lv = np.hypot(*u), np.hypot(*v); u, v = u / lu, v / lv; half = math.acos(np.clip(u @ v, -1, 1)) / 2
        d = min(r / math.tan(half), lu if i == 1 else lu / 2, lv if i == len(p) - 2 else lv / 2)          # two corners share a side between them
        if d < 1e-6: out.append(q); continue
        m = q + (u + v) / np.hypot(*(u + v)) * d / math.cos(half); s, e = q + u * d - m, q + v * d - m; t0 = math.atan2(s[1], s[0]); t = math.remainder(math.atan2(e[1], e[0]) - t0, math.tau); R = np.hypot(*s)
        out += [(m[0] + R * math.cos(t0 + t * j / 24), m[1] + R * math.sin(t0 + t * j / 24)) for j in range(25)]
    return cut(cut(out + [p[-1]], a)[::-1], b)[::-1]


def ring(x0, x1, y0, y1, r): y = (y0 + y1) / 2; return path((x0, y), (x0, y1), (x1, y1), (x1, y0), (x0, y0), (x0, y), r=r)


L, R = .03, .69                              # sides of the letters that have a stem or a bowl on one side only
six = lambda f: [path(*map(f, [(R, .6), (R, 1), (L, 1), (L, .3)]), r=.33, a=.24), path(*map(f, [(L, .29), (L, .58), (R, .58), (R, 0), (L, 0), (L, .29)]), r=.29)]
SMALL = {
    "A": [path((0, 0), (.23, 1), (.49, 1), (.72, 0), r=.12), path((.07, .30), (.65, .30))],
    "B": [path((L, 0), (L, 1)), path((L, 1), (.65, 1), (.65, .52), (L, .52), r=.24), path((L, .52), (R, .52), (R, 0), (L, 0), r=.26)],
    "C": [path((.72, .5), (.72, 1), (0, 1), (0, 0), (.72, 0), (.72, .5), r=.36, a=.33, b=.33)],
    "D": [path((0, 0), (0, 1)), path((0, 1), (.72, 1), (.72, 0), (0, 0), r=.36)],
    "E": [path((.67, 1), (.05, 1), (.05, 0), (.67, 0)), path((.05, .51), (.60, .51))],
    "F": [path((.69, 1), (.07, 1), (.07, 0)), path((.07, .48), (.60, .48))],
    "G": [path((.72, .5), (.72, 1), (0, 1), (0, 0), (.72, 0), (.72, .4), r=.36, a=.36), path((.72, .3), (.72, .4), (.41, .4))],
    "H": [path((0, 0), (0, 1)), path((.72, 0), (.72, 1)), path((0, .51), (.72, .51))],
    "I": [path((.36, 0), (.36, 1)), path((.10, 1), (.62, 1)), path((.10, 0), (.62, 0))],
    "J": [path((.04, .4), (.04, 0), (.62, 0), (.62, 1), r=.29, a=.18)],
    "K": [path((L, 0), (L, 1)), path((.68, 1), (L, .36)), path((.24, .55), (.72, 0))],
    "L": [path((.08, 1), (.08, 0), (.69, 0))],
    "M": [path((-.04, 0), (-.04, 1), (.36, .36), (.76, 1), (.76, 0))],
    "N": [path((0, 0), (0, 1), (.72, 0), (.72, 1))],
    "O": [ring(0, .72, 0, 1, .36)],
    "P": [path((.04, 0), (.04, 1)), path((.04, 1), (.70, 1), (.70, .44), (.04, .44), r=.28)],
    "R": [path((L, 0), (L, 1)), path((L, 1), (R, 1), (R, .46), (L, .46), r=.27), path((.38, .46), (.72, 0))],
    "S": [path((R, .74), (R, 1), (L, 1), (L, .51), (R, .51), (R, 0), (L, 0), (L, .26), r=.26, a=.12, b=.12)],
    "T": [path((0, 1), (.72, 1)), path((.36, 1), (.36, 0))],
    "U": [path((0, 1), (0, 0), (.72, 0), (.72, 1), r=.36)],
    "V": [path((0, 1), (.36, 0), (.72, 1))],
    "W": [path((-.09, 1), (.11, 0), (.36, .56), (.61, 0), (.81, 1))],
    "Y": [path((0, 1), (.36, .46), (.72, 1)), path((.36, .46), (.36, 0))],
    "0": [ring(L, R, 0, 1, .33)],
    "1": [path((.12, .76), (.39, 1), (.39, 0)), path((.10, 0), (.68, 0))],
    "2": [path((L, .5), (L, 1), (R, 1), (R, .52), (L, 0), r=.33, a=.2), path((L, 0), (R, 0))],
    "3": [path((L, .74), (L, 1), (.65, 1), (.65, .52), (.28, .52), r=.24, a=.12), path((.28, .52), (R, .52), (R, 0), (L, 0), (L, .26), r=.26, b=.12)],
    "4": [path((.20, 1), (L, .3), (.71, .3)), path((.52, .58), (.52, 0))],
    "5": [path((.65, 1), (.05, 1), (L, .6)), path((L, .6), (R, .6), (R, 0), (L, 0), (L, .3), r=.3, b=.16)],
    "6": six(lambda q: q),
    "7": [path((L, 1), (R, 1), (.24, 0))],
    "8": [ring(.06, .66, .52, 1, .24), ring(L, R, 0, .52, .26)],
    "9": six(lambda q: (.72 - q[0], 1 - q[1])),
    ".": [ring(.31, .41, 0, .1, .05)],       # a little wider than the line, or the dot looks too small and holds badly
    "v": [path((.06, .74), (.36, 0), (.66, .74))],
}
LARGE = {                                    # c, a and u share one circle. The u is the a with its ceiling taken off
    "c": [path((1, .5), (1, 1), (0, 1), (0, 0), (1, 0), (1, .5), r=.5, a=.35, b=.35)],
    "a": [ring(0, 1, 0, 1, .5), path((1, 0), (1, 1))],
    "v": [path((.02, 1), (.5, 0), (.98, 1))],
    "u": [path((0, 1), (0, 0), (1, 0), (1, .5), r=.5), path((1, 0), (1, 1))],
}


def pen(points, t):                          # line of width t with round ends
    dots = [X.circle(t / 2, 64).translate(tuple(q)) for q in points]; return X.batch_boolean([X.batch_hull(list(q)) for q in zip(dots, dots[1:])], 0) if len(dots) > 2 else X.batch_hull(dots)


def line(text, letters, height, t, pitch):   # height: over the outside of the line; t: pen width. Starts at x = 0, stands on y = 0
    s, h = X(), height - t
    for i, c in enumerate(text):
        for q in letters[c] if c != " " else []: s = s + pen([(i * pitch + t / 2 + x * h, -t / 2 - y * h) for x, y in q], t)
    return s
