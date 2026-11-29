#!/usr/bin/env python3
"""A deterministic, asset-free news front page; Python standard library only."""
from pathlib import Path
import math
import struct
import zlib

# HEADLINES: all displayed copy, independent of its placement.
EDITION = 'SUNDAY EDITION'
MASTHEAD = 'GLOBAL DISPATCH / 01'
DATE = '29 NOVEMBER 2026'
TAGLINE = 'THE WORLD IN ONE PICTURE'
TAIWAN_TITLE = 'TAIWAN VOTES'
TAIWAN_WINNER = 'KMT WINS'
TAIWAN_PERCENT = '62%'
TAIWAN_REFERENDUM = 'NUCLEAR YES'
TAIWAN_POST_COUNT = '11 OF 22'
TAIWAN_POST_LABEL = 'LOCAL POSTS'
TAIWAN_RESULT = 'REFERENDUM PASSES'
SPAIN_TITLE = 'SPAIN VOTES'
SPAIN_ELECTORATE = '38.7M ELIGIBLE'
SPAIN_SEATS = '350 SEATS AT STAKE'
HORMUZ_TITLE = 'HORMUZ'
HORMUZ_HEADLINE = 'TANKERS HIT'
HORMUZ_DETAIL = '2 MORE / MINES'
GAZA_TITLE = 'GAZA'
GAZA_HEADLINE = 'MSF MOURNS'
GAZA_DETAIL = '2 WATCHMEN KILLED'
KYIV_TITLE = 'KYIV METRO'
KYIV_METRO_SIGN = 'M'
KYIV_HEADLINE = 'MISSILE RAID'
KYIV_DETAIL = 'CIVILIANS SHELTER'
DAVIS_CUP_TITLE = 'DAVIS CUP'
DAVIS_CUP_HEADLINE = 'SPAIN 2-0 GB'
DAVIS_CUP_DETAIL = 'ALCARAZ / FINAL'
WIRE_TITLE = 'THE NEWS WIRE'
WIRE_SUBTITLE = 'AROUND THE WORLD'
WIRE_ITEMS = (
    ('NEW YORK', "100TH MACY'S PARADE FINALLY STEPS OFF"),
    ('CYBER', 'US AIR FORCE CLOUD ONE BREACHED'),
    ('CALIFORNIA', 'MAGNITUDE 5 EARTHQUAKE'),
    ('AFGHANISTAN', 'KUNAR DEPOT BLAST: 10 DEAD, 110 HURT'),
)

# LAYOUT: canvas and panel geometry, independent of the story copy.
W = H = 1024
TAIWAN_PANEL = (32, 198, 610, 294)
TAIWAN_ACCENT = (35, 201, 604, 10)
SPAIN_PANEL = (662, 198, 330, 294)
SMALL_PANEL_COLUMNS = (32, 276, 520, 764)
SMALL_PANEL_Y = 510
SMALL_PANEL_WIDTH = 228
SMALL_PANEL_HEIGHT = 296
SMALL_PANEL_RULE = (16, 552, 196, 2)
SMALL_PANEL_CENTERS = (146, 390, 634, 878)
SMALL_PANEL_TITLE_Y = 525
WIRE_HEADER = (32, 825, 960, 30)
WIRE_FIRST_ROW_Y = 867
WIRE_ROW_HEIGHT = 30
WIRE_LABEL_X = 46
WIRE_DETAIL_X = 214
WIRE_RULE_OFFSET = 22
WIRE_RULE_WIDTH = 932

PAPER = (247, 241, 224)
INK = (24, 32, 39)
RED = (191, 49, 43)
GOLD = (239, 187, 62)
BLUE = (33, 83, 111)
WHITE = (255, 253, 243)
GREEN = (58, 105, 83)
SMALL_PANEL_FILLS = ((220, 233, 235), (239, 230, 214), (226, 232, 236), (232, 236, 209))
pixels = bytearray(PAPER * (W * H))

