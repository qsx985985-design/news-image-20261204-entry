#!/usr/bin/env python3
"""Draw the front-page image for Friday 4 December 2026.

Renders a newspaper front page (1024x1024 PNG) with six real stories
from the day, using only Pillow locally. The entry program (main.py)
ships the finished PNG; this script is the tool that drew it.

Stories were checked against at least two independent sources each:
AP, Reuters, BBC, The Hindu BusinessLine, EnergyNow, SCMP.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (26, 26, 26)
NAVY = (31, 58, 95)
NAVY_DARK = (22, 42, 70)
RED = (163, 30, 34)
GOLD = (198, 158, 74)
GREY = (96, 96, 96)
RULE = (180, 172, 155)
TEAL = (18, 96, 96)
GREEN = (46, 110, 58)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap_lines(draw, text, fnt, max_w):
    """Greedy word wrap; returns lines that fit max_w."""
    out = []
    for para in text.split("\n"):
        cur = ""
        for word in para.split():
            trial = f"{cur} {word}".strip()
            if draw.textlength(trial, font=fnt) <= max_w:
                cur = trial
            else:
                if cur:
                    out.append(cur)
                cur = word
        if cur:
            out.append(cur)
    return out


def text_block(draw, x, y, text, fnt, max_w, fill, spacing=5):
    for line in wrap_lines(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += fnt.size + spacing
    return y


def frame(draw, x, y, w, h):
    draw.rounded_rectangle([x, y, x + w, y + h], radius=10,
                           fill=(255, 255, 255), outline=RULE, width=2)


# ---- small illustrations, one per story (all plain Pillow shapes) ----

def icon_chip(draw, x, y, w, h):
    """A computer chip on a navy field."""
    draw.rounded_rectangle([x, y, x + w, y + h], radius=8, fill=NAVY_DARK)
    cx, cy = x + w // 2, y + h // 2
    # pins
    for i in range(5):
        px = x + 18 + i * ((w - 36) // 4)
        draw.rectangle([px, y + 8, px + 8, y + 22], fill=GOLD)
        draw.rectangle([px, y + h - 22, px + 8, y + h - 8], fill=GOLD)
        py = y + 18 + i * ((h - 36) // 4)
        draw.rectangle([x + 8, py, x + 22, py + 8], fill=GOLD)
        draw.rectangle([x + w - 22, py, x + w - 8, py + 8], fill=GOLD)
    # chip body
    draw.rounded_rectangle([cx - 52, cy - 40, cx + 52, cy + 40], radius=8,
                           fill=(52, 84, 138), outline=GOLD, width=3)
    draw.rounded_rectangle([cx - 30, cy - 20, cx + 30, cy + 20], radius=4,
                           fill=(16, 30, 52))
    f = font(SANS_B, 26)
    draw.text((cx - 14, cy - 14), "AI", font=f, fill=(240, 200, 110))


def icon_ballot(draw, x, y, w, h):
    """A ballot box with a paper going in."""
    draw.rounded_rectangle([x, y, x + w, y + h], radius=8, fill=(235, 228, 210))
    cx = x + w // 2
    # ballot paper
    draw.polygon([(cx - 34, y + 18), (cx + 34, y + 18),
                  (cx + 34, y + 62), (cx - 34, y + 62)], fill=(255, 255, 255),
                 outline=INK)
    draw.line([(cx - 24, y + 34), (cx + 24, y + 34)], fill=INK, width=3)
    draw.line([(cx - 24, y + 46), (cx + 10, y + 46)], fill=INK, width=3)
    # check mark
    draw.line([(cx - 2, y + 66), (cx + 6, y + 76)], fill=GREEN, width=5)
    draw.line([(cx + 6, y + 76), (cx + 26, y + 52)], fill=GREEN, width=5)
    # box
    draw.rectangle([cx - 78, y + 78, cx + 78, y + h - 12], fill=RED)
    draw.rectangle([cx - 78, y + 78, cx + 78, y + 92], fill=(140, 22, 26))
    draw.rectangle([cx - 18, y + 84, cx + 18, y + 90], fill=(30, 30, 30))
    f = font(SANS_B, 22)
    draw.text((cx - 52, y + h - 46), "VOTE", font=f, fill=(255, 255, 255))


def icon_ship(draw, x, y, w, h):
    """A warship on the sea at dusk."""
    draw.rounded_rectangle([x, y, x + w, y + h], radius=8, fill=(58, 74, 110))
    draw.ellipse([x + w - 64, y + 12, x + w - 24, y + 52],
                 fill=(232, 190, 110))
    cx = x + w // 2
    base = y + h - 52
    # hull
    draw.polygon([(cx - 105, base), (cx + 105, base),
                  (cx + 82, base + 30), (cx - 82, base + 30)],
                 fill=(24, 24, 24))
    # superstructure
    draw.rectangle([cx - 52, base - 42, cx + 30, base], fill=(40, 40, 40))
    draw.rectangle([cx - 20, base - 66, cx + 8, base - 42], fill=(40, 40, 40))
    # mast and flag
    draw.line([(cx - 6, base - 96), (cx - 6, base - 66)], fill=(230, 230, 230),
              width=4)
    draw.polygon([(cx - 6, base - 96), (cx + 34, base - 88),
                  (cx - 6, base - 80)], fill=RED)
    # waves
    for wy, ww in [(y + h - 22, 26), (y + h - 12, 20)]:
        for wx in range(x + 8, x + w - 8, 44):
            draw.arc([wx, wy - 8, wx + ww, wy + 8], 180, 360,
                     fill=(200, 215, 235), width=3)


def icon_parliament(draw, x, y, w, h):
    """A parliament building: dome, columns, steps."""
    draw.rounded_rectangle([x, y, x + w, y + h], radius=8, fill=(238, 232, 214))
    cx = x + w // 2
    base = y + h - 18
    # steps
    for i, sw in enumerate([230, 210, 190]):
        draw.rectangle([cx - sw // 2, base - 10 - i * 10,
                        cx + sw // 2, base - i * 10], fill=(150, 140, 120))
    # columns
    for i in range(5):
        colx = x + 52 + i * 46
        draw.rectangle([colx, y + 62, colx + 14, base - 30], fill=NAVY)
    # entablature
    draw.rectangle([x + 38, y + 46, x + w - 38, y + 62], fill=NAVY)
    # dome
    draw.pieslice([cx - 48, y + 2, cx + 48, y + 92], 180, 360, fill=NAVY)
    draw.rectangle([cx - 48, y + 46, cx + 48, y + 52], fill=NAVY)
    draw.line([(cx, y - 2), (cx, y + 8)], fill=GOLD, width=4)
    draw.ellipse([cx - 5, y - 6, cx + 5, y + 4], fill=GOLD)


def icon_thermometer(draw, x, y, w, h):
    """A thermometer in the heat, with a sun."""
    draw.rounded_rectangle([x, y, x + w, y + h], radius=8, fill=(232, 240, 238))
    # sun
    sx, sy = x + 52, y + 40
    draw.ellipse([sx - 22, sy - 22, sx + 22, sy + 22], fill=(240, 180, 60))
    for dx, dy in [(0, -1), (0, 1), (-1, 0), (1, 0),
                   (-0.7, -0.7), (0.7, -0.7), (-0.7, 0.7), (0.7, 0.7)]:
        draw.line([(sx + dx * 28, sy + dy * 28),
                   (sx + dx * 40, sy + dy * 40)], fill=(240, 180, 60), width=4)
    # thermometer
    tx = x + w - 90
    draw.rounded_rectangle([tx - 16, y + 18, tx + 16, y + h - 44], radius=15,
                           fill=(255, 255, 255), outline=INK, width=3)
    draw.ellipse([tx - 28, y + h - 62, tx + 28, y + h - 6],
                 fill=(255, 255, 255), outline=INK, width=3)
    draw.rectangle([tx - 8, y + 46, tx + 8, y + h - 34], fill=RED)
    draw.ellipse([tx - 18, y + h - 52, tx + 18, y + h - 16], fill=RED)
    # ticks
    for i, ty in enumerate([y + 34, y + 58, y + 82, y + 106]):
        draw.line([(tx + 16, ty), (tx + 30, ty)], fill=INK, width=3)
    f = font(SANS_B, 24)
    draw.text((x + 24, y + h - 52), "2030", font=f, fill=TEAL)
    draw.line([(x + 24, y + h - 24), (x + 108, y + h - 24)], fill=TEAL, width=4)


def icon_dome(draw, x, y, w, h):
    """A capitol dome above a clock at deadline."""
    draw.rounded_rectangle([x, y, x + w, y + h], radius=8, fill=(226, 232, 240))
    cx = x + w // 2
    base = y + h - 16
    # dome
    draw.pieslice([cx - 58, y + 14, cx + 58, y + 104], 180, 360, fill=NAVY)
    draw.rectangle([cx - 58, y + 58, cx + 58, y + 66], fill=NAVY)
    draw.line([(cx, y + 2), (cx, y + 16)], fill=NAVY, width=4)
    # drum and columns
    draw.rectangle([cx - 66, y + 66, cx + 66, base], fill=(250, 250, 250),
                   outline=NAVY, width=2)
    for i in range(4):
        colx = cx - 52 + i * 32
        draw.rectangle([colx, y + 76, colx + 10, base - 6], fill=NAVY)
    # clock
    draw.ellipse([cx - 20, y + h - 52, cx + 20, y + h - 12],
                 fill=(255, 255, 255), outline=RED, width=3)
    draw.line([(cx, y + h - 32), (cx, y + h - 46)], fill=RED, width=3)
    draw.line([(cx, y + h - 32), (cx + 10, y + h - 28)], fill=RED, width=3)


STORIES = [
    ("WASHINGTON", "Nvidia chief: our chips are being smuggled to China",
     "Jensen Huang tells the US Senate he believes computers with "
     "Nvidia chips are reaching China.", icon_chip),
    ("ADDIS ABABA", "Ethiopia votes Abiy to the presidency",
     "Parliament backs constitutional changes; Abiy to be sworn in "
     "as president on 9 April 2027.", icon_ballot),
    ("SAUDI ARABIA", "Syria's navy chief killed; Houthis blamed",
     "Four Syrian officers die at a Saudi naval base; officials say "
     "a Houthi strike killed them.", icon_ship),
    ("NEW DELHI", "India passes women's quota and a bigger parliament",
     "Rajya Sabha votes 177-65; a third of seats reserved for women "
     "from 2029, Lok Sabha to grow to 850.", icon_parliament),
    ("OTTAWA", "Canada drops its 2030 climate target",
     "Carney admits emissions will fall only about 25% by 2030; the "
     "major-projects bill passes the House.", icon_thermometer),
    ("U.S. SENATE", "Senate nears deal to avert a shutdown",
     "Funding runs out on 11 December; a deal may also curb "
     "Trump's war in Iran.", icon_dome),
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)
    mx = 28  # margin

    # ---- masthead ----
    title = "THE WORLD IN ONE DAY"
    tf = font(SERIF_B, 62)
    tw = draw.textlength(title, font=tf)
    draw.text(((W - tw) / 2, 26), title, font=tf, fill=INK)
    draw.line([(mx, 104), (W - mx, 104)], fill=INK, width=3)
    date = "FRIDAY 4 DECEMBER 2026"
    df = font(SANS_B, 36)
    dw = draw.textlength(date, font=df)
    draw.text(((W - dw) / 2, 116), date, font=df, fill=RED)
    draw.line([(mx, 164), (W - mx, 164)], fill=INK, width=2)

    # ---- story grid: 3 columns x 2 rows ----
    gap = 16
    pw = (W - 2 * mx - 2 * gap) // 3
    ph = 392
    top = 182
    for idx, (kicker, head, deck, icon) in enumerate(STORIES):
        col, row = idx % 3, idx // 3
        x = mx + col * (pw + gap)
        y = top + row * (ph + gap)
        frame(draw, x, y, pw, ph)
        ix, iy, iw, ih = x + 12, y + 12, pw - 24, 148
        icon(draw, ix, iy, iw, ih)
        ky = y + 172
        kf = font(SANS_B, 21)
        draw.text((x + 14, ky), kicker, font=kf, fill=RED)
        hy = ky + 30
        hy = text_block(draw, x + 14, hy, head, font(SANS_B, 25),
                        pw - 28, INK, spacing=4)
        text_block(draw, x + 14, hy + 6, deck, font(SANS, 19),
                   pw - 28, (60, 60, 60), spacing=4)

    # ---- footer ----
    fy = top + 2 * ph + gap + 6
    draw.line([(mx, fy), (W - mx, fy)], fill=RULE, width=2)
    ff = font(SANS, 15)
    foot = ("Sources: AP, Reuters, BBC, The Hindu BusinessLine, EnergyNow, "
            "SCMP  |  Six stories of Friday 4 December 2026")
    fw = draw.textlength(foot, font=ff)
    draw.text(((W - fw) / 2, fy + 8), foot, font=ff, fill=GREY)

    img.save("entry.png", optimize=True)


if __name__ == "__main__":
    main()
