# /// script
# requires-python = ">=3.10"
# dependencies = ["pillow>=11", "vtracer>=1,<2"]
# ///
"""Turn a two-colour line mark (dark stroke + accent) into an SVG with exact hex colours.

    uv run scripts/trace_mark.py mark.png mark.svg
    uv run scripts/trace_mark.py mark.png mark.svg --ink '#121214' --accent '#FF5B14' --paper '#F4F1EA'

Every pixel goes to the nearest of paper / ink / accent, and ink and accent are
traced separately. The SVG has a transparent background and only those two fills.
"""

import argparse
import re
from pathlib import Path

import vtracer
from PIL import Image, ImageColor, ImageFilter


def trace(mask):
    config = vtracer.Config(clustering="bw", mode="spline", filter_speckle=8, path_precision=2)
    svg = config.convert_pixels(mask.convert("RGBA").tobytes(), *mask.size)
    out = []
    for tag in re.findall(r"<path\b[^>]*>", svg):
        d = re.search(r'\bd="([^"]+)"', tag)
        t = re.search(r'\btransform="([^"]+)"', tag)
        if d:
            out.append(f'<path d="{d[1]}"' + (f' transform="{t[1]}"' if t else "") + "/>")
    return out


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("src", type=Path)
    p.add_argument("dst", type=Path)
    p.add_argument("--ink", default="#121214")
    p.add_argument("--accent", default="#FF5B14")
    p.add_argument("--paper", default="#F4F1EA")
    p.add_argument("--scale", type=int, default=4, help="upscale before tracing (small inputs trace badly)")
    a = p.parse_args()

    rgba = Image.open(a.src).convert("RGBA")
    flat = Image.new("RGBA", rgba.size, a.paper)
    flat.alpha_composite(rgba)
    w, h = flat.width * a.scale, flat.height * a.scale
    im = flat.convert("RGB").resize((w, h), Image.LANCZOS)

    pal = Image.new("P", (1, 1))
    colours = [ImageColor.getrgb(c) for c in (a.paper, a.ink, a.accent)]
    pal.putpalette([v for c in colours for v in c] + list(colours[0]) * 253)
    index = im.quantize(palette=pal, dither=Image.Dither.NONE)

    groups = []
    for i, (name, colour) in enumerate((("ink", a.ink), ("accent", a.accent)), start=1):
        mask = index.point([0 if v == i else 255 for v in range(256)], "L")
        # the median drops the one-pixel fringe where ink fades into paper
        paths = trace(mask.filter(ImageFilter.MedianFilter(5)))
        if not paths:
            raise SystemExit(f"no {name} ({colour}) area found in {a.src}")
        groups.append(f'<g id="{name}" fill="{colour}">' + "".join(paths) + "</g>")

    a.dst.write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}">' + "".join(groups) + "</svg>\n"
    )
    print(f"{a.dst}: {a.dst.stat().st_size} bytes")


if __name__ == "__main__":
    main()
