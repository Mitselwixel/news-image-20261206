#!/usr/bin/env python3
"""News-image entry for make.fun news-image-20261206.

Draws a 1024x1024 PNG news-summary image for Sunday 6 December 2026.
Standard library only. Everything (PNG encoding, raster drawing, bitmap
font, starfield) is generated in code. Fully deterministic: fixed seed,
no clock, no network. Writes its only output to /output/entry.png.
"""

import os
import random
import struct
import zlib

W, H = 1024, 1024

# ---------------------------------------------------------------- palette
NAVY = (10, 16, 38)
NAVY2 = (16, 26, 58)
NAVY3 = (24, 38, 80)
PAPER = (247, 243, 234)
PANEL = (255, 253, 246)
INK = (18, 20, 28)
MUTED = (90, 88, 80)
WHITE = (255, 255, 255)
GOLD = (212, 175, 55)
GOLD_LT = (232, 200, 96)
RED = (178, 34, 34)
BLUE = (31, 78, 160)
GREEN = (27, 120, 70)
STAR_W = (235, 240, 255)
STAR_B = (180, 200, 240)
CHIP_BG = (20, 32, 66)
CHIP_BD = (120, 140, 190)

# ---------------------------------------------------------------- framebuffer
buf = bytearray(W * H * 3)


def set_px(x, y, c):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        buf[i], buf[i + 1], buf[i + 2] = c


def blend_px(x, y, c, a):
    """Blend colour c over existing pixel with alpha a (0..1)."""
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        buf[i] = int(buf[i] * (1 - a) + c[0] * a)
        buf[i + 1] = int(buf[i + 1] * (1 - a) + c[1] * a)
        buf[i + 2] = int(buf[i + 2] * (1 - a) + c[2] * a)


def fill_rect(x, y, w, h, c):
    x0, y0 = max(0, x), max(0, y)
    x1, y1 = min(W, x + w), min(H, y + h)
    for yy in range(y0, y1):
        base = (yy * W + x0) * 3
        for xx in range(x0, x1):
            i = base + (xx - x0) * 3
            buf[i], buf[i + 1], buf[i + 2] = c


def rect_outline(x, y, w, h, c, t=1):
    fill_rect(x, y, w, t, c)
    fill_rect(x, y + h - t, w, t, c)
    fill_rect(x, y, t, h, c)
    fill_rect(x + w - t, y, t, h, c)


def hline(x, y, w, c, t=1):
    fill_rect(x, y, w, t, c)


def fill_circle(cx, cy, r, c):
    for dy in range(-r, r + 1):
        dx = int((r * r - dy * dy) ** 0.5)
        for xx in range(cx - dx, cx + dx + 1):
            set_px(xx, cy + dy, c)


def vgrad(y0, y1, c_top, c_bot):
    span = max(1, y1 - y0)
    for yy in range(y0, y1):
        t = (yy - y0) / span
        c = tuple(int(c_top[k] + (c_bot[k] - c_top[k]) * t) for k in range(3))
        fill_rect(0, yy, W, 1, c)


