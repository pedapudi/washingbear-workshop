"""Writes specimen.svg: the whole alphabet, and the name cavu in its large letters.   usage: python3 specimen.py      (needs numpy and manifold3d)"""
import pathlib
from letters import LARGE, SMALL, line

ROWS = ("ABCDEFGHIJKLM", "NOPRSTUVWY", "0123456789 v.")
s = line("cavu", LARGE, 19, 2.2, 24.3).translate((0, 19))
for i, row in enumerate(ROWS): s = s + line(row, SMALL, 7, 1.5, 6.8).translate((0, 34 + 11 * i))
x0, y0, x1, y1 = s.bounds(); d = " ".join("M" + " ".join(f"{x:.2f},{y:.2f}" for x, y in p) + "Z" for p in s.simplify(.01).to_polygons())
(pathlib.Path(__file__).parent / "specimen.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0 - 4:.1f} {y0 - 4:.1f} {x1 - x0 + 8:.1f} {y1 - y0 + 8:.1f}"><title>Washingbear Workshop lettering</title><path fill-rule="evenodd" d="{d}"/></svg>\n')
