#!/usr/bin/env python3
"""The World in One Page — Friday 27 November 2026.

Fresh build for make.fun news-image-20261127. Draws the day's world
news as one newspaper front page (1024x1024 PNG) with PIL + DejaVu
fonts. Every picture is a flat procedural pictogram drawn here; all
text is composited crisply by PIL. No network, no randomness, no
clock: every run writes the same bytes.

Run: python3 build_page.py [out.png]
"""
import os
import sys
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
M = 28

PAPER = (251, 247, 238)
INK = (22, 21, 19)
NAVY = (16, 36, 62)
RED = (180, 35, 24)
GOLD = (201, 162, 39)
SKY = (220, 231, 242)
SEA = (127, 179, 213)
DEEPSEA = (46, 95, 122)
GREY = (107, 102, 94)
GREEN = (46, 125, 50)
ORANGE = (224, 120, 48)
YELLOW = (242, 194, 48)
WHITE = (255, 255, 255)
CREAM = (245, 238, 218)
DARKGREY = (58, 55, 51)
LIGHTGREY = (143, 138, 130)
DARKRED = (140, 20, 16)
NIGHT = (24, 32, 54)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words = text.split(" ")
    lines, cur = [], ""
    for w in words:
        trial = w if not cur else cur + " " + w
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_lines(draw, x, y, fnt, leading, color, lines, max_lines=None):
    if max_lines is not None and len(lines) > max_lines:
        raise ValueError("text overflow: %r (%d lines > %d)"
                         % (lines, len(lines), max_lines))
    yy = y
    for ln in lines:
        draw.text((x, yy), ln, font=fnt, fill=color)
        yy += fnt.size + leading
    return yy


def centered(draw, cx, y, fnt, color, text):
    draw.text((cx, y), text, font=fnt, fill=color, anchor="ma")


# ---------------------------------------------------------------- pictograms
def pic_lead(d, x, y, w, h):
    # Night sky over the Gulf: tanker burning, missile trails, refinery.
    d.rectangle([x, y, x + w, y + h], fill=NIGHT)
    for sx, sy in [(28, 14), (90, 26), (180, 10), (250, 30), (300, 16)]:
        d.ellipse([x + sx, y + sy, x + sx + 3, y + sy + 3], fill=WHITE)
    # Missile trails arcing down to the ship.
    d.line([x + 40, y + 8, x + 150, y + 118], fill=YELLOW, width=2)
    d.line([x + 300, y + 6, x + 210, y + 112], fill=ORANGE, width=2)
    d.ellipse([x + 146, y + 114, x + 154, y + 122], fill=YELLOW)
    d.ellipse([x + 206, y + 108, x + 214, y + 116], fill=ORANGE)
    # Refinery silhouette on the right shore.
    d.rectangle([x + 258, y + 88, x + 266, y + 138], fill=INK)
    d.rectangle([x + 272, y + 100, x + 282, y + 138], fill=INK)
    d.ellipse([x + 258, y + 78, x + 268, y + 88], fill=ORANGE)
    # Sea.
    d.rectangle([x, y + 138, x + w, y + h], fill=DEEPSEA)
    d.line([x, y + 138, x + w, y + 138], fill=SKY, width=2)
    # Tanker hull + containers.
    d.polygon([(x + 30, y + 148), (x + 230, y + 148), (x + 214, y + 172),
               (x + 46, y + 172)], fill=DARKGREY)
    for cx in (x + 60, x + 96, x + 132, x + 168):
        d.rectangle([cx, y + 128, cx + 30, y + 148], fill=RED if cx % 72 == 60 else NAVY)
    d.rectangle([x + 206, y + 122, x + 226, y + 148], fill=WHITE)
    # Flames on the tanker.
    d.polygon([(x + 96, y + 128), (x + 110, y + 96), (x + 122, y + 128)],
              fill=ORANGE)
    d.polygon([(x + 118, y + 128), (x + 130, y + 102), (x + 142, y + 128)],
              fill=YELLOW)
    d.polygon([(x + 138, y + 128), (x + 148, y + 108), (x + 158, y + 128)],
              fill=ORANGE)