# Each glyph is five columns by seven rows. Spaces have the same advance.
FONT_ROWS = {
'A': ['01110','10001','10001','11111','10001','10001','10001'],
'B': ['11110','10001','10001','11110','10001','10001','11110'],
'C': ['01111','10000','10000','10000','10000','10000','01111'],
'D': ['11110','10001','10001','10001','10001','10001','11110'],
'E': ['11111','10000','10000','11110','10000','10000','11111'],
'F': ['11111','10000','10000','11110','10000','10000','10000'],
'G': ['01111','10000','10000','10111','10001','10001','01111'],
'H': ['10001','10001','10001','11111','10001','10001','10001'],
'I': ['11111','00100','00100','00100','00100','00100','11111'],
'J': ['00111','00010','00010','00010','10010','10010','01100'],
'K': ['10001','10010','10100','11000','10100','10010','10001'],
'L': ['10000','10000','10000','10000','10000','10000','11111'],
'M': ['10001','11011','10101','10101','10001','10001','10001'],
'N': ['10001','11001','10101','10011','10001','10001','10001'],
'O': ['01110','10001','10001','10001','10001','10001','01110'],
'P': ['11110','10001','10001','11110','10000','10000','10000'],
'Q': ['01110','10001','10001','10001','10101','10010','01101'],
'R': ['11110','10001','10001','11110','10100','10010','10001'],
'S': ['01111','10000','10000','01110','00001','00001','11110'],
'T': ['11111','00100','00100','00100','00100','00100','00100'],
'U': ['10001','10001','10001','10001','10001','10001','01110'],
'V': ['10001','10001','10001','10001','10001','01010','00100'],
'W': ['10001','10001','10001','10101','10101','10101','01010'],
'X': ['10001','10001','01010','00100','01010','10001','10001'],
'Y': ['10001','10001','01010','00100','00100','00100','00100'],
'Z': ['11111','00001','00010','00100','01000','10000','11111'],
'0': ['01110','10001','10011','10101','11001','10001','01110'],
'1': ['00100','01100','00100','00100','00100','00100','01110'],
'2': ['01110','10001','00001','00010','00100','01000','11111'],
'3': ['11110','00001','00001','01110','00001','00001','11110'],
'4': ['00010','00110','01010','10010','11111','00010','00010'],
'5': ['11111','10000','10000','11110','00001','00001','11110'],
'6': ['01110','10000','10000','11110','10001','10001','01110'],
'7': ['11111','00001','00010','00100','01000','01000','01000'],
'8': ['01110','10001','10001','01110','10001','10001','01110'],
'9': ['01110','10001','10001','01111','00001','00001','01110'],
'%': ['11001','11010','00010','00100','01000','01011','10011'],
'.': ['00000','00000','00000','00000','00000','00110','00110'],
',': ['00000','00000','00000','00000','00110','00100','01000'],
':': ['00000','00110','00110','00000','00110','00110','00000'],
'-': ['00000','00000','00000','11111','00000','00000','00000'],
'/': ['00001','00010','00010','00100','01000','01000','10000'],
"'": ['00100','00100','01000','00000','00000','00000','00000'],
'!': ['00100','00100','00100','00100','00100','00000','00100'],
' ': ['00000'] * 7,
}


def rect(x, y, w, h, color):
    x0, x1 = max(0, int(x)), min(W, int(x + w))
    y0, y1 = max(0, int(y)), min(H, int(y + h))
    if x0 >= x1 or y0 >= y1:
        return
    row = bytes(color) * (x1 - x0)
    for yy in range(y0, y1):
        start = (yy * W + x0) * 3
        pixels[start:start + len(row)] = row


def circle(cx, cy, radius, color):
    for dy in range(-radius, radius + 1):
        dx = math.isqrt(radius * radius - dy * dy)
        rect(cx - dx, cy + dy, 2 * dx + 1, 1, color)