# ---------------------------------------------------------------- 5x7 bitmap font
FONT = {
    'A': ("01110", "10001", "10001", "11111", "10001", "10001", "10001"),
    'B': ("11110", "10001", "10001", "11110", "10001", "10001", "11110"),
    'C': ("01110", "10001", "10000", "10000", "10000", "10001", "01110"),
    'D': ("11110", "10001", "10001", "10001", "10001", "10001", "11110"),
    'E': ("11111", "10000", "10000", "11110", "10000", "10000", "11111"),
    'F': ("11111", "10000", "10000", "11110", "10000", "10000", "10000"),
    'G': ("01110", "10001", "10000", "10111", "10001", "10001", "01111"),
    'H': ("10001", "10001", "10001", "11111", "10001", "10001", "10001"),
    'I': ("01110", "00100", "00100", "00100", "00100", "00100", "01110"),
    'J': ("00111", "00010", "00010", "00010", "00010", "10010", "01100"),
    'K': ("10001", "10010", "10100", "11000", "10100", "10010", "10001"),
    'L': ("10000", "10000", "10000", "10000", "10000", "10000", "11111"),
    'M': ("10001", "11011", "10101", "10101", "10001", "10001", "10001"),
    'N': ("10001", "11001", "10101", "10011", "10001", "10001", "10001"),
    'O': ("01110", "10001", "10001", "10001", "10001", "10001", "01110"),
    'P': ("11110", "10001", "10001", "11110", "10000", "10000", "10000"),
    'Q': ("01110", "10001", "10001", "10001", "10101", "10010", "01101"),
    'R': ("11110", "10001", "10001", "11110", "10100", "10010", "10001"),
    'S': ("01111", "10000", "10000", "01110", "00001", "00001", "11110"),
    'T': ("11111", "00100", "00100", "00100", "00100", "00100", "00100"),
    'U': ("10001", "10001", "10001", "10001", "10001", "10001", "01110"),
    'V': ("10001", "10001", "10001", "10001", "10001", "01010", "00100"),
    'W': ("10001", "10001", "10001", "10101", "10101", "11011", "10001"),
    'X': ("10001", "10001", "01010", "00100", "01010", "10001", "10001"),
    'Y': ("10001", "10001", "01010", "00100", "00100", "00100", "00100"),
    'Z': ("11111", "00001", "00010", "00100", "01000", "10000", "11111"),
    '0': ("01110", "10001", "10011", "10101", "11001", "10001", "01110"),
    '1': ("00100", "01100", "00100", "00100", "00100", "00100", "01110"),
    '2': ("01110", "10001", "00001", "00110", "01000", "10000", "11111"),
    '3': ("11111", "00010", "00100", "00010", "00001", "10001", "01110"),
    '4': ("00010", "00110", "01010", "10010", "11111", "00010", "00010"),
    '5': ("11111", "10000", "11110", "00001", "00001", "10001", "01110"),
    '6': ("00110", "01000", "10000", "11110", "10001", "10001", "01110"),
    '7': ("11111", "00001", "00010", "00100", "01000", "01000", "01000"),
    '8': ("01110", "10001", "10001", "01110", "10001", "10001", "01110"),
    '9': ("01110", "10001", "10001", "01111", "00001", "00010", "01100"),
    ' ': ("00000", "00000", "00000", "00000", "00000", "00000", "00000"),
    '.': ("00000", "00000", "00000", "00000", "00000", "01100", "01100"),
    ',': ("00000", "00000", "00000", "00000", "01100", "00100", "01000"),
    ':': ("00000", "01100", "01100", "00000", "01100", "01100", "00000"),
    ';': ("00000", "01100", "01100", "00000", "01100", "00100", "01000"),
    "'": ("00100", "00100", "01000", "00000", "00000", "00000", "00000"),
    '-': ("00000", "00000", "00000", "01110", "00000", "00000", "00000"),
    '!': ("00100", "00100", "00100", "00100", "00100", "00000", "00100"),
    '?': ("01110", "10001", "00001", "00110", "00100", "00000", "00100"),
    '(': ("00010", "00100", "01000", "01000", "01000", "00100", "00010"),
    ')': ("01000", "00100", "00010", "00010", "00010", "00100", "01000"),
    '/': ("00001", "00010", "00010", "00100", "01000", "01000", "10000"),
    '%': ("11001", "11010", "00010", "00100", "01000", "01011", "10011"),
    '&': ("01100", "10010", "10100", "01000", "10101", "10010", "01101"),
    '"': ("01010", "01010", "00000", "00000", "00000", "00000", "00000"),
    '+': ("00000", "00100", "00100", "01110", "00100", "00100", "00000"),
    '=': ("00000", "00000", "11111", "00000", "11111", "00000", "00000"),
    '_': ("00000", "00000", "00000", "00000", "00000", "00000", "11111"),
    '*': ("00000", "00100", "10101", "01110", "10101", "00100", "00000"),
    '#': ("01010", "01010", "11111", "01010", "11111", "01010", "01010"),
    '|': ("00100", "00100", "00100", "00100", "00100", "00100", "00100"),
    '<': ("00010", "00100", "01000", "10000", "01000", "00100", "00010"),
    '>': ("01000", "00100", "00010", "00001", "00010", "00100", "01000"),
    '@': ("01110", "10001", "10111", "10101", "10110", "10000", "01110"),
    '$': ("00100", "01111", "10100", "01110", "00101", "11110", "00100"),
}


def char_advance(scale):
    return 6 * scale


def text_width(s, scale):
    return len(s) * char_advance(scale) - scale


