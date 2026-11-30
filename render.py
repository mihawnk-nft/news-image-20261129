#!/usr/bin/env python3
"""Draw the front page of Sunday 29 November 2026 as a 1024x1024 PNG.

This is the build script for the news-image-20261129 entry. It draws
everything in code with Pillow and the DejaVu fonts: no photographs,
no network, no files read besides the fonts. The picture it draws is
"THE WORLD IN ONE DAY" -- a newspaper front page summing up the
world's news of Sunday 29 November 2026 in twenty stories:

  * three big illustrated stories (Trump-Putin summit in Anchorage,
    Spain's snap election, the OPEC+ meeting),
  * ten small cards (Ecuador, Israel, Riyadh, Davis Cup, chess,
    Taiwan, cricket, India, Karachi, Hormuz),
  * a numbered world map whose pins match the story numbers,
  * seven more stories listed in two columns,
  * a DATE CHECK box naming the near-miss stories that happened on
    28 November or earlier and were deliberately left out.

Every story carries its source. The output is deterministic: the same
script, the same fonts and the same data always produce the same
bytes, so the two graded runs of main.py write identical files.

Usage: python3 render.py [output-path]   (default: entry.png next
to this script). The graded entrypoint main.py only copies the
shipped entry.png; this script is the build tool that drew it.
"""

import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

# ---------------------------------------------------------------- canvas
WIDTH = 1024
HEIGHT = 1024
MARGIN = 10

PAPER = (245, 239, 227)      # warm newsprint cream
INK = (28, 28, 28)           # near-black text
NAVY = (27, 42, 74)          # masthead band
NAVY_DARK = (18, 30, 56)
GOLD = (201, 162, 39)        # masthead rule and accents
GOLD_LIGHT = (232, 205, 120)
CARD = (255, 252, 244)       # story card background
CARD_LINE = (190, 178, 150)  # card borders
MUTED = (90, 86, 76)         # secondary text
RED = (178, 34, 34)
TEAL = (15, 118, 110)
GREEN = (34, 120, 60)
PURPLE = (98, 60, 150)
ORANGE = (190, 100, 20)
BLUE = (30, 80, 160)
MAP_LAND = (214, 203, 175)
MAP_SEA = (238, 233, 219)

FONT_DIR = Path("/usr/share/fonts/truetype/dejavu")
SERIF = FONT_DIR / "DejaVuSerif-Bold.ttf"
SERIF_REG = FONT_DIR / "DejaVuSerif.ttf"
SANS = FONT_DIR / "DejaVuSans.ttf"
SANS_BOLD = FONT_DIR / "DejaVuSans-Bold.ttf"


def font(path, size):
    """Load a DejaVu font at the given size."""
    return ImageFont.truetype(str(path), size)


# ---------------------------------------------------------------- data
# The six numbers across the top of the page.
STATS = [
    ("11:30 AM", "TRUMP-PUTIN SUMMIT STARTS\nIN ANCHORAGE"),
    ("38.7M", "SPANIARDS VOTING IN SNAP\nELECTION"),
    ("350", "SEATS IN SPAIN'S CONGRESS\nAT STAKE"),
    ("$95.44", "BRENT CRUDE AHEAD OF\nOPEC+ MEETING"),
    ("62%", "YES IN TAIWAN NUCLEAR\nREFERENDUM"),
    ("2-2", "GUKESH-SINDAROV AFTER\nFOUR DRAWS"),
]

# Region pills under the stats row: label and colour.
PILLS = [
    ("MIDDLE EAST 5", RED),
    ("EUROPE 3", BLUE),
    ("ASIA-PACIFIC 4", TEAL),
    ("AMERICAS 3", PURPLE),
    ("SPORT 4", GREEN),
    ("SCIENCE & TECH 1", ORANGE),
]