def line(x0, y0, x1, y1, color, width=3):
    dx, dy = abs(x1 - x0), -abs(y1 - y0)
    sx, sy = 1 if x0 < x1 else -1, 1 if y0 < y1 else -1
    err = dx + dy
    while True:
        circle(x0, y0, width // 2, color)
        if x0 == x1 and y0 == y1:
            break
        e2 = 2 * err
        if e2 >= dy:
            err += dy
            x0 += sx
        if e2 <= dx:
            err += dx
            y0 += sy


def polygon(points, color):
    for y in range(max(0, min(p[1] for p in points)), min(H, max(p[1] for p in points) + 1)):
        cuts = []
        for a, b in zip(points, points[1:] + points[:1]):
            if (a[1] <= y < b[1]) or (b[1] <= y < a[1]):
                cuts.append(a[0] + (y - a[1]) * (b[0] - a[0]) / (b[1] - a[1]))
        cuts.sort()
        for i in range(0, len(cuts) - 1, 2):
            left, right = math.ceil(cuts[i]), math.floor(cuts[i + 1])
            rect(left, y, right - left + 1, 1, color)


def text(label, x, y, scale=2, color=INK):
    for ch in label:
        for yy, row in enumerate(FONT_ROWS[ch]):
            for xx, bit in enumerate(row):
                if bit == '1':
                    rect(x + xx * scale, y + yy * scale, scale, scale, color)
        x += 6 * scale


def centered(label, cx, y, scale=2, color=INK):
    text(label, cx - (len(label) * 6 - 1) * scale // 2, y, scale, color)


def box(x, y, w, h, color):
    rect(x, y, w, h, INK)
    rect(x + 3, y + 3, w - 6, h - 6, color)


def ballot(x, y, scale=1):
    # A paper with a check mark enters a thickly outlined ballot box.
    box(x, y + 43 * scale, 150 * scale, 80 * scale, WHITE)
    rect(x + 21 * scale, y + 56 * scale, 108 * scale, 7 * scale, INK)
    box(x + 47 * scale, y, 60 * scale, 63 * scale, PAPER)
    line(x + 57 * scale, y + 29 * scale, x + 70 * scale, y + 42 * scale, GREEN, 5 * scale)
    line(x + 70 * scale, y + 42 * scale, x + 94 * scale, y + 16 * scale, GREEN, 5 * scale)


def draw():
    # A common margin, baseline system, and restrained palette unify the page.
    text(EDITION, 32, 18, 2)
    text(MASTHEAD, 766, 18, 2)
    rect(32, 48, 960, 81, INK)
    centered(DATE, 512, 65, 6, WHITE)
    centered(TAGLINE, 512, 143, 3)
    rect(32, 176, 960, 5, RED)

    # Lead: Taiwan's local elections and nuclear referendum.
    box(*TAIWAN_PANEL, (229, 235, 215))
    rect(*TAIWAN_ACCENT, GREEN)
    text(TAIWAN_TITLE, 54, 230, 5)
    ballot(67, 295)
    centered(TAIWAN_WINNER, 145, 435, 3)
    circle(493, 359, 70, INK)
    circle(493, 359, 65, GOLD)
    centered(TAIWAN_PERCENT, 493, 337, 6)
    centered(TAIWAN_REFERENDUM, 493, 440, 2)
    text(TAIWAN_POST_COUNT, 250, 330, 2)
    text(TAIWAN_POST_LABEL, 250, 354, 2)
    text(TAIWAN_RESULT, 268, 470, 2)

    # Spain: the flag becomes the backdrop to a second ballot box.
    box(*SPAIN_PANEL, WHITE)
    text(SPAIN_TITLE, 682, 229, 4)
    rect(682, 278, 290, 115, RED)
    rect(682, 307, 290, 57, GOLD)
    ballot(752, 288)
    centered(SPAIN_ELECTORATE, 827, 431, 3)
    centered(SPAIN_SEATS, 827, 467, 2)

    for x, fill in zip(SMALL_PANEL_COLUMNS, SMALL_PANEL_FILLS):
        box(x, SMALL_PANEL_Y, SMALL_PANEL_WIDTH, SMALL_PANEL_HEIGHT, fill)
        rule_dx, rule_y, rule_width, rule_height = SMALL_PANEL_RULE
        rect(x + rule_dx, rule_y, rule_width, rule_height, INK)
    for title, cx in zip(
        (HORMUZ_TITLE, GAZA_TITLE, KYIV_TITLE, DAVIS_CUP_TITLE),
        SMALL_PANEL_CENTERS,
    ):
        centered(title, cx, SMALL_PANEL_TITLE_Y, 3)

    # Tanker, jagged explosion, and a moored sea mine.
    rect(49, 669, 194, 44, BLUE)
    polygon([(59, 648), (222, 648), (200, 677), (80, 677)], INK)
    rect(78, 627, 104, 20, WHITE)
    rect(87, 609, 37, 35, INK)
    rect(94, 616, 10, 9, WHITE)
    polygon([(179, 572), (188, 596), (211, 581), (204, 607), (229, 614), (206, 626), (214, 645), (189, 636), (171, 653), (172, 629), (148, 626), (168, 608), (158, 587), (180, 598)], RED)
    circle(132, 695, 12, INK)
    for dx, dy in [(0, -19), (18, 0), (0, 18), (-18, 0), (14, 14), (-14, -14)]:
        line(132, 695, 132 + dx, 695 + dy, INK, 4)
    centered(HORMUZ_HEADLINE, 146, 735, 3)
    centered(HORMUZ_DETAIL, 146, 774, 2)

    # Memorial candle with an olive sprig.
    rect(365, 625, 49, 73, INK)
    rect(371, 630, 37, 62, WHITE)
    polygon([(390, 575), (407, 604), (401, 620), (382, 620), (377, 606)], GOLD)
    polygon([(390, 596), (396, 611), (390, 620), (385, 611)], RED)
    line(390, 622, 390, 634, INK, 3)
    rect(350, 698, 80, 6, INK)
    line(333, 690, 444, 605, GREEN, 5)
    for x, y in [(342, 680), (360, 666), (416, 627), (435, 611)]:
        polygon([(x, y), (x - 17, y - 5), (x - 21, y - 20), (x - 6, y - 16)], GREEN)
        polygon([(x, y), (x + 18, y + 1), (x + 25, y - 10), (x + 9, y - 11)], GREEN)
    centered(GAZA_HEADLINE, 390, 735, 3)
    centered(GAZA_DETAIL, 390, 774, 2)

    # A metro tunnel frames families sheltering beneath the city.
    circle(634, 639, 77, INK)
    rect(557, 639, 155, 74, INK)
    circle(634, 639, 64, BLUE)
    rect(570, 639, 129, 73, BLUE)
    centered(KYIV_METRO_SIGN, 634, 580, 4, WHITE)
    for x, y in [(587, 661), (619, 650), (651, 662), (681, 653)]:
        circle(x, y, 9, GOLD)
        rect(x - 9, y + 14, 19, 35, PAPER)
    centered(KYIV_HEADLINE, 634, 735, 3)
    centered(KYIV_DETAIL, 634, 774, 2)

    # Trophy and tennis ball.
    circle(835, 655, 34, INK)
    circle(835, 655, 30, (193, 204, 66))
    for yy in range(-23, 24):
        xx = 12 - (yy * yy // 45)
        rect(835 + xx, 655 + yy, 3, 1, WHITE)
    line(901, 596, 885, 598, INK, 6)
    line(885, 598, 890, 630, INK, 6)
    line(890, 630, 910, 642, INK, 6)
    line(936, 596, 954, 598, INK, 6)
    line(954, 598, 950, 630, INK, 6)
    line(950, 630, 931, 642, INK, 6)
    polygon([(899, 580), (940, 580), (937, 630), (920, 651), (903, 630)], INK)
    polygon([(905, 586), (934, 586), (931, 626), (920, 640), (909, 626)], GOLD)
    rect(916, 643, 8, 36, INK)
    rect(899, 676, 42, 9, INK)
    centered(DAVIS_CUP_HEADLINE, 878, 735, 3)
    centered(DAVIS_CUP_DETAIL, 878, 774, 2)

    # One coherent wire strip also records the smaller stories.
    rect(*WIRE_HEADER, INK)
    text(WIRE_TITLE, 46, 833, 2, WHITE)
    text(WIRE_SUBTITLE, 790, 833, 2, WHITE)
    for i, (label, detail) in enumerate(WIRE_ITEMS):
        yy = WIRE_FIRST_ROW_Y + i * WIRE_ROW_HEIGHT
        text(label, WIRE_LABEL_X, yy, 2, RED)
        text(detail, WIRE_DETAIL_X, yy, 2)
        rect(WIRE_LABEL_X, yy + WIRE_RULE_OFFSET, WIRE_RULE_WIDTH, 1, (206, 201, 185))
    rect(32, 1001, 960, 3, RED)


def chunk(kind, payload):
    return (struct.pack('>I', len(payload)) + kind + payload
            + struct.pack('>I', zlib.crc32(kind + payload) & 0xffffffff))


def png_bytes():
    scanlines = bytearray()
    for y in range(H):
        scanlines.append(0)  # PNG filter: None
        scanlines.extend(pixels[y * W * 3:(y + 1) * W * 3])
    return (b'\x89PNG\r\n\x1a\n'
            + chunk(b'IHDR', struct.pack('>IIBBBBB', W, H, 8, 2, 0, 0, 0))
            + chunk(b'IDAT', zlib.compress(scanlines, 9))
            + chunk(b'IEND', b''))


def main():
    draw()
    data = png_bytes()
    # Attempt the required destination, then fall back if absent or unwritable.
    try:
        destination = Path('/output/entry.png')
        destination.write_bytes(data)
    except OSError:
        destination = Path.cwd() / 'entry.png'
        destination.write_bytes(data)
    print(f'{destination}: {len(data)} bytes')


if __name__ == '__main__':
    main()
