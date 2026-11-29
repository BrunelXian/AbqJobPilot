"""Render the four English SVG assets with the Python standard library."""
import base64
import json
from pathlib import Path
from xml.sax.saxutils import escape

SRC = Path(__file__).resolve().parent
OUT = SRC.parent
CFG = json.loads((SRC / "figure.json").read_text(encoding="utf-8"))


def path(d, fill="none"):
    return f'<path d="{d}" fill="{fill}"/>'


def dot(x, y, radius=2.5):
    return f'<circle cx="{x}" cy="{y}" r="{radius}" fill="currentColor" stroke="none"/>'


def text(x, y, value, size, theme, *, title=False, center=False):
    family, weight = ("Comic Neue", 700) if title else ("Lato", 400)
    color = theme["ink" if title else "muted"]
    anchor = "middle" if center else "start"
    return (f'<text x="{x}" y="{y}" font-family="{family}, sans-serif" font-size="{size}" '
            f'font-weight="{weight}" text-anchor="{anchor}" fill="{color}" stroke="none">{escape(value)}</text>')


def frame(w, h, fill):
    # Relative cubic controls introduce a slight bow without moving connector endpoints.
    return path(f"M15 2 Q{w*.48:.1f} 0 {w-15} 2 Q{w-2} 2 {w-2} 15 "
                f"Q{w:.1f} {h*.54:.1f} {w-2} {h-14} Q{w-3} {h-2} {w-16} {h-2} "
                f"Q{w*.47:.1f} {h} 14 {h-2} Q2 {h-2} 2 {h-15} "
                f"Q1 {h*.53:.1f} 2 16 Q2 5 15 2 Z", fill)


def icon(name, x, y, scale, ink, wash):
    # Each drawing uses a local 64 x 56 coordinate system.
    if name == "lightweight":
        art = path("M11 46 Q11 29 22 16 Q35 3 56 4 Q54 20 44 31 L38 31 L39 35 Q26 46 11 46Z", wash)
        art += path("M6 52 Q24 32 49 12 M19 37 L19 28 M25 32 Q32 32 38 29 M31 26 L32 17 M36 22 L44 21")
    elif name in ("standalone", "desktop", "terminal"):
        art = path("M9 10 Q31 9 54 10 Q58 10 58 15 L57 43 Q57 47 53 47 L10 46 Q5 46 5 41 L5 16 Q5 11 9 10Z", wash)
        art += path("M6 20 Q31 19 57 20") + dot(12,15,1.35) + dot(17,15,1.35)
        if name == "terminal":
            art += path("M14 27 L21 32 L14 38 M27 38 L39 38")
        elif name == "standalone":
            art += path("M17 26 L27 26 L27 38 L17 38Z M33 28 L46 28 M33 35 L43 35")
        else:
            art += path("M31 25 L47 33 L40 35 L44 42 L40 44 L36 37 L31 41Z",ink)
    elif name == "ports":
        art = path("M25 8 Q32 7 39 8 L39 20 Q32 21 25 20Z",wash)
        art += path("M32 21 L32 30 M11 39 L11 30 Q31 29 53 30 L53 39 M32 30 L32 39")
        for cx in (11,32,53):
            art += path(f"M{cx-5} 39 l10 0 l0 9 q-5 1 -10 0Z",wash)
    elif name == "agent":
        art = path("M11 12 Q29 9 47 12 Q54 13 54 21 L54 34 Q54 40 47 40 L32 41 L22 48 L22 41 L14 41 Q8 40 8 34 L8 20 Q8 14 11 12Z",wash)
        art += path("M18 33 Q26 24 32 29 T45 21")
    elif name == "queue":
        art = path("M15 10 L48 9 Q53 10 53 15 L52 47 Q52 51 47 51 L15 50 Q11 50 11 46 L12 15 Q12 11 15 10Z",wash)
        art += path("M23 5 L38 5 L38 13 L22 13Z",wash)
        for line in (21,31,41):
            art += path(f"M18 {line} l3 3 l5 -6 M31 {line} q6 -0.5 12 0")
    elif name == "abaqus":
        art = path("M23 6 L39 6 L39 13 Q52 17 56 27 L7 27 Q12 16 23 13Z",wash)
        art += path("M7 31 L56 31 Q51 40 39 43 L39 50 L24 50 L24 43 Q12 40 7 31Z",wash)
    else:
        raise ValueError(name)
    return (f'<g aria-hidden="true" transform="translate({x} {y}) scale({scale})" '
            f'color="{ink}" stroke="{ink}" stroke-width="2.4">{art}</g>')


