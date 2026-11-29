# Rebuild the README figures

Run these commands from this directory with Python 3.9 or later. The scripts use the standard library and the font files in [fonts/](fonts/).

```shell
python render.py
python render_zh.py
```

The first command writes the light and dark English SVGs to the [parent directory](../). The second reads those four SVGs and writes the matching Simplified Chinese figures. [Figure layout and English labels](figure.json) · [Chinese labels and descriptions](zh-CN.json)

Each SVG includes its fonts, license notices, title and description. The Comic Neue, Lato and ParaInk Han web fonts carry the SIL Open Font License. [Comic Neue notice](fonts/ComicNeue-OFL.txt) · [Lato notice](fonts/Lato-OFL.txt) · [Chinese font notice](fonts/WenKai-OFL.txt)

The shared [historical operational screenshot](../desktop-batch.png) is a flattened, redacted PNG. Its AbqJobPilot build is unknown. [Release verification scope](../../COMPATIBILITY.md#reading-historical-results)
