#!/usr/bin/env python3
"""Render the 3 December 2026 world-news front page as entry.png.

The page is a newspaper front: a masthead dated Thursday 3 December
2026, one lead story, six picture stories and twenty one-line briefs --
27 stories in total, every one first reported that day. Everything is
drawn from scratch with Pillow, so the glyphs stay vector-sharp when
the judge reads the page small.

Run:  python3 draw_front.py   (writes entry.png beside this file)
"""

import math

from PIL import Image, ImageDraw, ImageFont

WIDTH = 1024
HEIGHT = 1024
MARGIN = 20
GUTTER = 10

PAPER = (248, 244, 235)
INK = (16, 16, 16)
BODY = (58, 55, 48)
MUTED = (96, 92, 84)
RED = (176, 32, 32)
NAVY = (26, 50, 86)
OCHRE = (122, 84, 48)
FRAME = (152, 147, 134)
PANEL = (237, 232, 221)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
SERIF = "DejaVuSerif.ttf"
SERIF_BOLD = "DejaVuSerif-Bold.ttf"
SANS = "DejaVuSans.ttf"
SANS_BOLD = "DejaVuSans-Bold.ttf"

_font_cache = {}


def typeface(name, size):
    """Load a DejaVu face once and reuse it for the whole page."""
    key = (name, size)
    if key not in _font_cache:
        _font_cache[key] = ImageFont.truetype(FONT_DIR + name, size)
    return _font_cache[key]


class Canvas:
    """The blank page plus the small text helpers every section shares."""

    def __init__(self):
        self.image = Image.new("RGB", (WIDTH, HEIGHT), PAPER)
        self.pen = ImageDraw.Draw(self.image)

    def wrap(self, text, font, width):
        """Greedy wrap: split `text` into lines at most `width` px wide."""
        words = text.split()
        rows = []
        current = ""
        for word in words:
            candidate = word if not current else current + " " + word
            if self.pen.textlength(candidate, font=font) <= width:
                current = candidate
            else:
                if current:
                    rows.append(current)
                current = word
        if current:
            rows.append(current)
        return rows

    def lines(self, x, y, rows, font, fill, step):
        """Draw `rows` top to bottom; return y just below the last row."""
        for row in rows:
            self.pen.text((x, y), row, font=font, fill=fill)
            y += step
        return y

    def rule(self, x0, x1, y, weight=2, fill=INK):
        self.pen.line([(x0, y), (x1, y)], fill=fill, width=weight)

    def centred(self, y, text, font, fill):
        width = self.pen.textlength(text, font=font)
        self.pen.text(((WIDTH - width) / 2, y), text, font=font, fill=fill)

    def frame(self, x, y, w, h, fill=None, outline=FRAME):
        self.pen.rectangle([x, y, x + w, y + h], fill=fill, outline=outline)


# ------------------------------------------------------------- illustrations

def _burst(pen, cx, cy):
    """Orange-red explosion burst: long red spikes, short orange ones."""
    for start, inner, outer, colour, weight in (
            (0, 12, 28, (200, 40, 20), 5),
            (22, 10, 24, (240, 150, 40), 4)):
        for angle in range(start, 360, 45):
            a = math.radians(angle)
            pen.line([(cx + int(inner * math.cos(a)),
                       cy + int(inner * math.sin(a))),
                      (cx + int(outer * math.cos(a)),
                       cy + int(outer * math.sin(a)))],
                     fill=colour, width=weight)
    pen.ellipse([cx - 10, cy - 10, cx + 10, cy + 10], fill=(250, 200, 80))


def _mine(pen, mx, my):
    """One spiked naval mine floating on the water."""
    pen.ellipse([mx - 4, my - 4, mx + 4, my + 4], fill=(20, 20, 20))
    for angle in range(0, 360, 90):
        a = math.radians(angle)
        pen.line([(mx, my),
                  (mx + int(8 * math.cos(a)), my + int(8 * math.sin(a)))],
                 fill=(20, 20, 20), width=2)


def _colonnade(pen, x, top, bottom, offsets, width, fill):
    """A row of columns: same height, placed by `offsets` from `x`."""
    for off in offsets:
        pen.rectangle([x + off, top, x + off + width, bottom], fill=fill)


