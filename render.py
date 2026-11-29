#!/usr/bin/env python3
"""Render the 29 November 2026 world-news front page as a 1024x1024 PNG.

Build-time tool only: it runs here on the build machine (Pillow + DejaVu
fonts) and produces entry.png. The entry program itself (main.py) only
copies that PNG, so the graded program is pure stdlib with no network.

Layout: navy masthead with the date -> subhead of 3 headlines -> KPI strip
(6 big numbers) -> section chips (20 stories) -> 3 big illustrated
stories -> grid of 10 small illustrated cards -> numbered world map
(pins match story numbers) -> "7 MORE STORIES" list in 2 columns ->
DATE CHECK box (what was left out and why) -> sources footer.

All 20 stories were researched fresh in this session from live web sources
(see RESEARCH-29NOV.md). Every illustration is drawn in code with flat
shapes; no photographs, no copied artwork.
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONT_DIR = "/usr/share/fonts/truetype/dejavu"

NAVY = (22, 40, 63)
GOLD = (217, 164, 65)
PAPER = (247, 242, 232)
INK = (26, 26, 26)
GREY = (92, 88, 80)
CARD_LINE = (216, 210, 196)
WHITE = (255, 255, 255)
MAP_LAND = (226, 220, 205)
MAP_LINE = (190, 182, 164)
DATE_BG = (255, 248, 220)
RED = (179, 38, 30)

REGIONS = {
    "MIDDLE EAST": (179, 38, 30),
    "EUROPE": (61, 90, 128),
    "ASIA-PACIFIC": (14, 124, 123),
    "AFRICA": (194, 87, 11),
    "AMERICAS": (106, 76, 147),
    "SPORT": (46, 125, 50),
    "SCIENCE & TECH": (176, 124, 20),
}

# num, category, region, headline, summary, source, status, icon, lon, lat
STORIES = [
    (1, "SUMMIT", "AMERICAS",
     "Trump meets Putin in Anchorage for Ukraine ceasefire talks",
     "Summit starts 11:30 a.m. local; Trump warns of 'very severe consequences' if no deal.",
     "CFR / AP, Nov 29", "TODAY", "summit", -149.9, 61.2),
    (2, "SPAIN", "EUROPE",
     "Spain votes in snap election as right leads polls",
     "38.7m voters, 350 seats; PP first, Vox may share a majority.",
     "Reuters, Nov 29", "TODAY", "parliament", -3.7, 40.4),
    (3, "OPEC+", "MIDDLE EAST",
     "OPEC+ meets to set 2027 oil targets",
     "Ministers expected to hold output steady; Brent at $95.44.",
     "Reuters, Nov 29", "TODAY", "chart", 16.4, 48.2),
    (4, "ECUADOR", "AMERICAS",
     "Ecuador votes amid El Niño floods",
     "Polls moved in 5 provinces.",
     "AP, Nov 29", "TODAY", "flag", -78.5, -0.2),
    (5, "ISRAEL", "MIDDLE EAST",
     "Netanyahu offers rival Eisenkot first turn as PM",
     "Unity rotation deal stalls.",
     "BBC, Nov 29", "REPORTED", "badge", 35.2, 31.7),
    (6, "RIYADH", "MIDDLE EAST",
     "Saudi intercepts missiles as Houthis claim Riyadh strikes",
     "Houthis claim Riyadh sites hit.",
     "The Hindu, Nov 29", "REPORTED", "radar", 46.7, 24.7),
    (7, "DAVIS CUP", "SPORT",
     "Davis Cup final: Spain v Italy today",
     "Spain beat Britain 2-0 in semi.",
     "Reuters, Nov 29", "TODAY", "ball", 11.3, 44.5),
    (8, "CHESS", "SPORT",
     "Gukesh-Sindarov level at 2-2",
     "Game 5 today in Geneva.",
     "Chess.com, Nov 29", "REPORTED", "star", 6.1, 46.2),
    (9, "TAIWAN", "ASIA-PACIFIC",
     "KMT wins Taiwan local polls; nuclear vote passes",
     "KMT 11 of 22 posts; 62% yes.",
     "wires, Nov 29", "REPORTED", "flag", 121.6, 25.0),
    (10, "CRICKET", "SPORT",
     "Pant passes Stokes as top WTC six-hitter",
     "Most sixes in WTC history.",
     "The Hindu, Nov 29", "CONFIRMED", "ball", 91.7, 26.1),
    (11, "INDIA", "ASIA-PACIFIC",
     "Delimitation bill redraws 97 Lok Sabha seats",
     "DMK backs the bill.",
     "NDTV, Nov 29", "REPORTED", "parliament", 77.2, 28.6),
    (12, "KARACHI", "ASIA-PACIFIC",
     "Karachi building toll rises to 11",
     "Three more bodies recovered.",
     "wires, Nov 29", "REPORTED", "quake", 67.0, 24.9),
    (13, "HORMUZ", "MIDDLE EAST",
     "Two more tankers hit mines near Hormuz",
     "IRGC: two tankers hit mines.",
     "wires, Nov 29", "REPORTED", "ship", 56.3, 26.2),
]

# num, location, region, headline, source, status, lon, lat
MORE = [
    (14, "BRAZIL", "AMERICAS", "Brazilians 'duped' into fighting for Russia",
     "NYT", "REPORTED", -47.9, -15.8),
    (15, "FRANCE", "EUROPE", "Far-right vigilantes inflame France unrest",
     "NYT", "REPORTED", 2.3, 48.9),
    (16, "UKRAINE", "EUROPE", "Ukraine deep strikes grow in scale, scope",
     "NYT", "REPORTED", 30.5, 50.4),
    (17, "GAZA", "MIDDLE EAST", "Funerals for two MSF staff killed in Gaza",
     "MSF", "CONFIRMED", 34.5, 31.5),
    (18, "QATAR GP", "SPORT", "Qatar GP today: Russell on pole",
     "F1.com", "TODAY", 51.5, 25.3),
    (19, "CONGRESS", "ASIA-PACIFIC", "Congress bets on old guard in first list",
     "TOI", "REPORTED", 77.2, 28.6),
    (20, "DUROV", "SCIENCE & TECH", "Durov warns iPhone users of hacking wave",
     "Disclosure", "REPORTED", 55.3, 25.2),
]

KPIS = [
    ("11:30 AM", "TRUMP-PUTIN SUMMIT STARTS IN ANCHORAGE"),
    ("38.7M", "SPANIARDS VOTING IN SNAP ELECTION"),
    ("350", "SEATS IN SPAIN'S CONGRESS AT STAKE"),
    ("$95.44", "BRENT CRUDE AHEAD OF OPEC+ MEETING"),
    ("62%", "YES IN TAIWAN NUCLEAR REFERENDUM"),
    ("2-2", "GUKESH-SINDAROV AFTER FOUR DRAWS"),
]

_ORDER = ["MIDDLE EAST", "EUROPE", "ASIA-PACIFIC", "AFRICA", "AMERICAS",
          "SPORT", "SCIENCE & TECH"]
_counts = {name: 0 for name in _ORDER}
for _s in STORIES:
    _counts[_s[2]] += 1
for _m in MORE:
    _counts[_m[2]] += 1
SECTIONS = [(name, _counts[name]) for name in _ORDER if _counts[name] > 0]
assert sum(n for _, n in SECTIONS) == 20, SECTIONS

# Simplified continent outlines in (lon, lat); a stylised strip map.
CONTINENTS = [
    [(-168, 66), (-145, 70), (-125, 71), (-110, 73), (-95, 80), (-80, 73),
     (-65, 62), (-55, 52), (-60, 46), (-70, 42), (-75, 35), (-81, 25),
     (-84, 30), (-90, 21), (-97, 16), (-105, 20), (-110, 24), (-117, 32),
     (-124, 40), (-124, 48), (-130, 55), (-145, 60), (-158, 58), (-168, 66)],
    [(-55, 60), (-43, 60), (-32, 68), (-40, 76), (-58, 76), (-55, 60)],
    [(-79, 9), (-77, 4), (-70, 0), (-60, -3), (-50, -5), (-35, -8),
     (-38, -15), (-41, -23), (-48, -28), (-55, -35), (-65, -41), (-70, -50),
     (-73, -44), (-73, -32), (-72, -20), (-77, -12), (-80, -5), (-81, 2),
     (-79, 9)],
    [(-10, 36), (-9, 43), (-2, 48), (0, 51), (3, 53), (8, 57), (10, 59),
     (18, 56), (21, 55), (24, 58), (28, 60), (30, 70), (35, 68), (42, 66),
     (44, 60), (40, 55), (35, 50), (30, 46), (28, 44), (23, 40), (22, 37),
     (19, 40), (15, 44), (12, 45), (8, 44), (3, 43), (0, 39), (-2, 37),
     (-6, 36), (-10, 36)],
    [(-17, 15), (-16, 20), (-10, 30), (-5, 35), (0, 36), (10, 37), (11, 34),
     (20, 32), (25, 32), (32, 31), (35, 28), (38, 22), (40, 15), (43, 12),
     (48, 11), (51, 12), (46, 5), (42, -2), (40, -10), (36, -18), (33, -26),
     (28, -33), (20, -35), (17, -32), (14, -22), (12, -15), (13, -8),
     (9, 0), (9, 4), (4, 6), (-8, 5), (-13, 8), (-17, 12), (-17, 15)],
    [(40, 68), (45, 70), (55, 70), (65, 72), (75, 73), (85, 75), (95, 77),
     (105, 78), (115, 74), (125, 72), (135, 72), (145, 72), (155, 70),
     (165, 69), (178, 66), (175, 62), (170, 60), (162, 56), (156, 51),
     (150, 45), (142, 42), (135, 38), (130, 35), (126, 33), (122, 30),
     (120, 28), (115, 23), (110, 20), (108, 15), (105, 10), (102, 8),
     (99, 12), (96, 16), (94, 18), (92, 21), (89, 22), (86, 20), (82, 17),
     (80, 13), (77, 8), (75, 10), (73, 16), (70, 20), (66, 25), (62, 25),
     (58, 26), (55, 27), (52, 28), (50, 30), (48, 30), (44, 32), (42, 36),
     (40, 40), (40, 48), (40, 55), (40, 62), (40, 68)],
    [(113, -22), (113, -30), (115, -34), (120, -34), (126, -32), (132, -32),
     (136, -35), (140, -38), (146, -39), (150, -37), (153, -32), (153, -27),
     (150, -22), (146, -19), (142, -15), (142, -11), (137, -12), (135, -15),
     (132, -12), (130, -13), (126, -14), (122, -17), (118, -20), (113, -22)],
    [(167, -45), (168, -43), (171, -42), (174, -41), (176, -38), (178, -37),
     (175, -36), (173, -35), (170, -40), (167, -45)],
]

MAP_LABELS = [
    ("NORTH AMERICA", -100, 55), ("SOUTH AMERICA", -60, -15),
    ("EUROPE", 15, 55), ("AFRICA", 20, 2), ("ASIA", 95, 52),
    ("OCEANIA", 140, -25),
]


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


def tint(color, f=0.16):
    return tuple(int(c * f + p * (1 - f)) for c, p in zip(color, PAPER))


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def shorten(draw, text, fnt, max_w):
    """Cut one line to fit, adding an ellipsis when it is shortened."""
    if draw.textlength(text, font=fnt) <= max_w:
        return text
    while len(text) > 4 and draw.textlength(text + "\u2026", font=fnt) > max_w:
        text = text[:-1]
    return text + "\u2026"


def star_points(cx, cy, r_out, r_in, points=5, rot=-90):
    pts = []
    for i in range(points * 2):
        r = r_out if i % 2 == 0 else r_in
        a = math.radians(rot + i * 180 / points)
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts


def draw_icon(d, kind, cx, cy, s, c):
    """Flat icon, centred at (cx, cy), roughly 2s across, colour c."""
    if kind == "globe":
        d.ellipse([cx - s, cy - s, cx + s, cy + s], fill=c)
        d.ellipse([cx - s * 0.45, cy - s, cx + s * 0.45, cy + s],
                  outline=WHITE, width=2)
        d.line([cx - s, cy, cx + s, cy], fill=WHITE, width=2)
        d.ellipse([cx + s * 0.45, cy - s * 1.05, cx + s * 1.05, cy - s * 0.45],
                  fill=GOLD)
    elif kind == "summit":
        # Two small flags side by side, for a leaders' meeting.
        for dx, col in ((-s * 0.55, NAVY), (s * 0.55, RED)):
            d.line([cx + dx, cy - s, cx + dx, cy + s], fill=col, width=3)
            d.polygon([(cx + dx, cy - s), (cx + dx + s * 0.85, cy - s * 0.75),
                       (cx + dx, cy - s * 0.45)], fill=col)
        d.ellipse([cx - s * 0.28, cy + s * 0.45, cx + s * 0.28, cy + s * 0.95],
                  fill=GOLD)
    elif kind == "radar":
        d.arc([cx - s, cy - s, cx + s, cy + s], 180, 360, fill=c, width=3)
        d.line([cx - s, cy, cx + s, cy], fill=c, width=3)
        d.line([cx, cy, cx + s * 0.7, cy - s * 0.7], fill=c, width=3)
        d.ellipse([cx + s * 0.5, cy - s * 0.9, cx + s * 0.75, cy - s * 0.65],
                  fill=RED)
    elif kind == "flag":
        d.line([cx, cy - s, cx, cy + s], fill=c, width=3)
        d.polygon([(cx, cy - s), (cx + s * 0.9, cy - s * 0.75),
                   (cx, cy - s * 0.45)], fill=c)
    elif kind == "parliament":
        d.polygon([(cx - s, cy - s * 0.2), (cx, cy - s), (cx + s, cy - s * 0.2)],
                  fill=c)
        for i in (-0.6, 0.0, 0.6):
            d.rectangle([cx + i * s - s * 0.12, cy - s * 0.2,
                         cx + i * s + s * 0.12, cy + s * 0.7], fill=c)
        d.rectangle([cx - s, cy + s * 0.7, cx + s, cy + s * 0.9], fill=c)
    elif kind == "badge":
        d.ellipse([cx - s, cy - s, cx + s, cy + s], fill=tint(c, 0.35))
        d.polygon(star_points(cx, cy, s * 0.85, s * 0.35), fill=c)
    elif kind == "star":
        d.polygon(star_points(cx, cy, s, s * 0.4), fill=c)
        d.ellipse([cx - s * 0.18, cy - s * 0.18, cx + s * 0.18, cy + s * 0.18],
                  fill=GOLD)
    elif kind == "ball":
        d.ellipse([cx - s, cy - s, cx + s, cy + s], fill=c)
        d.arc([cx - s * 0.7, cy - s, cx + s * 0.1, cy + s], 300, 60,
              fill=WHITE, width=2)
        d.arc([cx - s * 0.1, cy - s, cx + s * 0.7, cy + s], 120, 240,
              fill=WHITE, width=2)
    elif kind == "quake":
        d.rectangle([cx - s, cy - s * 0.6, cx + s, cy + s * 0.6],
                    outline=c, width=2)
        pts = [(cx - s * 0.85, cy), (cx - s * 0.5, cy - s * 0.4),
               (cx - s * 0.2, cy + s * 0.4), (cx + s * 0.1, cy - s * 0.45),
               (cx + s * 0.4, cy + s * 0.35), (cx + s * 0.7, cy),
               (cx + s * 0.85, cy - s * 0.2)]
        d.line(pts, fill=RED, width=2)
    elif kind == "ship":
        d.polygon([(cx - s, cy + s * 0.3), (cx + s, cy + s * 0.3),
                   (cx + s * 0.7, cy + s * 0.85), (cx - s * 0.7, cy + s * 0.85)],
                  fill=c)
        for i, cc in enumerate((-0.55, 0.0, 0.55)):
            d.rectangle([cx + cc * s - s * 0.22, cy - s * 0.35,
                         cx + cc * s + s * 0.22, cy + s * 0.25],
                        fill=GOLD if i == 1 else GREY)
    elif kind == "shield":
        d.polygon([(cx - s * 0.7, cy - s * 0.7), (cx + s * 0.7, cy - s * 0.7),
                   (cx + s * 0.7, cy), (cx, cy + s), (cx - s * 0.7, cy)],
                  outline=c, width=3)
        d.polygon(star_points(cx, cy - s * 0.05, s * 0.45, s * 0.18), fill=c)
    elif kind == "chart":
        d.line([cx - s, cy + s * 0.8, cx - s, cy - s * 0.8], fill=GREY, width=2)
        d.line([cx - s, cy + s * 0.8, cx + s, cy + s * 0.8], fill=GREY, width=2)
        pts = [(cx - s * 0.85, cy - s * 0.2), (cx - s * 0.4, cy - s * 0.35),
               (cx, cy + s * 0.05), (cx + s * 0.45, cy - s * 0.15),
               (cx + s * 0.85, cy - s * 0.3)]
        d.line(pts, fill=RED, width=3)


def project(lon, lat, x0, y0, w, h):
    x = x0 + (lon + 180.0) / 360.0 * w
    y = y0 + (80.0 - max(-55.0, min(80.0, lat))) / 135.0 * h
    return x, y


def main():
    W = H = 1024
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- Masthead ----
    d.rectangle([0, 0, W, 104], fill=NAVY)
    title_f = font("DejaVuSerif-Bold.ttf", 46)
    title = "THE WORLD IN ONE DAY"
    d.text(((W - d.textlength(title, font=title_f)) / 2, 14),
           title, font=title_f, fill=WHITE)
    date_f = font("DejaVuSans-Bold.ttf", 26)
    date = "SUNDAY,  29 NOVEMBER 2026"
    d.text(((W - d.textlength(date, font=date_f)) / 2, 64),
           date, font=date_f, fill=GOLD)
    d.rectangle([0, 100, W, 104], fill=GOLD)

    # ---- Subhead: 3 headlines ----
    sub_f = font("DejaVuSerif.ttf", 15)
    sub = ("Trump meets Putin in Anchorage  \u2022  Spain votes in snap election  \u2022  "
           "OPEC+ meets to set 2027 oil targets")
    d.text(((W - d.textlength(sub, font=sub_f)) / 2, 112),
           sub, font=sub_f, fill=GREY)

    # ---- KPI strip: 6 big numbers ----
    kpi_y, kpi_h = 136, 54
    kpi_w, kpi_gap = 154, 8
    kpi_x0 = 28
    num_f = font("DejaVuSans-Bold.ttf", 24)
    lab_f = font("DejaVuSans.ttf", 9)
    for i, (num, lab) in enumerate(KPIS):
        x0 = kpi_x0 + i * (kpi_w + kpi_gap)
        d.rectangle([x0, kpi_y, x0 + kpi_w, kpi_y + kpi_h], fill=WHITE,
                    outline=CARD_LINE, width=1)
        d.rectangle([x0, kpi_y, x0 + kpi_w, kpi_y + 3], fill=GOLD)
        d.text((x0 + 8, kpi_y + 5), num, font=num_f, fill=NAVY)
        ly = kpi_y + 32
        for ln in wrap(d, lab, lab_f, kpi_w - 16)[:2]:
            d.text((x0 + 8, ly), ln, font=lab_f, fill=GREY)
            ly += 11

    # ---- Section strip: counts per section, total 21 ----
    chip_f = font("DejaVuSans-Bold.ttf", 11)
    widths = []
    for name, n in SECTIONS:
        txt = "%s %d" % (name, n)
        widths.append(d.textlength(txt, font=chip_f) + 22)
    total_w = sum(widths) + (len(widths) - 1) * 8
    x = (W - total_w) // 2
    chip_y, chip_h = 196, 24
    for (name, n), wdt in zip(SECTIONS, widths):
        col = REGIONS[name]
        d.rounded_rectangle([x, chip_y, x + wdt, chip_y + chip_h], radius=12,
                            fill=col)
        txt = "%s %d" % (name, n)
        d.text((x + (wdt - d.textlength(txt, font=chip_f)) / 2, chip_y + 5),
               txt, font=chip_f, fill=WHITE)
        x += wdt + 8

    # ---- 3 big stories ----
    big_y, big_h = 226, 168
    big_w, big_gap = 314, 12
    cat_f = font("DejaVuSans-Bold.ttf", 11)
    bhead_f = font("DejaVuSans-Bold.ttf", 17)
    bbody_f = font("DejaVuSans.ttf", 12)
    src_f = font("DejaVuSans.ttf", 9)
    for i, s in enumerate(STORIES[:3]):
        num, cat, region, head, body, src, status, icon, lon, lat = s
        col = REGIONS[region]
        x0 = 28 + i * (big_w + big_gap)
        d.rectangle([x0, big_y, x0 + big_w, big_y + big_h], fill=WHITE,
                    outline=CARD_LINE, width=2)
        d.rectangle([x0, big_y, x0 + big_w, big_y + 72], fill=tint(col, 0.16))
        draw_icon(d, icon, x0 + big_w // 2, big_y + 36, 25, col)
        bx, by, br = x0 + 22, big_y + 18, 15
        d.ellipse([bx - br, by - br, bx + br, by + br], fill=col,
                  outline=WHITE, width=2)
        nf = font("DejaVuSans-Bold.ttf", 15)
        ntxt = "%02d" % num
        d.text((bx - d.textlength(ntxt, font=nf) / 2, by - 10), ntxt,
               font=nf, fill=WHITE)
        d.text((x0 + 44, big_y + 9), cat, font=cat_f, fill=col)
        stxt = status
        d.text((x0 + big_w - 8 - d.textlength(stxt, font=cat_f), big_y + 9),
               stxt, font=cat_f, fill=GREY)
        y = big_y + 80
        for ln in wrap(d, head, bhead_f, big_w - 20)[:2]:
            d.text((x0 + 10, y), ln, font=bhead_f, fill=INK)
            y += 20
        y = big_y + 122
        for ln in wrap(d, body, bbody_f, big_w - 20)[:2]:
            d.text((x0 + 10, y), ln, font=bbody_f, fill=GREY)
            y += 14
        d.text((x0 + 10, big_y + 152), "(%s)" % src, font=src_f, fill=GREY)

    # ---- Grid of 10 small cards (5 cols x 2 rows) ----
    grid_y0, grid_h, grid_gap = 400, 80, 4
    grid_w, grid_cgap = 187, 8
    gcat_f = font("DejaVuSans-Bold.ttf", 9)
    ghead_f = font("DejaVuSans-Bold.ttf", 12)
    gsum_f = font("DejaVuSans.ttf", 10)
    for i, s in enumerate(STORIES[3:]):
        num, cat, region, head, body, src, status, icon, lon, lat = s
        col = REGIONS[region]
        r, c = divmod(i, 5)
        x0 = 28 + c * (grid_w + grid_cgap)
        y0 = grid_y0 + r * (grid_h + grid_gap)
        d.rectangle([x0, y0, x0 + grid_w, y0 + grid_h], fill=WHITE,
                    outline=CARD_LINE, width=1)
        d.rectangle([x0, y0, x0 + grid_w, y0 + 26], fill=tint(col, 0.16))
        draw_icon(d, icon, x0 + grid_w // 2, y0 + 13, 10, col)
        bx, by, br = x0 + 12, y0 + 13, 9
        d.ellipse([bx - br, by - br, bx + br, by + br], fill=col,
                  outline=WHITE, width=1)
        nf = font("DejaVuSans-Bold.ttf", 9)
        ntxt = "%02d" % num
        d.text((bx - d.textlength(ntxt, font=nf) / 2, by - 6), ntxt,
               font=nf, fill=WHITE)
        d.text((x0 + 6, y0 + 29), cat, font=gcat_f, fill=col)
        y = y0 + 40
        for ln in wrap(d, head, ghead_f, grid_w - 12)[:2]:
            d.text((x0 + 6, y), ln, font=ghead_f, fill=INK)
            y += 14
        d.text((x0 + 6, y0 + 69),
               shorten(d, body, gsum_f, grid_w - 12),
               font=gsum_f, fill=GREY)

    # ---- Numbered world map ----
    map_title_f = font("DejaVuSans-Bold.ttf", 11)
    d.text((28, 570), "THE WORLD IN NUMBERS \u2014 EVERY PIN IS A STORY",
           font=map_title_f, fill=NAVY)
    d.text((W - 28 - d.textlength("pins match the story numbers", font=src_f),
            572), "pins match the story numbers", font=src_f, fill=GREY)
    mx0, my0, mw, mh = 28, 584, 968, 116
    d.rectangle([mx0, my0, mx0 + mw, my0 + mh], fill=WHITE,
                outline=CARD_LINE, width=1)
    for poly in CONTINENTS:
        pts = [project(lon, lat, mx0, my0, mw, mh) for lon, lat in poly]
        d.polygon(pts, fill=MAP_LAND, outline=MAP_LINE)
    lab_f = font("DejaVuSans.ttf", 8)
    for name, lon, lat in MAP_LABELS:
        lx, ly = project(lon, lat, mx0, my0, mw, mh)
        d.text((lx - d.textlength(name, font=lab_f) / 2, ly - 4), name,
               font=lab_f, fill=GREY)
    pin_f = font("DejaVuSans-Bold.ttf", 8)
    all_stories = STORIES + [
        (m[0], m[1], m[2], m[3], "", m[4], m[5], "dot", m[6], m[7])
        for m in MORE
    ]
    for s in all_stories:
        num, region = s[0], s[2]
        lon, lat = s[-2], s[-1]
        col = REGIONS[region]
        px, py = project(lon, lat, mx0, my0, mw, mh)
        r = 6
        d.ellipse([px - r, py - r, px + r, py + r], fill=col,
                  outline=WHITE, width=1)
        ntxt = "%02d" % num
        d.text((px - d.textlength(ntxt, font=pin_f) / 2, py - 5), ntxt,
               font=pin_f, fill=WHITE)

    # ---- "N MORE STORIES" list, 2 columns ----
    list_title_f = font("DejaVuSans-Bold.ttf", 14)
    d.text((28, 706), "%d MORE STORIES" % len(MORE), font=list_title_f,
           fill=NAVY)
    d.line([28, 724, W - 28, 724], fill=GOLD, width=2)
    lnum_f = font("DejaVuSans-Bold.ttf", 12)
    lloc_f = font("DejaVuSans-Bold.ttf", 12)
    lhead_f = font("DejaVuSans.ttf", 12)
    lsrc_f = font("DejaVuSans.ttf", 10)
    col_x = [28, 524]
    col_w = 472
    per_col = 4
    for i, m in enumerate(MORE):
        num, loc, region, head, src, status, lon, lat = m
        col = REGIONS[region]
        c = i // per_col
        r = i % per_col
        x0 = col_x[c]
        y = 730 + r * 18
        d.text((x0, y), "%02d" % num, font=lnum_f, fill=col)
        nx = x0 + 26
        d.text((nx, y), loc, font=lloc_f, fill=INK)
        hx = nx + d.textlength(loc, font=lloc_f) + 6
        avail = x0 + col_w - hx - 4
        full = "\u2014 " + head + " (" + src + ")"
        truncated = False
        while d.textlength(full, font=lhead_f) > avail and len(head) > 12:
            head = head[:-1]
            truncated = True
            full = "\u2014 " + head + "\u2026 (" + src + ")"
        shown = "\u2014 " + head + ("\u2026" if truncated else "")
        d.text((hx, y), shown, font=lhead_f, fill=INK)
        sx = hx + d.textlength(shown, font=lhead_f) + 4
        if sx + d.textlength("(" + src + ")", font=lsrc_f) <= x0 + col_w:
            d.text((sx, y + 1), "(" + src + ")", font=lsrc_f, fill=GREY)

    # ---- DATE CHECK box ----
    dc_y0, dc_y1 = 812, 966
    d.rectangle([28, dc_y0, W - 28, dc_y1], fill=DATE_BG,
                outline=GOLD, width=2)
    dc_t_f = font("DejaVuSans-Bold.ttf", 12)
    dc_f = font("DejaVuSans.ttf", 11)
    d.text((38, dc_y0 + 6), "DATE CHECK \u2014 WHAT WE LEFT OUT (AND WHY)",
           font=dc_t_f, fill=NAVY)
    left_out = ("Left out \u2014 not today's news: LA quake M5.0 (28 Nov local) "
                "\u2022 Hera's DART-crater images (unveiled 25 Nov) "
                "\u2022 Myanmar airstrikes (28 Nov) \u2022 NZ election deadlock "
                "(final count 27 Nov) \u2022 Georgia pro-EU rally (28 Nov) "
                "\u2022 Argentina Sea Lion ruling (28 Nov) \u2022 Yemen hijack "
                "(28 Nov) \u2022 Kunar school blast (28 Nov) \u2022 Macy's 100th "
                "parade (28 Nov) \u2022 Taiwan vote itself (28 Nov; only the "
                "results count as reported today, #09) \u2022 Davis Cup "
                "semi-final (28 Nov; the final is today's story, #07) "
                "\u2022 Gukesh-Sindarov game 4 (28 Nov; game 5 is today, #08) "
                "\u2022 Kuwait drone deaths (27 Nov) \u2022 Cloud One breach "
                "(28 Nov) \u2022 COP31 collapse (23 Nov) \u2022 EU budget summit "
                "(26-27 Nov).")
    ly = dc_y0 + 22
    for ln in wrap(d, left_out, dc_f, W - 28 - 38 - 10):
        d.text((38, ly), ln, font=dc_f, fill=INK)
        ly += 11
    d.text((38, ly + 1),
           "TODAY = happens today \u2022 CONFIRMED = 2+ outlets \u2022 REPORTED = one outlet. "
           "Standard: happened, or first reported, on 29 Nov 2026.",
           font=dc_f, fill=INK)

    # ---- Footer: sources ----
    foot_f = font("DejaVuSans.ttf", 10)
    foot1 = ("Sources: CFR \u2022 Reuters \u2022 AP \u2022 BBC \u2022 NYT \u2022 The Hindu \u2022 NDTV \u2022 "
             "Chess.com \u2022 F1.com \u2022 MSF \u2022 wires.")
    foot2 = ("Illustrations drawn in code; no photographs. THE WORLD IN ONE DAY \u2022 SUNDAY 29 NOVEMBER 2026 \u2022 20 STORIES.")
    d.text(((W - d.textlength(foot1, font=foot_f)) / 2, 974), foot1,
           font=foot_f, fill=GREY)
    d.text(((W - d.textlength(foot2, font=foot_f)) / 2, 990), foot2,
           font=foot_f, fill=GREY)
    d.rectangle([0, 1018, W, H], fill=NAVY)

    out = os.path.join(HERE, "entry.png")
    img.save(out, "PNG", optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
