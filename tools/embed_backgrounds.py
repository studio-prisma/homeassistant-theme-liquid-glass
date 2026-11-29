"""Embed the default backgrounds into themes/liquid_glass.yaml as WebP data URIs.

The theme ships its backgrounds inline, so HACS delivers everything and nothing
has to be copied into /config/www (which Home Assistant serves without login).

Each background is defined once as a YAML anchor (&lg_bg_<name>) and reused by
the other variants via an alias (*lg_bg_<name>). This script rewrites only the
anchor definition lines, so it can be re-run after a source PNG changes.

Usage (from the repository root):
    uv run --with pillow python tools/embed_backgrounds.py
"""

from __future__ import annotations

import base64
import io
import re
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
THEME = ROOT / "themes" / "liquid_glass.yaml"
SOURCES = ROOT / "docs" / "assets" / "backgrounds"

# Backgrounds the theme variants use. calm and night stay optional docs assets.
EMBEDDED = ("aurora", "dawn")

# 1920x1200 at q90 is visually identical to the PNGs; q82 shows blocking in
# the dark gradients. WebP rather than AVIF for older wall tablets.
MAX_SIZE = (1920, 1200)
QUALITY = 90


def encode(name: str) -> str:
    """Return the background as a base64 WebP string."""
    image = Image.open(SOURCES / f"{name}.png").convert("RGB")
    if image.width > MAX_SIZE[0]:
        image = image.resize(MAX_SIZE, Image.LANCZOS)
    buffer = io.BytesIO()
    image.save(buffer, "WEBP", quality=QUALITY, method=6)
    return base64.b64encode(buffer.getvalue()).decode("ascii")


def main() -> int:
    text = THEME.read_text(encoding="utf-8")
    for name in EMBEDDED:
        pattern = re.compile(
            rf"^(  lovelace-background: &lg_bg_{name} ).*$", re.MULTILINE
        )
        if len(pattern.findall(text)) != 1:
            print(f"expected exactly one &lg_bg_{name} anchor", file=sys.stderr)
            return 1
        value = (
            "'center / cover no-repeat "
            f'url("data:image/webp;base64,{encode(name)}") '
            "fixed, var(--primary-background-color)'"
        )
        text = pattern.sub(lambda m: m.group(1) + value, text)
        print(f"{name}: {len(value) // 1024} KB")
    THEME.write_text(text, encoding="utf-8", newline="\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
