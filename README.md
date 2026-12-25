# Washingbear Workshop

The logo, lettering and design studies of Washingbear Workshop.

![Every version of the raccoon](overview.png)

## The logo

| File | Use |
|---|---|
| [`logo/raccoon.svg`](logo/raccoon.svg) | Line drawing, for dark ink on a light ground and for raised parts |
| [`logo/raccoon_light.svg`](logo/raccoon_light.svg) | Face filled in, for light ink on a dark ground, such as white print on a circuit board |

Use the light version on dark grounds. The line drawing in light ink looks like a negative, with a pale mask around the eyes.

## The lettering

[`lettering/letters.py`](lettering/letters.py) draws a monospaced alphabet after engraved nameplates, where one round-tipped cutter draws every letter. The name of a product uses the same line width as the raccoon beside it, and the small capitals use half of that. [`specimen.svg`](lettering/specimen.svg) shows all letters. The capitals Q, X and Z do not exist yet, and the large lower case has only c, a, v and u.

## Steps

| Folder | Content |
|---|---|
| [`original/`](original/) | The first raccoon, an 80 × 44 pixel bitmap called "wabe", from the displays of the keypad and Paw60 keyboards |
| [`studies/1-first-versions/`](studies/1-first-versions/) | Five redrawings of the bitmap, and the face of the coin alone for dark grounds. Line was the closest |
| [`studies/2-geometric/`](studies/2-geometric/) | Line drawn by strict rules for angles and arcs. Turned down because of its odd proportions |
| [`studies/3-line-reworked/`](studies/3-line-reworked/) | Line again, from its own proportions. Near was the closest |
| [`studies/4-cuter-near/`](studies/4-cuter-near/) | Near with larger and lower eyes, a smaller nose and softer cheeks. `d-bigger-eyes` became the logo |
| [`studies/5-lettering/`](studies/5-lettering/) | Nameplate sketches, from a ready-made typeface to the monospaced alphabet |
| [`in-use/cavu/`](in-use/cavu/) | The nameplate and the circuit board of the [cavu](https://github.com/pedapudi/cavu) air purifier |

The `sheet` pictures are working sketches in the order in which they were made.

## Change and redraw

```sh
pip install -r requirements.txt
python3 logo/draw.py                # the raccoon
python3 lettering/specimen.py       # the alphabet
python3 overview.py                 # the picture above
```

Each study folder also has the script that wrote its SVG files. cavu keeps its own copies of the raccoon and the alphabet, so a change here does not reach it by itself.
