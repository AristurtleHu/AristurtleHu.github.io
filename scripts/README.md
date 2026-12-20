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
- A TrueType font; defaults to DejaVu Sans (`/usr/share/fonts/truetype/dejavu`),
  override with the `FONT_DIR` environment variable
- The avatar at `images/AbstractPNGpng.png`, composited as a circular portrait

The card uses the dark site palette: name, tagline, topic pills, avatar and
domain. The output is committed to the repo, so the build itself does not need
Pillow.
