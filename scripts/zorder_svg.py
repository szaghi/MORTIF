#!/usr/bin/env python3
"""Draw the gallery of the landing pages from the Morton codes MORTIF computes, as SVG images.

Usage: zorder_svg.py --theme light|dark DATA OUTDIR

DATA is the output of scripts/gallery_zorder.f90 (one record per line: cell2d, path2d, path3d, bits3d). Three images
are written in OUTDIR, in the documentation's colours (docs/.vitepress/theme/custom.css) and the family's fonts
(IBM Plex Sans and IBM Plex Mono); the dark ones carry the suffix -dark:

- zorder-2d.svg   the 8 x 8 grid: each cell holds its morton2D code, the curve joins the cells decoded from 0 to 63;
- zorder-3d.svg   the 4 x 4 x 4 grid in isometric view, the curve joining the points decoded from 0 to 63;
- interleave.svg  morton3D of one point: the bits of i, j and k spread over the code, and the code decoded back.

Nothing is computed here but the drawing: every code and index comes from DATA. The same DATA gives the same bytes.
"""

import argparse
import colorsys
import math
import os
import sys

THEMES = {  # the Sumi roles of docs/.vitepress/theme/custom.css
    "light": {
        "ground": "#ffffff",
        "line": "#eadfdd",
        "ink": "#16171a",
        "muted": "#55585e",
        "mesh": "#6d7178",
        "link": "#c2185b",
        "seal": "#0b7a75",
    },
    "dark": {
        "ground": "#1c1318",
        "line": "#33262d",
        "ink": "#eef0f3",
        "muted": "#a7adb6",
        "mesh": "#8b949e",
        "link": "#ff7eb6",
        "seal": "#43d1c6",
    },
}
SANS = "'IBM Plex Sans', 'IBM Plex Sans Variable', system-ui, sans-serif"
MONO = "'IBM Plex Mono', ui-monospace, monospace"
SIZE = 400  # every image is SIZE x SIZE


def read_data(path):
    records = {"cell2d": [], "path2d": [], "path3d": [], "bits3d": []}
    with open(path, encoding="utf-8") as f:
        for line in f:
            fields = line.split()
            if fields and fields[0] in records:
                records[fields[0]].append([int(v) for v in fields[1:]])
    for key, rows in records.items():
        if not rows:
            sys.exit(f"zorder_svg: no {key} record in {path}")
    return records


def mix(a, b, t):
    """The colour a fraction t of the way from a to b, in hue, lightness and saturation (hue increasing)."""
    ha, la, sa = colorsys.rgb_to_hls(*(int(a[k : k + 2], 16) / 255 for k in (1, 3, 5)))
    hb, lb, sb = colorsys.rgb_to_hls(*(int(b[k : k + 2], 16) / 255 for k in (1, 3, 5)))
    hb += 1 if hb < ha else 0
    rgb = colorsys.hls_to_rgb((ha + (hb - ha) * t) % 1, la + (lb - la) * t, sa + (sb - sa) * t)
    return "#" + "".join(f"{round(v * 255):02x}" for v in rgb)


def f(x):
    """A coordinate, with one decimal and no trailing zero."""
    text = f"{x:.1f}"
    return text[:-2] if text.endswith(".0") else text


class Svg:
    def __init__(self, title, colours):
        self.c = colours
        self.parts = [
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {SIZE} {SIZE}" width="{SIZE}" height="{SIZE}" '
            f'role="img" aria-label="{title}">',
            f"<title>{title}</title>",
            f'<rect x="0.5" y="0.5" width="{SIZE - 1}" height="{SIZE - 1}" rx="8" fill="{colours["ground"]}" '
            f'stroke="{colours["line"]}"/>',
        ]

    def add(self, element):
        self.parts.append(element)

    def text(self, x, y, content, size=12, fill=None, family=MONO, anchor="start", weight=None, extra=""):
        weight = f' font-weight="{weight}"' if weight else ""
        self.add(
            f'<text x="{f(x)}" y="{f(y)}" font-family="{family}" font-size="{size}" fill="{fill or self.c["ink"]}" '
            f'text-anchor="{anchor}"{weight}{extra}>{content}</text>'
        )

    def heading(self, title, footer):
        self.text(20, 32, title, size=16, family=SANS, weight="600")
        self.text(20, SIZE - 14, footer, size=11, fill=self.c["muted"])

    def curve(self, points, width):
        """The Z-order curve: one segment per step, from the seal colour at code 0 to the link colour at the end."""
        steps = len(points) - 1
        for n in range(steps):
            (x0, y0), (x1, y1) = points[n], points[n + 1]
            colour = mix(self.c["seal"], self.c["link"], n / max(steps - 1, 1))
            self.add(
                f'<line x1="{f(x0)}" y1="{f(y0)}" x2="{f(x1)}" y2="{f(y1)}" stroke="{colour}" '
                f'stroke-width="{width}" stroke-linecap="round"/>'
            )
        for n, (x, y) in enumerate(points):
            colour = mix(self.c["seal"], self.c["link"], n / max(steps, 1))
            self.add(f'<circle cx="{f(x)}" cy="{f(y)}" r="{width}" fill="{colour}"/>')

    def write(self, path):
        with open(path, "w", encoding="utf-8", newline="\n") as out:
            out.write("\n".join([*self.parts, "</svg>"]) + "\n")


