"""Draws overview.png: every version of the raccoon, one row per step.   usage: python3 overview.py      (needs Pillow)"""
import pathlib, re
from PIL import Image, ImageChops, ImageDraw, ImageFont

HERE = pathlib.Path(__file__).parent; CELL, SS, PAPER, INK, HOT = 230, 3, "#f3f2ef", "#1d1e20", "#e8541a"
ROWS = [("Original bitmap, and the logo today", ["original/wabe.svg", "logo/raccoon.svg", "logo/raccoon_light.svg"]), ("1  First versions", "studies/1-first-versions"), ("2  Geometric, turned down", "studies/2-geometric"),
        ("3  Line, reworked", "studies/3-line-reworked"), ("4  Near, made cuter", "studies/4-cuter-near"), ("5  Lettering", ["lettering/specimen.svg", "in-use/cavu/nameplate.svg"])]


def outlines(f):                             # closed point lists of one SVG path: absolute M L C Z, or the h and v runs of the bitmap
    d = re.search(r' d="([^"]*)"', f.read_text())[1]
    for sub in re.findall(r"M[^M]*", d):
        p = []
        for c, a in re.findall(r"([MLCZhvz])([^MLCZhvz]*)", sub):
            n = [float(v) for v in re.findall(r"-?\d+(?:\.\d+)?|-?\.\d+", a)]
            if c in "ML": p += list(zip(n[::2], n[1::2]))
            if c == "h": p.append((p[-1][0] + n[0], p[-1][1]))
            if c == "v": p.append((p[-1][0], p[-1][1] + n[0]))
            for i in range(0, len(n) if c == "C" else 0, 6):
                q = [p[-1], *zip(n[i:i + 6:2], n[i + 1:i + 6:2])]; p += [tuple(sum(w * v[k] for w, v in zip(((1 - t) ** 3, 3 * t * (1 - t) ** 2, 3 * t * t * (1 - t), t ** 3), q)) for k in (0, 1)) for t in (j / 12 for j in range(1, 13))]
        yield p


def picture(f, w, h):                        # mask of one drawing, fitted into w x h and filled even-odd
    ls = [l for l in outlines(f) if len(l) > 2]; xs, ys = [x for l in ls for x, _ in l], [y for l in ls for _, y in l]; k = min(w / (max(xs) - min(xs)), h / (max(ys) - min(ys))) * SS; m = Image.new("1", (w * SS, h * SS))
    ox, oy = (w * SS - k * (min(xs) + max(xs))) / 2, (h * SS - k * (min(ys) + max(ys))) / 2
    for l in ls: a = Image.new("1", m.size); ImageDraw.Draw(a).polygon([(x * k + ox, y * k + oy) for x, y in l], fill=1); m = (ImageChops.logical_or if f.stem == "wabe" else ImageChops.logical_xor)(m, a)          # the pixels of the bitmap touch, so they are joined
    return m.convert("L").resize((w, h), Image.LANCZOS)


rows = [(t, [HERE / f for f in s] if isinstance(s, list) else sorted((HERE / s).glob("*.svg"))) for t, s in ROWS]; most = 6; font, big = ImageFont.load_default(17), ImageFont.load_default(26)
tall = lambda n: -(-n // most) * (CELL + 10); im = Image.new("RGB", (most * CELL + 80, sum(70 + tall(len(f)) for _, f in rows) + 30), PAPER); d = ImageDraw.Draw(im); y = 30
for title, files in rows:
    d.text((40, y), title, INK, big); y += 48
    for i, f in enumerate(files):
        wide = 2 if title[0] == "5" else 1; x, v = 40 + i % most * CELL * wide, y + i // most * (CELL + 10); w = CELL * wide - 14; dark = f.stem.endswith("light"); mark = f.parent.name in ("logo", "cavu")
        d.rectangle((x, v, x + w, v + CELL - 14), "#1f4a3a" if dark else "#e4e2dc"); im.paste("#ffffff" if dark else HOT if mark else INK, (x + 20, v + 14), picture(f, w - 40, CELL - 70)); d.text((x + 12, v + CELL - 42), f.stem, "#ffffff" if dark else INK, font)
    y += tall(len(files)) + 22
im.save(HERE / "overview.png", optimize=True)