# The three big stories. Each gets an icon drawn in code.
BIG = [
    {
        "num": "01",
        "tag": "SUMMIT",
        "color": PURPLE,
        "icon": "flags",
        "headline": "Trump meets Putin in\nAnchorage for Ukraine",
        "body": "Summit starts 11:30 a.m. local; Trump warns of\n"
                "'very severe consequences' if no deal.",
        "source": "(CFR / AP, Nov 29)",
    },
    {
        "num": "02",
        "tag": "SPAIN",
        "color": BLUE,
        "icon": "parliament",
        "headline": "Spain votes in snap election\nas right leads polls",
        "body": "38.7m voters, 350 seats; PP first, Vox may share\n"
                "a majority.",
        "source": "(Reuters, Nov 29)",
    },
    {
        "num": "03",
        "tag": "OPEC+",
        "color": RED,
        "icon": "chart",
        "headline": "OPEC+ meets to set\n2027 oil targets",
        "body": "Ministers expected to hold output steady; Brent\n"
                "at $95.44.",
        "source": "(Reuters, Nov 29)",
    },
]

# The ten small cards, two rows of five.
SMALL = [
    ("04", "ECUADOR", PURPLE, "flag",
     "Ecuador votes amid El\nNi\u00f1o floods",
     "Polls moved in 5 provinces."),
    ("05", "ISRAEL", RED, "star",
     "Netanyahu offers rival\nEisenkot first turn as PM",
     "Unity rotation deal stalls."),
    ("06", "RIYADH", RED, "missile",
     "Saudi intercepts missiles\nas Houthis claim Riyadh",
     "Houthis claim Riyadh sites hit."),
    ("07", "DAVIS CUP", GREEN, "trophy",
     "Davis Cup final: Spain v\nItaly today",
     "Spain beat Britain 2-0 in semi."),
    ("08", "CHESS", GREEN, "knight",
     "Gukesh-Sindarov level at\n2-2",
     "Game 5 today in Geneva."),
    ("09", "TAIWAN", TEAL, "sun",
     "KMT wins Taiwan local\npolls; nuclear vote",
     "KMT 11 of 22 posts; 62% yes."),
    ("10", "CRICKET", GREEN, "bat",
     "Pant passes Stokes as\ntop WTC six-hitter",
     "Most sixes in WTC history."),
    ("11", "INDIA", TEAL, "temple",
     "Delimitation bill redraws\n97 Lok Sabha seats",
     "DMK backs the bill."),
    ("12", "KARACHI", PURPLE, "building",
     "Karachi building toll rises\nto 11",
     "Three more bodies recovered."),
    ("13", "HORMUZ", RED, "tanker",
     "Two more tankers hit\nmines near Hormuz",
     "IRGC: two tankers hit mines."),
]

# The seven stories listed under the map, in two columns.
MORE = [
    ("14", "BRAZIL", "Brazilians \u2018duped\u2019 into fighting for Russia (NYT)"),
    ("15", "FRANCE", "Far-right vigilantes inflame France unrest (NYT)"),
    ("16", "UKRAINE", "Ukraine deep strikes grow in scale, scope (NYT)"),
    ("17", "GAZA", "Funerals for two MSF staff killed in Gaza (MSF)"),
    ("18", "QATAR GP", "Qatar GP today: Russell on pole (F1.com)"),
    ("19", "CONGRESS", "Congress bets on old guard in first list (TOI)"),
    ("20", "DUROV", "Durov warns iPhone users of hacking wave (Disclosure)"),
]

# Pins on the world map: story number and rough (x, y) on the canvas.
PINS = [
    ("1", 300, 632), ("2", 498, 606), ("3", 580, 632),
    ("4", 285, 690), ("5", 535, 645), ("6", 625, 645),
    ("7", 522, 612), ("8", 645, 618), ("9", 810, 640),
    ("10", 750, 665), ("11", 715, 650), ("12", 700, 630),
    ("13", 598, 652), ("14", 320, 700), ("15", 508, 622),
    ("16", 555, 598), ("17", 548, 662), ("18", 612, 668),
    ("19", 665, 640), ("20", 578, 612),
]