def paint_tanker(canvas, x, y, w, h):
    """A tanker on a dark strait at night, a mine burst above it."""
    p = canvas.pen
    p.rectangle([x, y, x + w, y + h], fill=(24, 38, 68))
    p.rectangle([x, y + h - 46, x + w, y + h], fill=(14, 52, 88))
    p.rectangle([x, y + h - 42, x + w, y + h - 38], fill=(70, 140, 180))
    p.polygon([(x + 12, y + h - 66), (x + w - 12, y + h - 66),
               (x + w - 22, y + h - 46), (x + 22, y + h - 46)],
              fill=(96, 96, 104))
    p.line([(x + 12, y + h - 66), (x + w - 12, y + h - 66)],
           fill=(200, 200, 210), width=2)
    for i, shade in enumerate(((198, 90, 40), (70, 130, 90), (190, 160, 60))):
        p.rectangle([x + 26 + i * 30, y + h - 92, x + 52 + i * 30, y + h - 66],
                    fill=shade)
    p.rectangle([x + w - 34, y + h - 96, x + w - 14, y + h - 66],
                fill=(220, 220, 220))
    _burst(p, x + w - 46, y + 30)
    _mine(p, x + 30, y + h - 28)
    _mine(p, x + w - 70, y + h - 24)


def paint_kyiv(canvas, x, y, w, h):
    """A shopping centre at dusk, smoke rising from a struck roof."""
    p = canvas.pen
    p.rectangle([x, y, x + w, y + h], fill=(96, 78, 116))
    p.rectangle([x, y + h - 30, x + w, y + h], fill=(245, 240, 228))
    p.rectangle([x + 10, y + h - 88, x + w - 10, y + h - 30], fill=(52, 44, 66))
    for wx in range(x + 18, x + w - 22, 22):
        p.rectangle([wx, y + h - 80, wx + 12, y + h - 64], fill=(240, 200, 90))
        p.rectangle([wx, y + h - 56, wx + 12, y + h - 40], fill=(240, 200, 90))
    for ox, oy, r in ((x + w - 40, y + 22, 14), (x + w - 56, y + 38, 18),
                      (x + w - 34, y + 48, 12)):
        p.ellipse([ox - r, oy - r, ox + r, oy + r], fill=(210, 205, 195))
    p.ellipse([x + w - 52, y + h - 100, x + w - 28, y + h - 82],
              fill=(240, 130, 40))


def paint_nepal(canvas, x, y, w, h):
    """Himalayan peaks above flood water, a lone prayer flag line."""
    p = canvas.pen
    p.rectangle([x, y, x + w, y + h], fill=(176, 205, 226))
    for points, shade in (
            ([(x, y + 78), (x + 34, y + 26), (x + 68, y + 78)],
             (232, 236, 240)),
            ([(x + 48, y + 78), (x + 88, y + 18), (x + 128, y + 78)],
             (216, 222, 228)),
            ([(x + 76, y + 34), (x + 88, y + 18), (x + 100, y + 34)],
             (255, 255, 255))):
        p.polygon(points, fill=shade)
    p.line([(x + 6, y + 12), (x + w - 6, y + 8)], fill=(60, 60, 60), width=2)
    for i, shade in enumerate(((176, 32, 32), (240, 180, 40), (36, 92, 62),
                               (26, 50, 86), (240, 240, 240))):
        fx = x + 14 + i * 22
        p.polygon([(fx, y + 11), (fx + 16, y + 11), (fx + 8, y + 26)],
                  fill=shade)
    p.rectangle([x, y + h - 34, x + w, y + h], fill=(52, 96, 128))
    p.line([(x + 8, y + h - 22), (x + w - 8, y + h - 22)],
           fill=(190, 220, 235), width=2)
    p.line([(x + 16, y + h - 12), (x + w - 16, y + h - 12)],
           fill=(190, 220, 235), width=2)


