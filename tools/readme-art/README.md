# readme-art

The script that draws the animated banners and buttons in [`profile/README.md`](../../profile/README.md).

Each output in `assets/readme/` is a single SVG file. Each one:

- uses pixel art (`shape-rendering: crispEdges`) and CSS `@keyframes` loops;
- needs no JavaScript and makes no external requests: fonts and images are embedded as `data:` URIs;
- has `role="img"`, a `<title>` and a full `aria-label`;
- stops on a chosen still frame when the viewer sets `prefers-reduced-motion: reduce`;
- stays well under 1 MB.

## Build

```bash
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/python build.py
```

`build.py` rewrites every file in `../../assets/readme/` and prints each file's size.

To change one banner, edit its function in `build.py`. The functions are `hero`, `practices`, `arena`, `disclosure`, `credits` and `button`. Then run the build again.

## Inputs

| Path | What it is |
| --- | --- |
| `fonts/` | Archivo Condensed ExtraBold, Geist Mono and Silkscreen, all SIL OFL 1.1 (see `fonts/OFL.txt`). `svglib.py` subsets them to WOFF2 when it builds a banner and stops if a glyph is missing. |
| `data/operators-sheet.png` | Evaluris Arena operator portraits as a 7 × 4 grid of tiles. Columns: skin tones 1–6, then the masked look. Rows: ECCF men, ECCF women, EQCF men, EQCF women. |
| `data/logo-*.png` | Evaluris logo crops. |
| `sprites.py` | Hand-drawn pixel grids: the operator, icons and pins. |
| `svglib.py` | Brand colours, font embedding and the `Banner` helper. |

`extract_sprites.py` rebuilds `data/` from the Evaluris brand sources. It only reads them:

```bash
.venv/bin/python extract_sprites.py <arena operator portraits dir> <web public dir>
```

## Checking a change

- Open each SVG straight in a browser, then again inside an `<img>` tag (GitHub shows them this way), and check that the animation runs.
- Turn on reduced motion (in the OS, or with DevTools rendering emulation) and check the still frame.
- Make sure nothing points outside the file: `grep -E 'href="http|url\(http' ../../assets/readme/*.svg` should print nothing.