def pic_eu(d, x, y, w, h):
    # Empty summit chairs behind a table; gold banner: no deal yet.
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    for cx in (x + 90, x + 233, x + 376):
        d.rectangle([cx - 26, y + 4, cx + 26, y + 26], fill=NAVY)
        d.rectangle([cx - 30, y + 26, cx + 30, y + 34], fill=NAVY)
        d.line([cx - 24, y + 34, cx - 24, y + 46], fill=INK, width=3)
        d.line([cx + 24, y + 34, cx + 24, y + 46], fill=INK, width=3)
    d.rectangle([x + 14, y + 46, x + w - 14, y + 54], fill=DARKGREY)
    d.rectangle([x, y + h - 16, x + w, y + h], fill=RED)
    centered(d, x + w // 2, y + h - 15, font(SANS_B, 12), WHITE,
             "EURO 45BN — NO DECISION")


def pic_drones(d, x, y, w, h):
    # Night sky, searchlights, drone silhouettes, blast glow.
    d.rectangle([x, y, x + w, y + h], fill=NIGHT)
    for sx, sy in [(40, 10), (150, 18), (300, 8), (420, 16)]:
        d.ellipse([x + sx, y + sy, x + sx + 3, y + sy + 3], fill=WHITE)
    d.polygon([(x + 60, y + h), (x + 110, y + 6), (x + 130, y + 6),
               (x + 110, y + h)], fill=(70, 90, 130))
    d.polygon([(x + 380, y + h), (x + 340, y + 6), (x + 356, y + 6),
               (x + 420, y + h)], fill=(70, 90, 130))
    for dx, dy in [(120, 22), (240, 12), (350, 26)]:
        d.ellipse([x + dx - 5, y + dy - 3, x + dx + 5, y + dy + 3],
                  fill=INK)
        d.line([x + dx - 12, y + dy, x + dx + 12, y + dy], fill=GREY,
               width=2)
        d.line([x + dx, y + dy - 5, x + dx, y + dy + 5], fill=GREY,
               width=2)
    d.ellipse([x + 200, y + h - 26, x + 280, y + h + 6], fill=ORANGE)
    d.ellipse([x + 220, y + h - 16, x + 260, y + h + 2], fill=YELLOW)


def pic_gaza(d, x, y, w, h):
    # Damaged apartment block, smoke, rubble.
    d.rectangle([x, y, x + w, y + h], fill=(232, 222, 200))
    d.rectangle([x + 40, y + 12, x + 150, y + h - 6], fill=DARKGREY)
    d.polygon([(x + 150, y + 12), (x + 180, y + 4), (x + 200, y + 14),
               (x + 200, y + h - 6), (x + 150, y + h - 6)], fill=LIGHTGREY)
    for f in range(2):
        for c in range(3):
            d.rectangle([x + 50 + c * 32, y + 20 + f * 16,
                         x + 62 + c * 32, y + 30 + f * 16], fill=YELLOW)
    d.ellipse([x + 220, y + 6, x + 250, y + 26], fill=GREY)
    d.ellipse([x + 244, y + 16, x + 268, y + 34], fill=GREY)
    d.polygon([(x + 180, y + h - 6), (x + 230, y + h - 22),
               (x + 290, y + h - 6)], fill=GREY)


def pic_ebola(d, x, y, w, h):
    # Spiked virus ball + medical cross.
    d.rectangle([x, y, x + w, y + h], fill=(246, 226, 222))
    cx, cy, r = x + w // 2 - 30, y + h // 2, 20
    for ang in range(0, 360, 30):
        import math
        ax = cx + int(26 * math.cos(math.radians(ang)))
        ay = cy + int(26 * math.sin(math.radians(ang)))
        d.line([cx, cy, ax, ay], fill=DARKRED, width=3)
        d.ellipse([ax - 3, ay - 3, ax + 3, ay + 3], fill=DARKRED)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=RED)
    d.rectangle([x + w - 52, y + 8, x + w - 40, y + 32], fill=GREEN)
    d.rectangle([x + w - 58, y + 14, x + w - 34, y + 26], fill=GREEN)


