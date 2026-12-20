#!/usr/bin/env python3
"""Generate the default 1200x630 Open Graph / social preview card for
aristurtlehu.github.io.

Dark card matching the site theme: name + tagline + topic pills on the left,
the site avatar on the right, and the domain at the bottom.

Usage:
    python3 scripts/make-og-image.py

The script writes images/og-image.png. Requires Pillow and a TrueType font
(default DejaVu Sans; override the font directory with FONT_DIR).
"""
import os
from PIL import Image, ImageDraw, ImageFont

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

W, H = 1200, 630
BG = (27, 31, 36)             # #1b1f24 site background
TEXT = (230, 237, 243)        # #e6edf3
MUTED = (154, 165, 181)       # #9aa5b1
LINK = (108, 182, 255)        # #6cb6ff
PILL_BG = (36, 42, 49)        # #242a31
PILL_BORDER = (48, 54, 61)    # #30363d

FONT_DIR = os.environ.get("FONT_DIR", "/usr/share/fonts/truetype/dejavu")


def font(size, bold=False):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    p = os.path.join(FONT_DIR, name)
    if not os.path.exists(p):
        p = os.path.join(FONT_DIR, "LiberationSans-Bold.ttf" if bold else "LiberationSans-Regular.ttf")
    return ImageFont.truetype(p, size)


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    f_name = font(88, bold=True)
    f_tag = font(30)
    f_pill = font(23, bold=True)
    f_domain = font(28)

    # Avatar on the right
    avatar_path = os.path.join(REPO_ROOT, "images", "AbstractPNGpng.png")
    size = 290
    if os.path.exists(avatar_path):
        avatar = Image.open(avatar_path).convert("RGBA")
        side = min(avatar.size)
        left = (avatar.width - side) // 2
        top = (avatar.height - side) // 2
        avatar = avatar.crop((left, top, left + side, top + side)).resize((size, size), Image.Resampling.LANCZOS)
        mask = Image.new("L", (size, size), 0)
        ImageDraw.Draw(mask).ellipse((0, 0, size - 1, size - 1), fill=255)
        ax, ay = W - 80 - size, (H - size) // 2
        # subtle ring
        ring = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(ring).ellipse((ax - 6, ay - 6, ax + size + 5, ay + size + 5), outline=PILL_BORDER + (255,), width=6)
        img.paste(ring, (0, 0), ring)
        img.paste(avatar, (ax, ay), mask)

    x = 84

    # Name
    d.text((x, 150), "Renyi Yang", font=f_name, fill=TEXT)

    # Tagline
    d.text((x, 280), "Computer Science · AI · Forward Deployment", font=f_tag, fill=LINK)

    # Topic pills
    pills = ["AI Systems", "OCR Pipelines", "NPU Acceleration"]
    px, py = x, 380
    for p_ in pills:
        tw = d.textlength(p_, font=f_pill)
        fw = tw + 40
        d.rounded_rectangle([px, py, px + fw, py + 56], radius=28, fill=PILL_BG, outline=PILL_BORDER, width=2)
        d.text((px + 20, py + 14), p_, font=f_pill, fill=TEXT)
        px += fw + 14

    # Domain chip
    domain = "aristurtlehu.github.io"
    dw = d.textlength(domain, font=f_domain)
    d.rounded_rectangle([x, H - 108, x + dw + 56, H - 52], radius=28, fill=PILL_BG, outline=PILL_BORDER, width=2)
    d.text((x + 28, H - 96), domain, font=f_domain, fill=MUTED)

    out = os.path.join(REPO_ROOT, "images", "og-image.png")
    img.save(out, "PNG")
    print("wrote", os.path.normpath(out), img.size)


if __name__ == "__main__":
    main()