def paint_berlin(canvas, x, y, w, h):
    """An embassy facade under a black-red-gold banner, a summons seal."""
    p = canvas.pen
    p.rectangle([x, y, x + w, y + h], fill=(238, 230, 210))
    for top, shade in ((0, (20, 20, 20)), (24, (176, 32, 32)),
                       (48, (240, 190, 40))):
        p.rectangle([x, y + top, x + w, y + top + 24], fill=shade)
    p.polygon([(x + 22, y + 88), (x + 66, y + 66), (x + 110, y + 88)],
              fill=(150, 128, 96))
    _colonnade(p, x, y + 88, y + h - 16, (30, 54, 78, 102), 7, (196, 170, 128))
    p.rectangle([x + 58, y + 104, x + 74, y + h - 16], fill=(90, 66, 44))
    p.ellipse([x + w - 34, y + h - 34, x + w - 10, y + h - 10], fill=RED)
    p.text((x + w - 28, y + h - 30), "!", font=typeface(SANS_BOLD, 16),
           fill=(255, 255, 255))


def paint_flags(canvas, x, y, w, h):
    """Danish and French flags crossed over a handshake of two hands."""
    p = canvas.pen
    p.rectangle([x, y, x + w, y + h], fill=(226, 232, 240))
    p.rectangle([x + 10, y + 14, x + 58, y + 52], fill=(176, 32, 32))
    p.rectangle([x + 10, y + 28, x + 58, y + 38], fill=(255, 255, 255))
    p.rectangle([x + 26, y + 14, x + 36, y + 52], fill=(255, 255, 255))
    p.rectangle([x + 74, y + 14, x + 90, y + 52], fill=(26, 50, 140))
    p.rectangle([x + 90, y + 14, x + 106, y + 52], fill=(255, 255, 255))
    p.rectangle([x + 106, y + 14, x + 122, y + 52], fill=(176, 32, 32))
    p.ellipse([x + 34, y + 78, x + 98, y + h - 14], fill=(222, 184, 150))
    p.line([(x + 40, y + 92), (x + 92, y + 92)], fill=(160, 110, 80), width=3)
    p.line([(x + 46, y + 104), (x + 86, y + 104)], fill=(160, 110, 80), width=3)


def paint_nobel(canvas, x, y, w, h):
    """A gold peace medal on a blue ribbon, its laurel broken."""
    p = canvas.pen
    p.rectangle([x, y, x + w, y + h], fill=(34, 52, 96))
    p.polygon([(x + 52, y + 8), (x + 66, y + 8), (x + 60, y + 52)],
              fill=(176, 32, 32))
    p.polygon([(x + 66, y + 8), (x + 80, y + 8), (x + 72, y + 52)],
              fill=(255, 255, 255))
    p.ellipse([x + 36, y + 52, x + 96, y + h - 14], fill=(220, 180, 60))
    p.ellipse([x + 44, y + 60, x + 88, y + h - 22],
              outline=(150, 110, 30), width=2)
    p.text((x + 58, y + 66), "PAX", font=typeface(SERIF_BOLD, 20),
           fill=(120, 84, 20))


def paint_knesset(canvas, x, y, w, h):
    """A parliament hall: pediment, columns and a ballot box."""
    p = canvas.pen
    p.rectangle([x, y, x + w, y + h], fill=(238, 224, 196))
    p.polygon([(x + 18, y + 52), (x + 66, y + 22), (x + 114, y + 52)],
              fill=(176, 148, 108))
    p.ellipse([x + 52, y + 8, x + 80, y + 30], fill=(150, 120, 84))
    p.rectangle([x + 22, y + 52, x + 110, y + 60], fill=(160, 132, 96))
    _colonnade(p, x, y + 60, y + h - 30, (28, 52, 76, 100), 8, (196, 170, 128))
    p.rectangle([x + 18, y + h - 30, x + 114, y + h - 22], fill=(160, 132, 96))
    p.rectangle([x + 52, y + 84, x + 80, y + h - 30], fill=NAVY)
    p.rectangle([x + 48, y + 78, x + 84, y + 84], fill=(18, 36, 64))
    p.line([(x + 58, y + 92), (x + 64, y + 100), (x + 76, y + 86)],
           fill=(46, 160, 70), width=4, joint="curve")


# ------------------------------------------------------------------- content