def pic_nz(d, x, y, w, h):
    # Parliament dome + hung scales reading 65 — 65.
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    d.rectangle([x + 20, y + 26, x + 120, y + h - 4], fill=NAVY)
    d.pieslice([x + 20, y + 2, x + 120, y + 34], 180, 360, fill=NAVY)
    for c in range(4):
        d.rectangle([x + 30 + c * 22, y + 36, x + 40 + c * 22, y + h - 10],
                    fill=WHITE)
    cx = x + w - 80
    d.line([cx, y + 6, cx, y + h - 8], fill=GOLD, width=3)
    d.line([cx - 46, y + 12, cx + 46, y + 12], fill=GOLD, width=3)
    for s in (-1, 1):
        px = cx + s * 46
        d.line([px, y + 12, px - 12, y + 26], fill=GOLD, width=2)
        d.line([px, y + 12, px + 12, y + 26], fill=GOLD, width=2)
        d.polygon([(px - 15, y + 26), (px + 15, y + 26), (px, y + 36)],
                  fill=GOLD)
    bf = font(SANS_B, 13)
    centered(d, cx - 46, y + h - 16, bf, INK, "65")
    centered(d, cx + 46, y + h - 16, bf, INK, "65")


def pic_kenya(d, x, y, w, h):
    # Courthouse columns + gavel.
    d.rectangle([x, y, x + w, y + h], fill=(232, 228, 214))
    d.polygon([(x + 30, y + 8), (x + 150, y + 8), (x + 90, y - 2)],
              fill=NAVY)
    for c in range(4):
        d.rectangle([x + 36 + c * 30, y + 12, x + 48 + c * 30, y + h - 8],
                    fill=WHITE)
    d.rectangle([x + 30, y + h - 8, x + 150, y + h - 4], fill=NAVY)
    d.rectangle([x + 200, y + 14, x + 260, y + 24], fill=DARKGREY)
    d.line([x + 260, y + 19, x + 292, y + 19], fill=DARKGREY, width=3)
    d.rectangle([x + 196, y + 34, x + 270, y + 40], fill=GOLD)


def pic_usa(d, x, y, w, h):
    # Storm cloud, lightning, leaning power pole.
    d.rectangle([x, y, x + w, y + h], fill=(214, 222, 232))
    d.ellipse([x + 30, y + 4, x + 110, y + 30], fill=DARKGREY)
    d.ellipse([x + 70, y - 4, x + 150, y + 26], fill=GREY)
    d.ellipse([x + 120, y + 6, x + 190, y + 30], fill=DARKGREY)
    d.polygon([(x + 110, y + 26), (x + 92, y + 44), (x + 106, y + 44),
               (x + 88, y + h - 4), (x + 122, y + 40), (x + 108, y + 40),
               (x + 126, y + 26)], fill=YELLOW)
    d.line([x + 250, y + 6, x + 236, y + h - 4], fill=INK, width=3)
    d.line([x + 250, y + 12, x + 272, y + 18], fill=INK, width=2)
    d.line([x + 248, y + 22, x + 268, y + 28], fill=INK, width=2)


def pic_cricket(d, x, y, w, h):
    # Green pitch, stumps, bat, red ball.
    d.rectangle([x, y, x + w, y + h], fill=(196, 222, 178))
    d.rectangle([x, y + h - 14, x + w, y + h], fill=GREEN)
    for s in range(3):
        d.rectangle([x + 40 + s * 10, y + 12, x + 46 + s * 10, y + 38],
                    fill=YELLOW)
    d.rectangle([x + 40, y + 8, x + 66, y + 12], fill=YELLOW)
    d.line([x + 200, y + 8, x + 150, y + 44], fill=(150, 100, 50),
           width=7)
    d.rectangle([x + 196, y + 2, x + 210, y + 16], fill=(150, 100, 50))
    d.ellipse([x + 250, y + h - 26, x + 268, y + h - 8], fill=RED)
    d.ellipse([x + 90, y + h - 22, x + 104, y + h - 8], fill=WHITE)