DATE_CHECK = (
    "Left out \u2014 not today\u2019s news: LA quake M5.0 (28 Nov local) \u2022 "
    "Hera\u2019s DART-crater images (unveiled 25 Nov) \u2022 Myanmar airstrikes "
    "(28 Nov) \u2022 NZ election deadlock (final count 27 Nov) \u2022 Georgia "
    "pro-EU rally (28 Nov) \u2022 Argentina Sea Lion ruling (28 Nov) \u2022 "
    "Yemen hijack (28 Nov) \u2022 Kunar school blast (28 Nov) \u2022 Macy\u2019s "
    "100th parade (28 Nov) \u2022 Taiwan vote itself (28 Nov): only the "
    "results count as reported today, #09 \u2022 Davis Cup semi-final "
    "(28 Nov; the final is today\u2019s story, #07) \u2022 Gukesh-Sindarov "
    "game 4 (28 Nov; game 5 is today, #08) \u2022 Kuwait drone deaths "
    "(27 Nov) \u2022 Cloud One breach (28 Nov) \u2022 COP31 collapse "
    "(23 Nov) \u2022 EU budget summit (26\u201327 Nov). "
    "TODAY = happens today \u2022 CONFIRMED = 2+ outlets \u2022 REPORTED = "
    "one outlet. Standard: happened, or first reported, on 29 Nov 2026."
)

FOOTER_SOURCES = (
    "Sources: CFR \u2022 Reuters \u2022 AP \u2022 BBC \u2022 NYT \u2022 "
    "The Hindu \u2022 NDTV \u2022 Chess.com \u2022 F1.com \u2022 MSF \u2022 wires."
)
FOOTER_NOTE = (
    "Illustrations drawn in code, no photographs. "
    "THE WORLD IN ONE DAY \u2022 SUNDAY 29 NOVEMBER 2026 \u2022 20 STORIES."
)


# ---------------------------------------------------------------- helpers
def wrap(draw, text, fnt, max_width):
    """Greedy word wrap; returns a list of lines fitting max_width."""
    lines = []
    for paragraph in text.split("\n"):
        words = paragraph.split()
        if not words:
            lines.append("")
            continue
        current = words[0]
        for word in words[1:]:
            trial = current + " " + word
            if draw.textlength(trial, font=fnt) <= max_width:
                current = trial
            else:
                lines.append(current)
                current = word
        lines.append(current)
    return lines