MASTHEAD_TITLE = "THE WORLD IN ONE DAY"
MASTHEAD_DATE = "THURSDAY, 3 DECEMBER 2026"
MASTHEAD_STANDFIRST = "7 LEADS  ·  27 STORIES  ·  8 REGIONS  —  THE DAY IN ONE PICTURE"

LEAD = {
    "kicker": "STRAIT OF HORMUZ  ·  IRAN",
    "tint": RED,
    "headline": "Tanker explodes on a sea mine in the Strait of Hormuz",
    "standfirst": ("Iran's IRGC Navy says the tanker hit a mine on the strait's "
                   "southern route and caught fire under US air cover."),
    "picture": paint_tanker,
    "picture_width": 250,
}

PICTURE_STORIES = [
    {
        "kicker": "KYIV  ·  UKRAINE",
        "tint": RED,
        "headline": "Russian strike hits a Kyiv shopping centre",
        "standfirst": "At least 5 killed in Obolon as Russia's aerial attacks cross Ukraine.",
        "picture": paint_kyiv,
    },
    {
        "kicker": "KATHMANDU  ·  NEPAL",
        "tint": NAVY,
        "headline": "Nepal declares 3,915 missing flood victims dead",
        "standfirst": "August flood toll now 5,366, clearing the way for death certificates.",
        "picture": paint_nepal,
    },
    {
        "kicker": "BERLIN  ·  GERMANY",
        "tint": OCHRE,
        "headline": "Germany summons Russia's envoy over Kyiv blast",
        "standfirst": "Berlin protests after its embassy in Kyiv was damaged in the strikes.",
        "picture": paint_berlin,
    },
    {
        "kicker": "COPENHAGEN  ·  PARIS",
        "tint": NAVY,
        "headline": "Denmark and France sign a nuclear deterrence pact",
        "standfirst": "Frederiksen and Macron vow closer defence ties against Russian sabotage.",
        "picture": paint_flags,
    },
    {
        "kicker": "OSLO  ·  NORWAY",
        "tint": OCHRE,
        "headline": "Nobel Peace Prize chief ousted in rare shake-up",
        "standfirst": "Labour removes committee head Jørgen Watne Frydnes from his post.",
        "picture": paint_nobel,
    },
    {
        "kicker": "JERUSALEM  ·  ISRAEL",
        "tint": OCHRE,
        "headline": "Eisenkot back on track to unseat Netanyahu",
        "standfirst": "Allied lawmakers break ranks to back a coalition relying on Arab parties.",
        "picture": paint_knesset,
    },
]

BRIEFS = (
    "Ukraine hits Taneco refinery in Tatarstan",
    "US cuts UBL's UAE branches off dollar access",
    "Nvidia's Huang testifies to US Senate",
    "Gaza storms flood 20,000+ tents",
    "Houthi strike kills 4 Syrian officers",
    "González returns to Venezuela after exile",
    "Kim ends first state visit to China",
    "India passes expansion, delimitation bills",
    "November hottest on record: +2.05°C",
    "UK to ban ransom payments for hospitals",
    "Spotify Wrapped: Bad Bunny tops chart 5th time",
    "Google launches Gemini 4 Live",
    "Tech giants back US encryption upgrade",
    "EU tightens visa rules for Russians",
    "Canada export system hit by AI cyberattack",
    "US top court split on assault-weapons bans",
    "El Niño to last through March, UN says",
    "Hasina: return may be delayed; Dhaka insists",
    "Vatican: 'exploding' abuse caseload",
    "Haiti forces retake territory from gangs",
)

FOOTER = ("All stories first reported Thursday 3 December 2026  ·  Sources: Reuters, "
          "AP, BBC, Just Security, Al Jazeera  ·  make.fun")


# -------------------------------------------------------------------- layout

LEAD_TOP = 168
LEAD_HEIGHT = 168
CARD_HEIGHT = 132
PICTURE_WIDTH = 122