# ---------------------------------------------------------------- page
def draw_page():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([16, 16, W - 17, H - 17], outline=INK, width=2)

    # Masthead.
    d.rectangle([M, M, W - M, M + 104], fill=NAVY)
    centered(d, W // 2, 38, font(SERIF_B, 54), WHITE, "THE GLOBAL HERALD")
    d.rectangle([60, 102, W - 60, 105], fill=GOLD)
    centered(d, W // 2, 110, font(SANS_B, 22), WHITE,
             "FRIDAY, 27 NOVEMBER 2026")

    # Markets strip.
    centered(d, W // 2, 138, font(SANS_B, 15), INK,
             "BRENT $97.71  •  GOLD $3,565  •  SHANGHAI +3.74%  •  "
             "15 STORIES, 10 REGIONS")
    d.line([M, 160, W - M, 160], fill=INK, width=2)

    # ---- Lead: picture left, text right.
    pic_lead(d, M, 166, 330, 186)
    d.rectangle([M, 166, M + 330, 166 + 186], outline=INK, width=2)
    tx, tw2 = 376, 620
    d.text((tx, 166), "GULF  •  GULF OF OMAN & SAUDI ARABIA",
           font=font(SANS_B, 16), fill=RED)
    d.text((tx, 188), "GULF ON EDGE", font=font(SERIF_B, 50), fill=INK)
    deck = wrap(d, "US DISABLES SHIP RUNNING IRAN BLOCKADE; HOUTHIS "
                "HIT SAUDI REFINERY, 1 KILLED; TEHRAN VOWS HORMUZ "
                "STAYS SHUT.", font(SANS, 18), tw2)
    yy = draw_lines(d, tx, 248, font(SANS, 18), 6, INK, deck,
                    max_lines=3)
    d.text((tx, 330), "STRUCK THU, ANNOUNCED FRI  •  BRENT $97.71",
           font=font(SANS_B, 16), fill=RED)

    d.line([M, 360, W - M, 360], fill=INK, width=2)

    # ---- Row 2: two columns (EU, Ukraine).
    r2y = 368
    col_w2 = 467
    d.line([512, r2y, 512, r2y + 160], fill=GREY, width=1)
    pic_eu(d, M, r2y, col_w2, 62)
    d.text((M, r2y + 66), "EUROPE  •  BRUSSELS", font=font(SANS_B, 15),
           fill=RED)
    d.text((M, r2y + 84), "EU SUMMIT: NO DEAL", font=font(SERIF_B, 30),
           fill=INK)
    deck = wrap(d, "45BN UKRAINE LOAN UNDECIDED; 24 OF 27 BACK IT. "
                "RETRY 17-18 DEC.", font(SANS, 16), col_w2)
    draw_lines(d, M, r2y + 122, font(SANS, 16), 4, INK, deck,
               max_lines=2)

    bx = 529
    pic_drones(d, bx, r2y, col_w2, 62)
    d.text((bx, r2y + 66), "UKRAINE  •  KYIV", font=font(SANS_B, 15),
           fill=RED)
    d.text((bx, r2y + 84), "155 DRONES OVERNIGHT", font=font(SERIF_B, 30),
           fill=INK)
    deck = wrap(d, "AIR DEFENCES DOWN 110; 1 KILLED IN ZAPORIZHZHIA. "
                "ZELENSKYY: TRUMP-PUTIN TIES 'STRANGE'.",
                font(SANS, 16), col_w2)
    draw_lines(d, bx, r2y + 122, font(SANS, 16), 4, INK, deck,
               max_lines=2)

    d.line([M, 536, W - M, 536], fill=INK, width=2)

    # ---- Row 3: three columns (Gaza, Ebola, NZ).
    r3y = 544
    col_w3 = 308
    c3x = [M, 358, 686]
    d.line([343, r3y, 343, r3y + 140], fill=GREY, width=1)
    d.line([671, r3y, 671, r3y + 140], fill=GREY, width=1)
    panels3 = [
        ("GAZA  •  DEIR AL-BALAH", "GAZA: 10 KILLED",
         "SENIOR HAMAS OFFICIAL AMONG DEAD THU; 3 MORE KILLED FRI "
         "IN GAZA CITY.", pic_gaza),
        ("HEALTH  •  DR CONGO", "EBOLA TOPS 12,000",
         "5,904 DEAD; 2ND-LARGEST OUTBREAK ON RECORD. FIGURES ARE "
         "THU DATA.", pic_ebola),
        ("NEW ZEALAND  •  WELLINGTON", "DEADLOCK 65-65",
         "FINAL COUNT: COALITION ONE SEAT SHORT. OPPORTUNITY PARTY, "
         "7 SEATS, DECIDES.", pic_nz),
    ]
    for (kick, head, deck_txt, pic), px in zip(panels3, c3x):
        pic(d, px, r3y, col_w3, 54)
        d.text((px, r3y + 58), kick, font=font(SANS_B, 14), fill=RED)
        d.text((px, r3y + 76), head, font=font(SERIF_B, 21), fill=INK)
        deck = wrap(d, deck_txt, font(SANS, 14), col_w3)
        draw_lines(d, px, r3y + 102, font(SANS, 14), 3, INK, deck,
                   max_lines=2)

    d.line([M, 692, W - M, 692], fill=INK, width=2)

    # ---- Row 4: three columns (Kenya, USA, Cricket).
    r4y = 700
    panels4 = [
        ("KENYA  •  MOMBASA", "CULT LEADER GUILTY",
         "MACKENZIE GUILTY OVER 123 DEATHS; ALREADY SERVING 200 "
         "YEARS.", pic_kenya),
        ("AMERICA  •  USA", "STORM + HACK HIT US",
         "STORM CUTS POWER TO ~1M; USAF CLOUD BREACH REPORTED.",
         pic_usa),
        ("SPORT  •  CRICKET", "ENGLAND LEAD 2-1",
         "OVERTON 5-12 AS AUSTRALIA FALL FOR 108 AT THE GABBA.",
         pic_cricket),
    ]
    for (kick, head, deck_txt, pic), px in zip(panels4, c3x):
        pic(d, px, r4y, col_w3, 54)
        d.text((px, r4y + 58), kick, font=font(SANS_B, 14), fill=RED)
        d.text((px, r4y + 76), head, font=font(SERIF_B, 21), fill=INK)
        deck = wrap(d, deck_txt, font(SANS, 14), col_w3)
        draw_lines(d, px, r4y + 102, font(SANS, 14), 3, INK, deck,
                   max_lines=2)

    d.line([M, 848, W - M, 848], fill=INK, width=2)

    # ---- MEANWHILE strip.
    d.text((M, 856), "MEANWHILE", font=font(SANS_B, 16), fill=RED)
    mw_w = d.textlength("MEANWHILE", font=font(SANS_B, 16))
    d.text((M + mw_w + 10, 856),
           "DATE CHECK: EVERY ITEM HAPPENED OR WAS FIRST REPORTED "
           "FRI 27 NOV 2026", font=font(SANS, 14), fill=INK)
    strip = [
        ("SPAIN:", " VOTES SUNDAY AS CONSERVATIVES LEAD POLLS; "
         "SANCHEZ BEHIND"),
        ("KARACHI:", " BUILDING COLLAPSE TOLL 7; 14 STILL MISSING"),
        ("INDONESIA:", " MINE FLOOD KILLS 13; 13 MISSING"),
        ("EGYPT:", " FUEL-TANKER FIRE KILLS 31; DRIVER HELD"),
        ("MYANMAR:", " GOVERNMENT DEFIES WORLD COURT GENOCIDE ORDER"),
    ]
    yy = 878
    for label, rest in strip:
        d.text((M, yy), label, font=font(SANS_B, 14), fill=RED)
        d.text((M + d.textlength(label, font=font(SANS_B, 14)), yy),
               rest, font=font(SANS, 14), fill=INK)
        yy += 17
    d.text((M, 970),
           "SOURCES: AP, REUTERS, WSJ, BBC, XINHUA, ESPNCRICINFO, NZ "
           "ELECTORAL COMMISSION  •  PICTURES ARE DRAWN ILLUSTRATIONS",
           font=font(SANS, 13), fill=GREY)
    return img


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "entry.png"
    img = draw_page()
    img.save(out, "PNG", optimize=True)
    print("wrote", out, img.size)


if __name__ == "__main__":
    main()
