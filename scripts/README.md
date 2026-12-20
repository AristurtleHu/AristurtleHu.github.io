# scripts/

Utility scripts for this repository.

## `make-og-image.py`

Generates the default Open Graph / social preview card at
`images/og-image.png` (1200x630 PNG) used by `_includes/seo.html` when a page
does not define its own header image.

```
python3 scripts/make-og-image.py
```

Requirements:

- Python 3 with [Pillow](https://python-pillow.org) (`pip install Pillow`)
- A TrueType font: Lato is preferred (`/usr/share/fonts/truetype/lato`), with
  DejaVu Sans / Liberation Sans as fallback; override with `FONT_DIR`
- The avatar at `images/AbstractPNGpng.png`, composited as a circular portrait
  with a ring and soft shadow

The card uses the dark site palette: name, tagline with blue separators, two
topic pills (AI Systems / Forward Deployment), and the avatar with a soft glow
and shadow. The output is committed to the repo, so the build itself does not
need Pillow.