def draw_char(x, y, ch, scale, c):
    # The bitmap font only defines capitals: render lowercase as capitals
    # (newspaper-style all-caps body copy) instead of falling back to '?'.
    g = FONT.get(ch)
    if g is None:
        g = FONT.get(ch.upper(), FONT['?'])
    for row in range(7):
        bits = g[row]
        for col in range(5):
            if bits[col] == '1':
                fill_rect(x + col * scale, y + row * scale, scale, scale, c)


def draw_text(x, y, s, scale, c):
    cx = x
    for ch in s:
        draw_char(cx, y, ch, scale, c)
        cx += char_advance(scale)
    return cx


def draw_text_centered(cx, y, s, scale, c):
    draw_text(cx - text_width(s, scale) // 2, y, s, scale, c)


def wrap_text(s, scale, max_w):
    words = s.split(' ')
    lines, cur = [], ''
    for w_ in words:
        trial = (cur + ' ' + w_).strip()
        if text_width(trial, scale) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def draw_block(x, y, lines, scale, c, leading=None):
    if leading is None:
        leading = 9 * scale
    for ln in lines:
        draw_text(x, y, ln, scale, c)
        y += leading
    return y


# ---------------------------------------------------------------- PNG encoder
def png_bytes():
    raw = bytearray()
    for yy in range(H):
        raw.append(0)
        raw.extend(buf[yy * W * 3:(yy + 1) * W * 3])
    comp = zlib.compress(bytes(raw), 9)

    def chunk(tag, data):
        out = struct.pack('>I', len(data)) + tag + data
        out += struct.pack('>I', zlib.crc32(tag + data) & 0xFFFFFFFF)
        return out

    ihdr = struct.pack('>IIBBBBB', W, H, 8, 2, 0, 0, 0)
    return (b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', ihdr)
            + chunk(b'IDAT', comp) + chunk(b'IEND', b''))


# ---------------------------------------------------------------- scene
def draw_starfield(rng, x0, y0, x1, y1):
    # Milky Way band: diagonal sweep, dense dots with gaussian falloff.
    for _ in range(5200):
        t = rng.random()
        bx = x0 + t * (x1 - x0)
        by = y0 + t * (y1 - y0) * 0.55
        off = rng.gauss(0, 52)
        px, py = int(bx + off * 0.45), int(by + off)
        if not (x0 <= px < x1 and y0 <= py < y1):
            continue
        a = max(0.0, 1.0 - abs(off) / 150.0)
        b = rng.random()
        col = STAR_W if b > 0.75 else STAR_B
        blend_px(px, py, col, 0.25 + 0.55 * a * b)
        if b > 0.92:
            blend_px(px + 1, py, col, 0.3 * a)
            blend_px(px, py + 1, col, 0.3 * a)
    # Scattered stars.
    for _ in range(900):
        px = rng.randint(x0, x1 - 1)
        py = rng.randint(y0, y1 - 1)
        b = rng.random()
        if b > 0.97:
            fill_circle(px, py, 2, STAR_W)
        elif b > 0.85:
            set_px(px, py, STAR_W)
            set_px(px + 1, py, STAR_B)
        else:
            blend_px(px, py, STAR_B, 0.35 + 0.5 * b)
    # A few bright stars with cross glow.
    for _ in range(10):
        px = rng.randint(x0 + 30, x1 - 30)
        py = rng.randint(y0 + 30, y1 - 30)
        L = rng.randint(7, 13)
        for d in range(-L, L + 1):
            blend_px(px + d, py, WHITE, 0.85 - abs(d) / L * 0.7)
            blend_px(px, py + d, WHITE, 0.85 - abs(d) / L * 0.7)
        fill_circle(px, py, 2, WHITE)


def draw_chip(x, y, w, h, label, sub):
    fill_rect(x, y, w, h, CHIP_BG)
    rect_outline(x, y, w, h, CHIP_BD, 2)
    draw_text_centered(x + w // 2, y + 8, label, 3, GOLD_LT)
    draw_text_centered(x + w // 2, y + 8 + 27, sub, 2, WHITE)


def draw_panel(x, y, w, h, accent, kicker, headline, body):
    fill_rect(x, y, w, h, PANEL)
    rect_outline(x, y, w, h, (216, 210, 192), 1)
    fill_rect(x, y, w, 7, accent)
    px = x + 20
    draw_text(px, y + 24, kicker, 2, accent)
    hline(px, y + 46, w - 40, (216, 210, 192), 1)
    hl = wrap_text(headline, 3, w - 40)
    yy = draw_block(px, y + 60, hl, 3, INK, leading=28)
    draw_block(px, yy + 10, wrap_text(body, 2, w - 40), 2, (52, 52, 60),
               leading=18)


def main():
    rng = random.Random(20261206)

    # --- backdrop: paper lower section, dark hero upper section
    fill_rect(0, 0, W, H, PAPER)
    vgrad(0, 560, NAVY, NAVY3)
    # Darken the very top for the masthead.
    fill_rect(0, 0, W, 96, NAVY)

    # --- masthead
    draw_text(28, 22, "THE WORLD IN ONE DAY", 5, WHITE)
    draw_text(28, 66, "SUNDAY 6 DECEMBER 2026", 2, GOLD_LT)
    hline(28, 92, 120, GOLD, 4)
    draw_text(W - 28 - text_width("ONE DAY. EVERY STORY.", 2), 66,
              "ONE DAY. EVERY STORY.", 2, (170, 185, 215))

    # --- hero: starfield
    draw_starfield(rng, 0, 100, W, 556)
    # Soft dark scrim behind the headline so it stays legible.
    for yy in range(128, 300):
        a = 0.42 if 150 <= yy < 285 else 0.18
        for xx in range(0, W):
            blend_px(xx, yy, NAVY, a)

    draw_text(28, 128, "SPACE  |  ESA", 2, GOLD_LT)
    draw_text(28, 158, "GAIA MAPS TWO", 6, WHITE)
    draw_text(28, 158 + 48, "BILLION STARS", 6, GOLD_LT)
    sub1 = wrap_text(
        "ESA releases half of Gaia's 11-year survey - the most extensive "
        "map of the Milky Way ever made.", 2, 940)
    draw_block(28, 268, sub1, 2, (225, 232, 248), leading=20)
    sub2 = wrap_text(
        "The data points to thousands of possible new exoplanets and the "
        "largest set of dormant black holes yet found.", 2, 940)
    draw_block(28, 268 + len(sub1) * 20 + 6, sub2, 2, (200, 210, 232),
               leading=20)

    # --- stat chips
    cy, ch, cw, gap = 452, 74, 312, 20
    x = 28
    draw_chip(x, cy, cw, ch, "2 BILLION STARS", "MAPPED BY GAIA")
    x += cw + gap
    draw_chip(x, cy, cw, ch, "11 YEARS OF SKY", "HALF THE SURVEY OUT")
    x += cw + gap
    draw_chip(x, cy, cw, ch, "NEW WORLDS", "THOUSANDS OF EXOPLANETS")

    # Gold divider between hero and paper section.
    hline(0, 556, W, GOLD, 4)

    # --- three story panels
    py, ph, pw = 580, 288, 320
    draw_panel(16, py, pw, ph, RED, "UNITED STATES",
               "FIRST U.S. MILITARY EXECUTION IN 65 YEARS",
               "Ex-Army psychiatrist Nidal Hasan, convicted over the "
               "2009 Fort Hood shooting, was executed by firing squad in "
               "Texas.")
    draw_panel(352, py, pw, ph, BLUE, "POLITICS",
               "SCHUMER TO RETIRE IN 2028",
               "Senator Chuck Schumer, Democrat of New York, will not seek "
               "another term in 2028, ending a congressional career of "
               "nearly 50 years.")
    draw_panel(688, py, pw, ph, GREEN, "SPORT",
               "HADJAR'S MAIDEN POLE",
               "22-year-old Isack Hadjar takes his first Formula 1 pole at "
               "the Abu Dhabi season finale, beating Red Bull team-mate "
               "Max Verstappen.")

    # --- briefs strip
    fill_rect(0, 880, W, 76, NAVY2)
    hline(0, 880, W, GOLD, 3)
    draw_text(28, 892, "IN BRIEF", 2, GOLD_LT)
    briefs = [
        "Pakistan: 8 hostages killed in attack on Reko Diq mining project",
        "Strait of Hormuz: five tankers on fire, Iran says",
        "Gambia: polls close as Barrow seeks a third term",
        "Chelsea beat 10-man Liverpool 3-0",
    ]
    by = 892
    for b in briefs:
        draw_text(150, by, b, 2, WHITE)
        by += 16

    # --- footer
    draw_text_centered(W // 2, 978, "Sources: public news reports, 6 Dec 2026",
                       2, MUTED)

    os.makedirs('/output', exist_ok=True)
    with open('/output/entry.png', 'wb') as f:
        f.write(png_bytes())


if __name__ == '__main__':
    main()