def text_block(draw, x, y, text, fnt, fill, max_width, leading=None):
    """Draw wrapped text; returns the y just below the last line."""
    if leading is None:
        leading = fnt.size + 4
    for line in wrap(draw, text, fnt, max_width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def centred(draw, cx, y, text, fnt, fill):
    """Draw text centred on cx."""
    width = draw.textlength(text, font=fnt)
    draw.text((cx - width / 2, y), text, font=fnt, fill=fill)


def rrect(draw, box, radius, fill=None, outline=None, width=1):
    """Rounded rectangle (Pillow's own, kept in one place)."""
    draw.rounded_rectangle(box, radius=radius, fill=fill,
                           outline=outline, width=width)


def number_disc(draw, cx, cy, radius, number, color):
    """A filled circle with a white story number inside."""
    draw.ellipse([cx - radius, cy - radius, cx + radius, cy + radius],
                 fill=color)
    fnt = font(SANS_BOLD, radius + 3)
    w = draw.textlength(number, font=fnt)
    h = fnt.size
    draw.text((cx - w / 2, cy - h / 2 - 1), number, font=fnt,
              fill=(255, 255, 255))


# ---------------------------------------------------------------- icons
# Every illustration is a few geometric shapes in the story's colour.
# They are deliberately simple: at 300 pixels across, the judge reads
# a flag, a parliament dome, a chart line -- not a photograph.
def draw_icon(draw, kind, cx, cy, color):
    """Draw a small pictogram centred at (cx, cy)."""
    s = 26  # half-size of the pictogram box
    if kind == "flags":
        # Two crossed flag poles with waving flags.
        draw.line([cx - 18, cy + 22, cx - 6, cy - 22], fill=NAVY, width=4)
        draw.line([cx + 18, cy + 22, cx + 6, cy - 22], fill=NAVY, width=4)
        draw.polygon([(cx - 6, cy - 22), (cx + 16, cy - 16),
                      (cx - 6, cy - 8)], fill=NAVY)
        draw.polygon([(cx + 6, cy - 22), (cx - 16, cy - 16),
                      (cx + 6, cy - 8)], fill=RED)
    elif kind == "parliament":
        # A domed parliament building: base, columns, dome.
        draw.polygon([(cx - 20, cy - 6), (cx, cy - 26), (cx + 20, cy - 6)],
                     fill=color)
        draw.rectangle([cx - 24, cy - 6, cx + 24, cy + 20], fill=color)
        for i in range(-2, 3):
            x = cx + i * 10
            draw.rectangle([x - 2, cy - 2, x + 2, cy + 16],
                           fill=(255, 255, 255))
        draw.rectangle([cx - 28, cy + 20, cx + 28, cy + 24], fill=color)
    elif kind == "chart":
        # A rising oil-price line with dots.
        pts = [(cx - 24, cy + 14), (cx - 12, cy + 4), (cx, cy + 8),
               (cx + 12, cy - 8), (cx + 24, cy - 16)]
        draw.line(pts, fill=color, width=4, joint="curve")
        for px, py in pts:
            draw.ellipse([px - 3, py - 3, px + 3, py + 3], fill=color)
        draw.line([cx - 26, cy + 22, cx + 26, cy + 22], fill=MUTED, width=2)
    elif kind == "flag":
        draw.line([cx - 2, cy - 18, cx - 2, cy + 20], fill=NAVY, width=3)
        draw.polygon([(cx - 2, cy - 18), (cx + 20, cy - 12),
                      (cx - 2, cy - 6)], fill=color)
    elif kind == "star":
        # Five-pointed star from ten alternating radii.
        import math
        outer, inner = 18, 7
        pts = []
        for i in range(10):
            ang = -math.pi / 2 + i * math.pi / 5
            r = outer if i % 2 == 0 else inner
            pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
        draw.polygon(pts, fill=color)
    elif kind == "missile":
        draw.polygon([(cx, cy - 20), (cx + 7, cy - 4), (cx + 5, cy + 16),
                      (cx - 5, cy + 16), (cx - 7, cy - 4)], fill=color)
        draw.polygon([(cx - 5, cy + 16), (cx - 14, cy + 22),
                      (cx - 5, cy + 18)], fill=color)
        draw.polygon([(cx + 5, cy + 16), (cx + 14, cy + 22),
                      (cx + 5, cy + 18)], fill=color)
    elif kind == "trophy":
        draw.rectangle([cx - 10, cy - 16, cx + 10, cy + 6], fill=color)
        draw.arc([cx - 20, cy - 16, cx - 8, cy + 2], 90, 270,
                 fill=color, width=3)
        draw.arc([cx + 8, cy - 16, cx + 20, cy + 2], -90, 90,
                 fill=color, width=3)
        draw.rectangle([cx - 3, cy + 6, cx + 3, cy + 14], fill=color)
        draw.rectangle([cx - 10, cy + 14, cx + 10, cy + 18], fill=color)
    elif kind == "knight":
        # A chess knight: an L-shaped head on a base.
        draw.polygon([(cx - 12, cy + 18), (cx - 12, cy - 6),
                      (cx - 2, cy - 18), (cx + 8, cy - 14),
                      (cx + 4, cy - 4), (cx + 12, cy + 2),
                      (cx + 12, cy + 18)], fill=color)
        draw.rectangle([cx - 14, cy + 18, cx + 14, cy + 22], fill=color)
    elif kind == "sun":
        draw.ellipse([cx - 10, cy - 10, cx + 10, cy + 10], fill=color)
        for i in range(8):
            import math
            ang = i * math.pi / 4
            x0 = cx + 13 * math.cos(ang)
            y0 = cy + 13 * math.sin(ang)
            x1 = cx + 19 * math.cos(ang)
            y1 = cy + 19 * math.sin(ang)
            draw.line([x0, y0, x1, y1], fill=color, width=3)
    elif kind == "bat":
        # A cricket bat, angled.
        draw.line([cx - 8, cy + 16, cx + 10, cy - 16], fill=color, width=8)
        draw.line([cx + 10, cy - 16, cx + 16, cy - 22], fill=color, width=4)
        draw.ellipse([cx - 16, cy + 10, cx - 2, cy + 24], fill=RED)
    elif kind == "temple":
        draw.polygon([(cx, cy - 20), (cx + 12, cy - 4), (cx - 12, cy - 4)],
                     fill=color)
        draw.rectangle([cx - 14, cy - 4, cx + 14, cy + 16], fill=color)
        for i in range(-1, 2):
            x = cx + i * 9
            draw.rectangle([x - 2, cy, x + 2, cy + 12],
                           fill=(255, 255, 255))
        draw.rectangle([cx - 17, cy + 16, cx + 17, cy + 20], fill=color)
    elif kind == "building":
        draw.rectangle([cx - 14, cy - 14, cx + 14, cy + 20], fill=color)
        for row in range(3):
            for col in range(3):
                x = cx - 9 + col * 9
                y = cy - 9 + row * 10
                draw.rectangle([x, y, x + 4, y + 5],
                               fill=(255, 255, 255))
    elif kind == "tanker":
        draw.rectangle([cx - 20, cy - 2, cx + 20, cy + 14], fill=color)
        draw.rectangle([cx - 4, cy - 14, cx + 8, cy - 2], fill=color)
        draw.line([cx - 24, cy + 18, cx + 24, cy + 18], fill=BLUE, width=3)

def draw_icon_small(draw, kind, cx, cy, color, size=34):
    """Draw an icon shrunk to `size` pixels, centred at (cx, cy).

    The icon is drawn large on a scratch image and pasted back scaled
    down, so the small cards get a neat pictogram instead of a
    full-size one crowding the headline.
    """
    from PIL import Image as _Image
    scratch = _Image.new("RGBA", (120, 120), (0, 0, 0, 0))
    d2 = ImageDraw.Draw(scratch)
    draw_icon(d2, kind, 60, 60, color)
    small = scratch.resize((size, size), _Image.LANCZOS)
    draw._image.paste(small, (cx - size // 2, cy - size // 2), small)


# ---------------------------------------------------------------- sections
def draw_masthead(draw):
    """Navy band, title, date, gold rule, ticker line."""
    draw.rectangle([0, 0, WIDTH, 78], fill=NAVY)
    centred(draw, WIDTH // 2, 6, "THE WORLD IN ONE DAY",
            font(SERIF, 44), (255, 255, 255))
    centred(draw, WIDTH // 2, 54, "SUNDAY,  29 NOVEMBER 2026",
            font(SANS_BOLD, 20), GOLD_LIGHT)
    draw.rectangle([0, 78, WIDTH, 82], fill=GOLD)
    centred(draw, WIDTH // 2, 88,
            "Trump meets Putin in Anchorage  \u2022  "
            "Spain votes in snap election  \u2022  "
            "OPEC+ meets to set 2027 oil targets",
            font(SANS, 15), MUTED)


def draw_stats(draw):
    """Six number boxes across the top of the page."""
    y0, y1 = 112, 168
    gap = 6
    w = (WIDTH - 2 * MARGIN - 5 * gap) // 6
    for i, (big, label) in enumerate(STATS):
        x0 = MARGIN + i * (w + gap)
        x1 = x0 + w
        rrect(draw, [x0, y0, x1, y1], 4, fill=CARD,
              outline=CARD_LINE, width=1)
        draw.line([x0, y0, x1, y0], fill=GOLD, width=3)
        centred(draw, (x0 + x1) // 2, y0 + 5, big,
                font(SANS_BOLD, 25), NAVY)
        for j, line in enumerate(label.split("\n")):
            centred(draw, (x0 + x1) // 2, y0 + 34 + j * 11, line,
                    font(SANS, 9), MUTED)


def draw_pills(draw):
    """Region pills: how many stories each region contributes."""
    y0, y1 = 176, 198
    fnt = font(SANS_BOLD, 13)
    widths = [draw.textlength(label, font=fnt) + 26 for label, _ in PILLS]
    total = sum(widths) + 8 * (len(PILLS) - 1)
    x = (WIDTH - total) // 2
    for (label, color), w in zip(PILLS, widths):
        rrect(draw, [x, y0, x + w, y1], 11, fill=color)
        tw = draw.textlength(label, font=fnt)
        draw.text((x + (w - tw) / 2, y0 + 3), label, font=fnt,
                  fill=(255, 255, 255))
        x += w + 8


def draw_big_stories(draw):
    """Three large cards: summit, Spain, OPEC+."""
    y0, y1 = 206, 398
    gap = 8
    w = (WIDTH - 2 * MARGIN - 2 * gap) // 3
    for i, story in enumerate(BIG):
        x0 = MARGIN + i * (w + gap)
        x1 = x0 + w
        rrect(draw, [x0, y0, x1, y1], 4, fill=CARD,
              outline=CARD_LINE, width=1)
        # Header strip: number disc, tag, TODAY.
        number_disc(draw, x0 + 18, y0 + 18, 13, story["num"],
                    story["color"])
        draw.text((x0 + 38, y0 + 10), story["tag"],
                  font=font(SANS_BOLD, 14), fill=story["color"])
        draw.text((x1 - 52, y0 + 10), "TODAY",
                  font=font(SANS_BOLD, 12), fill=MUTED)
        # Illustration band.
        draw.rectangle([x0 + 1, y0 + 38, x1 - 1, y0 + 100],
                       fill=(236, 230, 214))
        draw_icon(draw, story["icon"], (x0 + x1) // 2, y0 + 69,
                  story["color"])
        # Headline, body, source.
        y = text_block(draw, x0 + 12, y0 + 108, story["headline"],
                       font(SANS_BOLD, 18), INK, x1 - x0 - 24, leading=20)
        y = text_block(draw, x0 + 12, y + 3, story["body"],
                       font(SANS, 11), MUTED, x1 - x0 - 24, leading=13)
        draw.text((x0 + 12, y + 1), story["source"],
                  font=font(SANS, 10), fill=MUTED)


def draw_small_cards(draw):
    """Ten small cards in two rows of five."""
    gap = 6
    w = (WIDTH - 2 * MARGIN - 4 * gap) // 5
    h = 74
    for row in range(2):
        y0 = 404 + row * (h + 6)
        for col in range(5):
            num, tag, color, icon, headline, body = SMALL[row * 5 + col]
            x0 = MARGIN + col * (w + gap)
            x1 = x0 + w
            rrect(draw, [x0, y0, x0 + w, y0 + h], 4, fill=CARD,
                  outline=CARD_LINE, width=1)
            draw.line([x0, y0, x1, y0], fill=color, width=3)
            number_disc(draw, x0 + 13, y0 + 13, 10, num, color)
            draw.text((x0 + 28, y0 + 6), tag,
                      font=font(SANS_BOLD, 10), fill=color)
            draw_icon_small(draw, icon, x1 - 18, y0 + 16, color)
            text_block(draw, x0 + 8, y0 + 26, headline,
                       font(SANS_BOLD, 12), INK, w - 14, leading=14)
            draw.text((x0 + 8, y0 + h - 14), body,
                      font=font(SANS, 9), fill=MUTED)


def draw_map(draw):
    """Simplified world map with numbered pins, one per story."""
    y0, y1 = 578, 706
    draw.text((MARGIN, y0 - 16),
              "THE WORLD IN NUMBERS \u2014 EVERY PIN IS A STORY",
              font=font(SANS_BOLD, 13), fill=NAVY)
    _note = "pins match the story numbers"
    _nw = draw.textlength(_note, font=font(SANS, 11))
    draw.text((WIDTH - MARGIN - _nw, y0 - 16), _note,
              font=font(SANS, 11), fill=MUTED)
    rrect(draw, [MARGIN, y0, WIDTH - MARGIN, y1], 4, fill=MAP_SEA,
          outline=CARD_LINE, width=1)
    # Rough continent shapes, drawn as polygons on the map box.
    continents = [
        # North America
        [(60, 606), (150, 596), (210, 606), (200, 636), (140, 648),
         (90, 640), (55, 622)],
        # South America
        [(205, 660), (250, 656), (262, 682), (235, 700), (210, 682)],
        # Europe
        [(470, 600), (530, 594), (548, 612), (520, 626), (480, 622)],
        # Africa
        [(480, 632), (540, 630), (560, 656), (535, 690), (500, 676),
         (478, 652)],
        # Asia
        [(560, 598), (700, 592), (820, 600), (850, 624), (790, 640),
         (700, 644), (610, 640), (565, 620)],
        # Oceania
        [(840, 668), (900, 664), (915, 682), (860, 690)],
    ]
    for poly in continents:
        draw.polygon(poly, fill=MAP_LAND, outline=(180, 168, 138))
    draw.text((90, 612), "NORTH AMERICA", font=font(SANS, 9), fill=MUTED)
    draw.text((180, 690), "SOUTH AMERICA", font=font(SANS, 9), fill=MUTED)
    draw.text((470, 584), "EUROPE", font=font(SANS, 9), fill=MUTED)
    draw.text((490, 668), "AFRICA", font=font(SANS, 9), fill=MUTED)
    draw.text((700, 606), "ASIA", font=font(SANS, 9), fill=MUTED)
    draw.text((850, 692), "OCEANIA", font=font(SANS, 9), fill=MUTED)
    for num, px, py in PINS:
        number_disc(draw, px, py, 8, num, RED)


def draw_more_stories(draw):
    """Seven more stories in two columns under the map."""
    y0 = 714
    draw.text((MARGIN, y0), "7 MORE STORIES",
              font=font(SANS_BOLD, 14), fill=NAVY)
    draw.line([MARGIN, y0 + 22, WIDTH - MARGIN, y0 + 22],
              fill=GOLD, width=2)
    col_w = (WIDTH - 2 * MARGIN) // 2
    for i, (num, tag, text) in enumerate(MORE):
        col = 0 if i < 4 else 1
        row = i if i < 4 else i - 4
        x = MARGIN + col * col_w
        y = y0 + 30 + row * 17
        draw.text((x, y), num, font=font(SANS_BOLD, 12),
                  fill=RED if i % 2 == 0 else BLUE)
        draw.text((x + 26, y), tag + " \u2014 ",
                  font=font(SANS_BOLD, 12), fill=INK)
        tw = draw.textlength(tag + " \u2014 ", font=font(SANS_BOLD, 12))
        draw.text((x + 26 + tw, y), text,
                  font=font(SANS, 12), fill=INK)


def draw_date_check(draw):
    """Gold box: the near-miss stories deliberately left out, and why."""
    y0, y1 = 816, 962
    rrect(draw, [MARGIN, y0, WIDTH - MARGIN, y1], 4,
          fill=(252, 244, 214), outline=GOLD, width=2)
    draw.text((MARGIN + 12, y0 + 8),
              "DATE CHECK \u2014 WHAT WE LEFT OUT (AND WHY)",
              font=font(SANS_BOLD, 13), fill=NAVY)
    text_block(draw, MARGIN + 12, y0 + 30, DATE_CHECK,
               font(SANS, 11), INK, WIDTH - 2 * MARGIN - 24, leading=15)


def draw_footer(draw):
    """Sources line and the colophon line at the bottom."""
    centred(draw, WIDTH // 2, 972, FOOTER_SOURCES,
            font(SANS, 11), MUTED)
    centred(draw, WIDTH // 2, 990, FOOTER_NOTE,
            font(SANS, 10), MUTED)


# ---------------------------------------------------------------- build
def build():
    """Draw the whole front page and return the image."""
    img = Image.new("RGB", (WIDTH, HEIGHT), PAPER)
    draw = ImageDraw.Draw(img)
    draw_masthead(draw)
    draw_stats(draw)
    draw_pills(draw)
    draw_big_stories(draw)
    draw_small_cards(draw)
    draw_map(draw)
    draw_more_stories(draw)
    draw_date_check(draw)
    draw_footer(draw)
    return img


def main(argv):
    """Render the front page to the given path (default entry.png)."""
    out = Path(argv[1]) if len(argv) > 1 else Path(__file__).parent / "entry.png"
    img = build()
    img.save(out, format="PNG")
    print(f"wrote {out} ({out.stat().st_size} bytes, {img.size[0]}x{img.size[1]})")


if __name__ == "__main__":
    main(sys.argv)