def font_style():
    faces = []
    for family, stem, weight in (("Comic Neue", "ComicNeue", 700), ("Lato", "Lato", 400)):
        data = base64.b64encode((SRC / "fonts" / f"{stem}-{weight}.woff2").read_bytes()).decode()
        faces.append(f"@font-face{{font-family:'{family}';font-weight:{weight};"
                     f"src:url(data:font/woff2;base64,{data}) format('woff2')}}")
    return "<style>" + "".join(faces) + "</style>"


def hero(cfg, t):
    items = []
    for cx, (name, heading, subtitle, tone) in zip(cfg["centres"], cfg["items"]):
        art = icon(name, cx-34, 3, 1.06, t["ink"], t[tone])
        art += text(cx, 81, heading, 24, t, title=True, center=True)
        art += text(cx, 105, subtitle, 15, t, center=True)
        items.append(f'<g id="{name}" role="group" aria-label="{heading}">{art}</g>')
    return "".join(items)


def card(name, x, y, w, h, motif, theme, tone, heading, subtitle, prominent=False):
    art = frame(w, h, theme[tone])
    large = prominent
    art += icon(motif, 17 if large else 13, 12 if large else (h-45)/2, 1.03 if large else .8,
                theme["ink"], theme["paper"])
    left = 97 if large else 72
    art += text(left, 41 if large else h/2-1, heading, 33 if large else 25, theme, title=True)
    art += text(left, 66 if large else h/2+20, subtitle, 17 if large else 15, theme)
    return (f'<g id="{name}" role="group" aria-label="{escape(heading)}" '
            f'transform="translate({x} {y})" stroke="{theme["ink"]}" stroke-width="2">{art}</g>')


def ways(cfg, t):
    top, middle, bottom = 19, 149, 283
    w, h = 246, 72
    # A short tangent segment keeps the curved shaft centered between the arrow wings.
    entry_paths = ["M174 90 C174 116 330 114 365 140 L373 146",
                   "M480 90 V146",
                   "M786 90 C786 116 630 114 595 140 L587 146"]
    edges = [f'<path d="{d}" marker-end="url(#arrow)"/>' for d in entry_paths]
    art = (f'<g id="access-paths" aria-label="Three interface connections" fill="none" '
           f'stroke="{t["ink"]}" stroke-width="2.2">{"".join(edges)}</g>')
    for cx, (motif, heading, sub, tone) in zip(cfg["entry_centres"], cfg["entries"]):
        art += card(heading.lower(), cx-w/2, top, w, h, motif, t, tone, heading, sub)
    art += card("platform", 295, middle, 370, 84, "queue", t, "blue", *cfg["platform"], prominent=True)
    art += (f'<g id="solver-relationship" role="group" aria-label="External solver relationship">'
            f'<path d="M480 233 Q479 259 480 284" stroke="{t["accent"]}" stroke-width="2" '
            f'stroke-dasharray="5 5" fill="none"/>{text(494, 262, cfg["boundary"], 15, t)}</g>')
    art += card("solver", 327, bottom, 306, 65, "abaqus", t, "sheet", *cfg["solver"])
    return art


def render(name, config, theme, draw):
    cfg, t = CFG[config], CFG["themes"][theme]
    w, h = cfg["canvas"]
    licenses = "\n".join((SRC/"fonts"/p).read_text(encoding="utf-8") for p in ("ComicNeue-OFL.txt","Lato-OFL.txt"))
    marker = (f'<marker id="arrow" viewBox="-10 -6 12 12" refX="0" refY="0" markerWidth="12" '
              f'markerHeight="12" markerUnits="userSpaceOnUse" orient="auto"><path d="M-7.5 -4.3 L0 0 L-7.5 4.3" '
              f'fill="none" stroke="{t["ink"]}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></marker>')
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
           f'lang="en" role="img" aria-labelledby="title desc" stroke-linecap="round" stroke-linejoin="round">\n'
           f'<title id="title">{escape(cfg["title"])}</title>\n<desc id="desc">{escape(cfg["desc"])}</desc>\n'
           f'<defs>{font_style()}{marker if config=="ways" else ""}</defs>\n'
           f'<metadata>{escape(licenses)}</metadata>\n<rect width="{w}" height="{h}" fill="{t["paper"]}"/>\n'
           f'{draw(cfg,t)}\n</svg>\n')
    (OUT/f"{name}-en-{theme}.svg").write_bytes(svg.encode("utf-8"))


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for theme in CFG["themes"]:
        render("01-hero-principles", "hero", theme, hero)
        render("02-three-ways", "ways", theme, ways)