def zorder_2d(data, colours):
    cells = data["cell2d"]
    side = max(max(i, j) for i, j, _ in cells) + 1
    svg = Svg(f"morton2D on a {side} by {side} grid: each cell holds its code, the curve visits the codes in order",
              colours)
    svg.heading(f"morton2D: a {side} × {side} grid in Z-order", "codes from morton2D, the curve from demorton2D")
    cell, x0, y0 = 38, 60, 64
    svg.text(x0 + side * cell / 2, y0 - 8, "i →", size=12, fill=colours["muted"], anchor="middle")
    svg.text(x0 - 12, y0 + side * cell / 2, "j ↓", size=12, fill=colours["muted"], anchor="middle",
             extra=f' transform="rotate(-90 {f(x0 - 12)} {f(y0 + side * cell / 2)})"')
    for n in range(side + 1):
        svg.add(f'<line x1="{x0}" y1="{y0 + n * cell}" x2="{x0 + side * cell}" y2="{y0 + n * cell}" '
                f'stroke="{colours["line"]}"/>')
        svg.add(f'<line x1="{x0 + n * cell}" y1="{y0}" x2="{x0 + n * cell}" y2="{y0 + side * cell}" '
                f'stroke="{colours["line"]}"/>')
    path = sorted(data["path2d"])
    svg.curve([(x0 + (i + 0.5) * cell, y0 + (j + 0.5) * cell) for _, i, j in path], 2)
    halo = f' stroke="{colours["ground"]}" stroke-width="3" paint-order="stroke"'
    for i, j, code in cells:
        svg.text(x0 + i * cell + 3, y0 + j * cell + 11, str(code), size=9, fill=colours["muted"], extra=halo)
    return svg


