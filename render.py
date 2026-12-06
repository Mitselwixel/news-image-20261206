#!/usr/bin/env python3
"""Build-time generator for the News Image 6 Dec 2026 entry.

Draws a 1024x1024 infographic of the day's top world news. Uses Pillow,
but this script is ONLY run at build time — main.py (the graded entry)
is stdlib-only and never imports Pillow.
"""

import os
import textwrap

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024
BG = (13, 27, 42)          # deep navy
PANEL = (27, 45, 66)       # panel navy
ACCENT = (255, 196, 0)     # gold
TEXT = (240, 244, 248)
MUTED = (176, 190, 205)
RULE = (64, 92, 120)

STORIES = [
    ("1", "FORT HOOD EXECUTION",
     "Ex-Army Maj. Nidal Hasan executed by firing squad at Fort Hood,",
     "17 years after killing 13 people in the 2009 massacre."),
    ("2", "CHINA TUNNEL FIRE KILLS 26",
     "A truck fire in an expressway tunnel in Fujian province kills",
     "26 people; blaze engulfs the tunnel late on Friday night."),
    ("3", "PAKISTAN MINE ATTACK",
     "Militants storm the Reko Diq mine in Balochistan, killing eight",
     "and seizing hostages, including Australian nationals."),
    ("4", "SAUDI COALITION STRIKES HOUTHIS",
     "Saudi-led coalition hits Houthi targets after a missile aimed",
     "at Riyadh is intercepted; Houthis threaten Saudi ports."),
    ("5", "U.S. F-16 DOWN NEAR HORMUZ",
     "A U.S. F-16 goes down over the Strait of Hormuz; the pilot is",
     "rescued by an unmanned Navy boat amid the U.S.-Iran standoff."),
    ("6", "600,000 RUSSIAN TROOPS KILLED",
     "UK spy chief says more than 600,000 Russian troops have been",
     "killed in Ukraine since the full-scale invasion began."),
    ("7", "KIM JONG UN IN BEIJING",
     "North Korea's Kim arrives by armored train for his first state",
     "visit to China, holding talks with President Xi Jinping."),
]


def font(size, bold=False):
    for path in (
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold
        else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf" if bold
        else "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
    ):
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # Header band
    d.rectangle([0, 0, W, 150], fill=(10, 20, 33))
    d.rectangle([0, 150, W, 156], fill=ACCENT)
    d.text((48, 28), "6 DECEMBER 2026", font=font(52, bold=True), fill=ACCENT)
    d.text((48, 96), "WORLD NEWS IN ONE IMAGE  \u00b7  SUNDAY",
           font=font(24, bold=True), fill=TEXT)

    # Story blocks: 7 rows
    y = 176
    row_h = 106
    for num, headline, line1, line2 in STORIES:
        d.rounded_rectangle([32, y, W - 32, y + row_h - 14], radius=12, fill=PANEL)
        d.ellipse([52, y + 22, 96, y + 66], fill=ACCENT)
        d.text((70, y + 27), num, font=font(26, bold=True), fill=(13, 27, 42),
               anchor="mm")
        d.text((116, y + 12), headline, font=font(25, bold=True), fill=TEXT)
        d.text((116, y + 46), line1, font=font(19), fill=MUTED)
        d.text((116, y + 70), line2, font=font(19), fill=MUTED)
        y += row_h

    # Footer
    fy = y + 8
    d.line([48, fy, W - 48, fy], fill=RULE, width=2)
    d.text((48, fy + 14), "Sources: Associated Press, Reuters  \u00b7  Headlines as of 6 Dec 2026 (WIB)",
           font=font(18), fill=MUTED)
    d.text((48, fy + 42), "Built for make.fun  \u00b7  @suga-makmur",
           font=font(18, bold=True), fill=ACCENT)

    img.save(OUT, "PNG")
    print(f"wrote {OUT} {img.size} {os.path.getsize(OUT)} bytes")


if __name__ == "__main__":
    main()
