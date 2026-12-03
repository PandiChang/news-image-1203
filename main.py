#!/usr/bin/env python3
"""Draw a one-page newspaper front page summing up the world news of
Thursday 3 December 2026, and write it to /output/entry.png.

Pure Pillow, no network, fully deterministic: same code + same bundled
fonts -> same bytes on every run. If Pillow is somehow unavailable, the
program falls back to copying the bundled assets/entry.png, which is the
exact image this program produces.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1024, 1024

PAPER = (247, 243, 232)
INK = (26, 26, 26)
RED = (168, 36, 24)
GRAY = (92, 88, 80)
LIGHT = (233, 227, 211)
WHITE = (252, 250, 244)


def load_font(name, size):
    from PIL import ImageFont

    return ImageFont.truetype(os.path.join(HERE, "fonts", name), size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for wd in words:
        trial = wd if not cur else cur + " " + wd
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    return lines


def centered(draw, cx, y, text, fnt, fill):
    w = draw.textlength(text, font=fnt)
    draw.text((cx - w / 2, y), text, font=fnt, fill=fill)


def draw_page():
    from PIL import Image, ImageDraw

    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    serif_b = lambda s: load_font("LiberationSerif-Bold.ttf", s)
    serif = lambda s: load_font("LiberationSerif-Regular.ttf", s)
    serif_i = lambda s: load_font("LiberationSerif-Italic.ttf", s)
    sans_b = lambda s: load_font("LiberationSans-Bold.ttf", s)
    sans = lambda s: load_font("LiberationSans-Regular.ttf", s)

    M = 46  # page margin
    right = W - M

    # ---- masthead ------------------------------------------------------
    d.line([(M, 28), (right, 28)], fill=INK, width=3)
    d.line([(M, 36), (right, 36)], fill=INK, width=1)
    centered(d, W / 2, 46, "THE DAILY SUM", serif_b(88), INK)
    centered(
        d,
        W / 2,
        148,
        "T H E   W O R L D ' S   N E W S   O F   O N E   D A Y ,   O N   O N E   P A G E",
        sans(18),
        GRAY,
    )
    d.rectangle([M, 180, right, 230], fill=INK)
    centered(d, W / 2, 189, "THURSDAY, 3 DECEMBER 2026", sans_b(32), WHITE)
    d.line([(M, 242), (right, 242)], fill=INK, width=3)

    # ---- lead story: Warren Buffett ------------------------------------
    y = 258
    d.text((M, y), "FINANCE  ·  THE END OF AN ERA", font=sans_b(20), fill=RED)
    y += 32
    d.text((M, y), "Warren Buffett", font=serif_b(68), fill=INK)
    y += 76
    d.text((M, y), "dies at 96", font=serif_b(68), fill=INK)
    y += 86
    lead_top = y
    lead = (
        "The 'Oracle of Omaha' turned Berkshire Hathaway into a "
        "$1.2 trillion empire. Tributes pour in from world leaders "
        "and investors."
    )
    for ln in wrap(d, lead, serif(25), 640):
        d.text((M, y), ln, font=serif(25), fill=INK)
        y += 33
    # rising-line chart icon aligned with the lead summary block
    bx0, by0, bx1, by1 = 736, lead_top + 2, 972, lead_top + 84
    d.line([(bx0, by0), (bx0, by1)], fill=GRAY, width=2)
    d.line([(bx0, by1), (bx1, by1)], fill=GRAY, width=2)
    rel = [(0, 62), (46, 50), (94, 56), (140, 32), (186, 15), (232, 3)]
    pts = [(bx0 + 2 + dx, by0 + dy) for dx, dy in rel]
    d.line(pts, fill=RED, width=5, joint="curve")
    d.ellipse([pts[-1][0] - 7, pts[-1][1] - 7, pts[-1][0] + 7, pts[-1][1] + 7], fill=RED)
    d.text((bx0 + 2, by1 + 8), "1930 – 2026", font=sans_b(18), fill=GRAY)
    y = lead_top + 110
    d.line([(M, y), (right, y)], fill=INK, width=2)
    y += 16

    # ---- four stories in a 2x2 grid -------------------------------------
    col_w = (right - M - 28) // 2
    row_h = 170
    stories = [
        (
            "BEIJING",
            "Xi and Kim agree\nto tighten ties",
            "Kim Jong Un's first state visit to China in 15 years; "
            "Xi pledges 'steadfast support'.",
        ),
        (
            "WASHINGTON",
            "Senate passes\nEpstein files bill",
            "States and victims could sue over the Epstein files; "
            "the bill now goes to Trump to sign.",
        ),
        (
            "NEW DELHI",
            "India votes a\nbigger Parliament",
            "Bills expand the Lok Sabha to 850 seats and reserve 33% "
            "for women \u2014 a first for India.",
        ),
        (
            "WORD OF THE YEAR",
            "'Slopaganda' is\nOxford's 2026 pick",
            "Oxford's word of the year names the flood of low-quality, "
            "AI-made propaganda online.",
        ),
    ]
    grid_top = y
    for i, (kicker, head, body) in enumerate(stories):
        x0 = M + (i % 2) * (col_w + 28)
        y0 = grid_top + (i // 2) * row_h
        if i % 2 == 1:
            d.line([(x0 - 14, y0 + 2), (x0 - 14, y0 + row_h - 18)], fill=GRAY, width=1)
        if i >= 2:
            d.line([(M, y0 - 9), (right, y0 - 9)], fill=GRAY, width=1)
        d.text((x0, y0), kicker, font=sans_b(18), fill=RED)
        hy = y0 + 26
        for hl in head.split("\n"):
            d.text((x0, hy), hl, font=serif_b(31), fill=INK)
            hy += 38
        by = hy + 3
        for ln in wrap(d, body, sans(19), col_w - 4):
            d.text((x0, by), ln, font=sans(19), fill=INK)
            by += 24
    y = grid_top + 2 * row_h + 4

    # ---- also-today ticker ----------------------------------------------
    d.rectangle([M, y, right, y + 70], fill=LIGHT)
    d.text((M + 16, y + 10), "ALSO TODAY", font=sans_b(18), fill=RED)
    ticker = (
        "Storms flood Southern California  ·  "
        "Trump authorizes US military aid to Syria  ·  "
        "UN: evidence of war crimes in Lebanon fighting  ·  "
        "Haiti opens a hospital defying the gangs"
    )
    ty = y + 31
    for ln in wrap(d, ticker, sans(18), right - M - 32):
        d.text((M + 16, ty), ln, font=sans(18), fill=INK)
        ty += 21
    y += 70 + 8

    # ---- footer ----------------------------------------------------------
    centered(
        d,
        W / 2,
        y,
        "Front page of Thursday 3 December 2026 · Reporting by AP, AFP, Reuters, Berkshire Hathaway and Oxford University Press",
        serif_i(15),
        GRAY,
    )
    return img


def main():
    out_dir = "/output" if os.path.isdir("/output") else os.path.join(HERE, "output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.png")
    try:
        img = draw_page()
        img.save(out_path, format="PNG", optimize=False)
    except ImportError:
        fallback = os.path.join(HERE, "assets", "entry.png")
        shutil.copyfile(fallback, out_path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
