# 24 GHz Wearable Patch Antenna Array

Project website for CCNY Senior Design, Fall 2026, Group 4: Menachem Grossbaum, Kenneth Vazquez, Diandre Smith, John Santana, Xavier Brown, Babacar Sarr.

A 2×2 series-fed patch antenna array at 24 GHz on Rogers RO4350B, with a 3D-printed wearable enclosure.

## Layout

- `index.html` and the other pages: the site, plain static HTML. Serve the repository root as is (Cloudflare Pages or GitHub Pages, no build step).
- `img/`: figures, renders, photos and the assembly animation.
- `files/`: downloads (antenna STEP, enclosure assembly STEP, Gerber, KiCad and HFSS projects).
- `katex/`: KaTeX stylesheet and fonts for the equations.
- `source/`: scripts used to generate the pages (`build.py`, `content.py`, `tex.js`) and the enclosure drawings (`enclosure_drawings.py`). `build.py` writes the pages into a `site/` folder next to it.
