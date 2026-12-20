#!/usr/bin/env python3
"""Generate the 1200x630 Open Graph / social preview card for
aristurtlehu.github.io.

Dark card matching the site theme: name + tagline + two topic pills on the
left, and the site avatar with a soft shadow on the right.

Usage:
    python3 scripts/make-og-image.py

Writes images/og-image.png. Requires Pillow and a TrueType font: Lato is
preferred (searched in the common Linux font dirs), with DejaVu Sans as
fallback. Override the font directory with FONT_DIR.
"""
import os
from PIL import Image, ImageDraw, ImageFilter, ImageFont

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

W, H = 1200, 630
BG = (27, 31, 36)             # #1b1f24 site background
TEXT = (230, 237, 243)        # #e6edf3
SUBTEXT = (201, 209, 217)     # #c9d1d9
LINK = (108, 182, 255)        # #6cb6ff
PILL_BG = (36, 42, 49)        # #242a31
PILL_BORDER = (48, 54, 61)    # #30363d

FONT_DIR = os.environ.get("FONT_DIR")
FONT_SEARCH_DIRS = [
    d for d in [
        FONT_DIR,
        "/usr/share/fonts/truetype/lato",
        "/usr/share/fonts/truetype/liberation",
        "/usr/share/fonts/truetype/dejavu",
    ] if d
]

# weight -> candidate file names, in preference order
FONT_CANDIDATES = {
    "black": ["Lato-Black.ttf", "Lato-Heavy.ttf", "DejaVuSans-Bold.ttf", "LiberationSans-Bold.ttf"],
    "bold": ["Lato-Bold.ttf", "Lato-Semibold.ttf", "DejaVuSans-Bold.ttf", "LiberationSans-Bold.ttf"],
    "medium": ["Lato-Medium.ttf", "Lato-Regular.ttf", "DejaVuSans.ttf", "LiberationSans-Regular.ttf"],
    "regular": ["Lato-Regular.ttf", "DejaVuSans.ttf", "LiberationSans-Regular.ttf"],
}


def font(weight, size):
    for directory in FONT_SEARCH_DIRS:
        for name in FONT_CANDIDATES[weight]:
            path = os.path.join(directory, name)
            if os.path.exists(path):
                return ImageFont.truetype(path, size)
    raise FileNotFoundError(f"No usable font found for weight {weight!r}")


def tracked_text(draw, xy, text, fnt, fill, tracking=0):
    """Draw text with per-character spacing (tracking can be negative)."""
    x, y = xy
    for ch in text:
        draw.text((x, y), ch, font=fnt, fill=fill)
        x += draw.textlength(ch, font=fnt) + tracking



def ink_bbox(text, fnt):
    """Actual rendered ink bounding box of text drawn at origin (0, 0)."""
    pad = 40
    tmp = Image.new("L", (int(fnt.getlength(text)) + 2 * pad, fnt.size * 2 + 2 * pad), 0)
    ImageDraw.Draw(tmp).text((pad, pad), text, font=fnt, fill=255)
    b = tmp.getbbox()
    return (b[0] - pad, b[1] - pad, b[2] - pad, b[3] - pad)


def main():
    img = Image.new("RGBA", (W, H), BG + (255,))
    d = ImageDraw.Draw(img)

    f_name = font("black", 112)
    f_tag = font("medium", 34)
    f_pill = font("bold", 27)

    # Subtle blue glow behind the avatar on the right
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse((720, 20, 1210, 530), fill=(108, 182, 255, 26))
    glow = glow.filter(ImageFilter.GaussianBlur(90))
    img.alpha_composite(glow)

    # Avatar on the right: soft shadow, ring, circular portrait
    avatar_path = os.path.join(REPO_ROOT, "images", "AbstractPNGpng.png")
    size = 340
    ax, ay = W - 80 - size, (H - size) // 2
    if os.path.exists(avatar_path):
        shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(shadow).ellipse((ax - 4, ay + 10, ax + size + 4, ay + size + 18), fill=(0, 0, 0, 140))
        shadow = shadow.filter(ImageFilter.GaussianBlur(22))
        img.alpha_composite(shadow)

        ring = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        rd = ImageDraw.Draw(ring)
        rd.ellipse((ax - 8, ay - 8, ax + size + 7, ay + size + 7), outline=(108, 182, 255, 70), width=7)
        rd.ellipse((ax - 3, ay - 3, ax + size + 2, ay + size + 2), outline=(255, 255, 255, 28), width=2)
        img.alpha_composite(ring)

        avatar = Image.open(avatar_path).convert("RGBA")
        side = min(avatar.size)
        left = (avatar.width - side) // 2
        top = (avatar.height - side) // 2
        avatar = avatar.crop((left, top, left + side, top + side)).resize((size, size), Image.Resampling.LANCZOS)
        mask = Image.new("L", (size, size), 0)
        ImageDraw.Draw(mask).ellipse((0, 0, size - 1, size - 1), fill=255)
        img.paste(avatar, (ax, ay), mask)

    d = ImageDraw.Draw(img)
    x = 84

    # Name (tight tracking)
    tracked_text(d, (x, 144), "Renyi Yang", f_name, TEXT, tracking=-2)

    # Tagline: light gray segments, blue separators
    segments = ["Computer Science", "Systems"]
    tx, ty = x, 300
    for i, segment in enumerate(segments):
        d.text((tx, ty), segment, font=f_tag, fill=LINK)
        tx += d.textlength(segment, font=f_tag)
        if i < len(segments) - 1:
            d.text((tx, ty), "  ·  ", font=f_tag, fill=LINK)
            tx += d.textlength("  ·  ", font=f_tag)

    # Two topic pills, same height. Text is optically centred on its cap
    # height (ignoring the descender of "y"/"p"), which leaves slightly more
    # space above than below so the label does not look low.
    pills = ["AI Systems", "Forward Deployment"]
    metrics = [(p_, ink_bbox(p_, f_pill)) for p_ in pills]
    cap_boxes = [ink_bbox(p_.upper(), f_pill) for p_ in pills]
    cap_top = min(b[1] for b in cap_boxes)
    cap_bottom = max(b[3] for b in cap_boxes)
    cap_h = cap_bottom - cap_top
    pad_x = 24
    pill_h = 60
    top_pad_cap = round((pill_h - cap_h) / 2)
    origin_y = top_pad_cap - cap_top
    px, py = x, 408
    for p_, b in metrics:
        ink_w = b[2] - b[0]
        pill_w = ink_w + 2 * pad_x
        d.rounded_rectangle(
            [px, py, px + pill_w - 1, py + pill_h - 1],
            radius=pill_h // 2,
            fill=PILL_BG,
            outline=PILL_BORDER,
            width=2,
        )
        d.text((px + pad_x - b[0], py + origin_y), p_, font=f_pill, fill=TEXT)
        px += pill_w + 18

    out = os.path.join(REPO_ROOT, "images", "og-image.png")
    img.convert("RGB").save(out, "PNG", optimize=True)
    print("wrote", os.path.normpath(out), (W, H))


if __name__ == "__main__":
    main()