def zorder_3d(data, colours):
    path = sorted(data["path3d"])
    side = max(max(i, j, k) for _, i, j, k in path) + 1
    svg = Svg(f"demorton3D of the codes 0 to {len(path) - 1}: the points of a {side} by {side} by {side} grid "
              "joined in Z-order", colours)
    svg.heading(f"demorton3D: a {side} × {side} × {side} grid in Z-order",
                f"codes 0 to {len(path) - 1} by demorton3D, in blocks of eight")
    azimuth, elevation = math.radians(30), math.radians(20)  # an orthographic view, no two points on one spot

    def view(i, j, k):
        return (i * math.cos(azimuth) - j * math.sin(azimuth),
                (i * math.sin(azimuth) + j * math.cos(azimuth)) * math.sin(elevation) - k * math.cos(elevation))

    m = side - 1
    box = [view(i, j, k) for i in (0, m) for j in (0, m) for k in (0, m)]
    xmin, xmax = min(x for x, _ in box), max(x for x, _ in box)
    ymin, ymax = min(y for _, y in box), max(y for _, y in box)
    s = min(280 / (xmax - xmin), 270 / (ymax - ymin))
    cx, cy = SIZE / 2 - s * (xmin + xmax) / 2, 222 - s * (ymin + ymax) / 2

    def project(i, j, k):
        x, y = view(i, j, k)
        return cx + s * x, cy + s * y

    corners = [(i, j, k) for i in (0, m) for j in (0, m) for k in (0, m)]
    for a in corners:
        for b in corners:
            if a < b and sum(p != q for p, q in zip(a, b, strict=True)) == 1:
                (xa, ya), (xb, yb) = project(*a), project(*b)
                svg.add(f'<line x1="{f(xa)}" y1="{f(ya)}" x2="{f(xb)}" y2="{f(yb)}" stroke="{colours["mesh"]}" '
                        f'stroke-opacity="0.45" stroke-dasharray="3 3"/>')
    for label, end in (("i", (m + 0.45, 0, 0)), ("j", (0, m + 0.45, 0)), ("k", (0, 0, m + 0.4))):
        x, y = project(*end)
        svg.text(x, y + 4, label, size=13, fill=colours["muted"], anchor="middle")
    # the curve: eight blocks of eight codes, each a 2 x 2 x 2 cube in Z-order, joined by the jumps between blocks
    points = [project(i, j, k) for _, i, j, k in path]
    blocks = (len(points) + 7) // 8
    for n in range(len(points) - 1):
        (x0, y0), (x1, y1) = points[n], points[n + 1]
        if (n + 1) % 8:
            colour = mix(colours["seal"], colours["link"], (n // 8) / max(blocks - 1, 1))
            style = 'stroke-width="2.2"'
        else:
            colour, style = colours["mesh"], 'stroke-width="1" stroke-dasharray="3 3"'
        svg.add(f'<line x1="{f(x0)}" y1="{f(y0)}" x2="{f(x1)}" y2="{f(y1)}" stroke="{colour}" {style} '
                'stroke-linecap="round"/>')
    for n, (x, y) in enumerate(points):
        colour = mix(colours["seal"], colours["link"], (n // 8) / max(blocks - 1, 1))
        svg.add(f'<circle cx="{f(x)}" cy="{f(y)}" r="2.4" fill="{colour}"/>')
    return svg


def interleave(data, colours):
    i, j, k, code, di, dj, dk = data["bits3d"][0]
    nbits = 3 * max(v.bit_length() for v in (i, j, k))
    axes = (("i", i, colours["link"]), ("j", j, colours["seal"]), ("k", k, colours["mesh"]))
    svg = Svg(f"morton3D of i = {i}, j = {j}, k = {k}: the bits of the three indexes interleaved into the code {code}",
              colours)
    svg.heading("morton3D: three indexes, one code", f"demorton3D({code}) gives back i = {di}, j = {dj}, k = {dk}")
    box, gap, x0 = 30, 4, 84

    def column_x(position):  # bit 0 at the right
        return x0 + (nbits - 1 - position) * (box + gap)

    def bit_box(position, y, value, colour):
        x = column_x(position)
        opacity = "0.22" if value else "0.05"
        svg.add(f'<rect x="{f(x)}" y="{f(y)}" width="{box}" height="{box}" rx="3" fill="{colour}" '
                f'fill-opacity="{opacity}" stroke="{colour}"/>')
        svg.text(x + box / 2, y + box / 2 + 5, str(value), size=14, anchor="middle")

    code_y = 250
    for p in range(nbits):
        svg.text(column_x(p) + box / 2, code_y - 10, str(p), size=9, fill=colours["muted"], anchor="middle")
    for axis, (name, value, colour) in enumerate(axes):
        y = 58 + axis * 48
        svg.text(20, y + box / 2 + 5, f"{name} = {value}", size=13, fill=colour, weight="600")
        for b in range(nbits // 3):
            p = 3 * b + axis
            x = column_x(p) + box / 2
            svg.add(f'<line x1="{f(x)}" y1="{f(y + box)}" x2="{f(x)}" y2="{f(code_y - 22)}" stroke="{colour}" '
                    f'stroke-opacity="0.6" stroke-dasharray="2 3"/>')
            bit_box(p, y, (value >> b) & 1, colour)
    svg.text(20, code_y + box / 2 + 5, "code", size=13, weight="600")
    for p in range(nbits):
        bit_box(p, code_y, (code >> p) & 1, axes[p % 3][2])
    svg.text(20, code_y + 70, f"morton3D(i={i}, j={j}, k={k}) = {code}", size=13)
    svg.text(20, code_y + 92, "bit 3b of the code is bit b of i,", size=11, fill=colours["muted"])
    svg.text(20, code_y + 108, "bit 3b+1 of j, bit 3b+2 of k", size=11, fill=colours["muted"])
    return svg


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--theme", choices=sorted(THEMES), required=True)
    parser.add_argument("data")
    parser.add_argument("outdir")
    args = parser.parse_args()
    data = read_data(args.data)
    colours = THEMES[args.theme]
    suffix = "" if args.theme == "light" else "-dark"
    for name, draw in (("zorder-2d", zorder_2d), ("zorder-3d", zorder_3d), ("interleave", interleave)):
        draw(data, colours).write(os.path.join(args.outdir, f"{name}{suffix}.svg"))


if __name__ == "__main__":
    main()