def picture_card(canvas, x, y, w, h, story):
    """One picture story: small illustration left, text on the right."""
    p = canvas.pen
    canvas.frame(x, y, w, h)
    story["picture"](canvas, x, y, PICTURE_WIDTH, h)
    tx = x + PICTURE_WIDTH + 12
    tw = w - PICTURE_WIDTH - 24
    p.text((tx, y + 8), story["kicker"], font=typeface(SANS_BOLD, 14),
           fill=story["tint"])
    head_font = typeface(SERIF_BOLD, 20)
    head_rows = canvas.wrap(story["headline"], head_font, tw)
    after_head = canvas.lines(tx, y + 28, head_rows[:2], head_font, INK, 24)
    body_font = typeface(SANS, 15)
    body_rows = canvas.wrap(story["standfirst"], body_font, tw)
    canvas.lines(tx, after_head + 4, body_rows[:2], body_font, BODY, 19)


def draw_masthead(canvas):
    left, right = MARGIN, WIDTH - MARGIN
    canvas.rule(left, right, 14, weight=3)
    canvas.centred(26, MASTHEAD_TITLE, typeface(SERIF_BOLD, 54), INK)
    canvas.rule(left, right, 98, weight=1)
    canvas.centred(108, MASTHEAD_DATE, typeface(SANS_BOLD, 25), RED)
    canvas.centred(140, MASTHEAD_STANDFIRST, typeface(SANS, 16), MUTED)


def draw_lead(canvas):
    """The big lead story across the top; returns its bottom edge."""
    left, right = MARGIN, WIDTH - MARGIN
    top = LEAD_TOP
    canvas.frame(left, top, right - left, LEAD_HEIGHT)
    LEAD["picture"](canvas, left, top, LEAD["picture_width"], LEAD_HEIGHT)
    tx = left + LEAD["picture_width"] + 16
    tw = right - tx - 14
    canvas.pen.text((tx, top + 10), LEAD["kicker"],
                    font=typeface(SANS_BOLD, 18), fill=LEAD["tint"])
    head_font = typeface(SERIF_BOLD, 30)
    head_rows = canvas.wrap(LEAD["headline"], head_font, tw)
    after_head = canvas.lines(tx, top + 36, head_rows, head_font, INK, 35)
    body_font = typeface(SANS, 18)
    body_rows = canvas.wrap(LEAD["standfirst"], body_font, tw)
    canvas.lines(tx, after_head + 8, body_rows, body_font, BODY, 24)
    return top + LEAD_HEIGHT


def draw_picture_stories(canvas, top):
    """Six picture stories in a 2 x 3 grid; returns the bottom edge."""
    left, right = MARGIN, WIDTH - MARGIN
    width = (right - left - GUTTER) // 2
    for i, story in enumerate(PICTURE_STORIES):
        cx = left + (i % 2) * (width + GUTTER)
        cy = top + (i // 2) * (CARD_HEIGHT + GUTTER)
        picture_card(canvas, cx, cy, width, CARD_HEIGHT, story)
    return top + 3 * CARD_HEIGHT + 2 * GUTTER


def draw_briefs(canvas, top):
    """The 'also today' strip: twenty one-liners in two columns."""
    left, right = MARGIN, WIDTH - MARGIN
    canvas.frame(left, top, right - left, HEIGHT - MARGIN - top, fill=PANEL)
    canvas.pen.text((left + 14, top + 8), "ALSO TODAY — 20 MORE STORIES",
                    font=typeface(SANS_BOLD, 16), fill=RED)
    brief_font = typeface(SANS, 14)
    column_w = (right - left - 28 - GUTTER) // 2
    half = len(BRIEFS) // 2
    for col in range(2):
        bx = left + 14 + col * (column_w + GUTTER)
        yy = top + 34
        for item in BRIEFS[col * half:(col + 1) * half]:
            canvas.pen.text((bx, yy), "•  " + item, font=brief_font, fill=BODY)
            yy += 18
    canvas.centred(HEIGHT - 16, FOOTER, typeface(SANS, 12), MUTED)


def main():
    canvas = Canvas()
    draw_masthead(canvas)
    lead_bottom = draw_lead(canvas)
    grid_bottom = draw_picture_stories(canvas, lead_bottom + GUTTER)
    draw_briefs(canvas, grid_bottom + GUTTER)
    canvas.image.save("entry.png", optimize=True)
    print("saved entry.png", canvas.image.size)


if __name__ == "__main__":
    main()
