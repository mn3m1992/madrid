#!/usr/bin/env python3
"""Build the app icons from the Real Madrid crest on a black + orange badge.

Downloads the crest, then writes the PNG sizes the manifest and browsers use.
Run from the repository root: python3 scripts/make_icons.py
"""
import urllib.request
from PIL import Image, ImageDraw

ORANGE = (255, 110, 38, 255)
BLACK = (0, 0, 0, 255)
CREST_URL = "https://a.espncdn.com/i/teamlogos/soccer/500/86.png"


def fetch_crest(path="crest-src.png"):
    req = urllib.request.Request(CREST_URL, headers={"User-Agent": "madrid-icons/1.0"})
    with urllib.request.urlopen(req, timeout=30) as r, open(path, "wb") as f:
        f.write(r.read())
    return path


def make(size, crest_path, crest_h_frac=0.70, ring_frac=0.455, ring_w_frac=0.028, ss=4):
    S = size * ss
    img = Image.new("RGBA", (S, S), BLACK)
    d = ImageDraw.Draw(img)
    c = S / 2
    r = S * ring_frac
    w = max(2, int(S * ring_w_frac))
    d.ellipse([c - r, c - r, c + r, c + r], outline=ORANGE, width=w)
    crest = Image.open(crest_path).convert("RGBA")
    crest = crest.crop(crest.getbbox())
    target_h = int(S * crest_h_frac)
    target_w = int(crest.width * target_h / crest.height)
    crest = crest.resize((target_w, target_h), Image.LANCZOS)
    img.alpha_composite(crest, (int(c - target_w / 2), int(c - target_h / 2)))
    return img.resize((size, size), Image.LANCZOS)


def main():
    crest = fetch_crest()
    make(512, crest).save("icon-512.png")
    make(192, crest).save("icon-192.png")
    make(180, crest).save("apple-touch-icon.png")
    make(64, crest).save("favicon-64.png")
    make(32, crest).save("favicon-32.png")
    make(512, crest, crest_h_frac=0.52, ring_frac=0.365, ring_w_frac=0.024).save("icon-maskable-512.png")
    print("icons written")


if __name__ == "__main__":
    main()
