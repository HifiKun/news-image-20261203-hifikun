#!/usr/bin/env python3
"""Draw the 3 December 2026 world-news front page (entry.png).

A newspaper front page: masthead with the date, one lead story, six
picture stories and twenty one-line briefs -- 27 stories from Thursday
3 December 2026, all first reported that day. Drawn from scratch with
Pillow; every glyph is vector text, so it stays legible when the judge
reads it small. Run: python3 draw_front.py  (writes entry.png beside it)
"""

import math

from PIL import Image, ImageDraw, ImageFont

PAGE = (1024, 1024)
EDGE = 20                     # page margin
GAP = 10                      # gap between cards

PAPER = (248, 244, 235)
INK = (16, 16, 16)
SOFT = (58, 55, 48)
FAINT = (96, 92, 84)
RED = (176, 32, 32)
NAVY = (26, 50, 86)
GREEN = (36, 92, 62)
BROWN = (122, 84, 48)
CARD_LINE = (152, 147, 134)
STRIP = (237, 232, 221)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
SERIF_BOLD = FONT_DIR + "DejaVuSerif-Bold.ttf"
SERIF = FONT_DIR + "DejaVuSerif.ttf"
SANS_BOLD = FONT_DIR + "DejaVuSans-Bold.ttf"
SANS = FONT_DIR + "DejaVuSans.ttf"


def face(path, size):
    return ImageFont.truetype(path, size)


def fit_text(draw, text, fnt, width):
    """Greedy wrap of `text` into lines no wider than `width` pixels."""
    words = text.split()
    lines = []
    current = ""
    for word in words:
        trial = word if not current else current + " " + word
        if draw.textlength(trial, font=fnt) <= width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def para(draw, x, y, lines, fnt, fill, step):
    """Draw lines top to bottom; return the y just below the last one."""
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += step
    return y


def hline(draw, x0, x1, y, weight=2, fill=INK):
    draw.line([(x0, y), (x1, y)], fill=fill, width=weight)


def centre(draw, y, text, fnt, fill):
    w = draw.textlength(text, font=fnt)
    draw.text(((PAGE[0] - w) / 2, y), text, font=fnt, fill=fill)


# ------------------------------------------------------------------ pictures
def art_tanker(d, x, y, w, h):
    """A tanker on a dark strait at night, a mine burst above it."""
    d.rectangle([x, y, x + w, y + h], fill=(24, 38, 68))
    d.rectangle([x, y + h - 46, x + w, y + h], fill=(14, 52, 88))
    d.rectangle([x, y + h - 42, x + w, y + h - 38], fill=(70, 140, 180))
    # hull + containers
    d.polygon([(x + 12, y + h - 66), (x + w - 12, y + h - 66),
               (x + w - 22, y + h - 46), (x + 22, y + h - 46)], fill=(96, 96, 104))
    d.line([(x + 12, y + h - 66), (x + w - 12, y + h - 66)], fill=(200, 200, 210), width=2)
    for i, col in enumerate(((198, 90, 40), (70, 130, 90), (190, 160, 60))):
        d.rectangle([x + 26 + i * 30, y + h - 92, x + 52 + i * 30, y + h - 66], fill=col)
    d.rectangle([x + w - 34, y + h - 96, x + w - 14, y + h - 66], fill=(220, 220, 220))
    # explosion burst top right: orange core, red outer spikes
    bx, by = x + w - 46, y + 30
    for ang in range(0, 360, 45):
        a = math.radians(ang)
        d.line([(bx + int(12 * math.cos(a)), by + int(12 * math.sin(a))),
                (bx + int(28 * math.cos(a)), by + int(28 * math.sin(a)))],
               fill=(200, 40, 20), width=5)
    for ang in range(22, 360, 45):
        a = math.radians(ang)
        d.line([(bx + int(10 * math.cos(a)), by + int(10 * math.sin(a))),
                (bx + int(24 * math.cos(a)), by + int(24 * math.sin(a)))],
               fill=(240, 150, 40), width=4)
    d.ellipse([bx - 10, by - 10, bx + 10, by + 10], fill=(250, 200, 80))
    # spiked mines floating on the water
    for mx, my in ((x + 30, y + h - 28), (x + w - 70, y + h - 24)):
        d.ellipse([mx - 4, my - 4, mx + 4, my + 4], fill=(20, 20, 20))
        for ang in range(0, 360, 90):
            a = math.radians(ang)
            d.line([(mx, my), (mx + int(8 * math.cos(a)), my + int(8 * math.sin(a)))],
                   fill=(20, 20, 20), width=2)


def art_kyiv(d, x, y, w, h):
    """A shopping centre at dusk, smoke rising from a struck roof."""
    d.rectangle([x, y, x + w, y + h], fill=(96, 78, 116))
    d.rectangle([x, y + h - 30, x + w, y + h], fill=(245, 240, 228))
    # mall block with lit windows
    d.rectangle([x + 10, y + h - 88, x + w - 10, y + h - 30], fill=(52, 44, 66))
    for wx in range(x + 18, x + w - 22, 22):
        d.rectangle([wx, y + h - 80, wx + 12, y + h - 64], fill=(240, 200, 90))
        d.rectangle([wx, y + h - 56, wx + 12, y + h - 40], fill=(240, 200, 90))
    # smoke curling from the roof
    for ox, oy, r in ((x + w - 40, y + 22, 14), (x + w - 56, y + 38, 18),
                      (x + w - 34, y + 48, 12)):
        d.ellipse([ox - r, oy - r, ox + r, oy + r], fill=(210, 205, 195))
    # orange glow where the roof was hit
    d.ellipse([x + w - 52, y + h - 100, x + w - 28, y + h - 82], fill=(240, 130, 40))


def art_nepal(d, x, y, w, h):
    """Himalayan peaks above flood water, a lone prayer flag line."""
    d.rectangle([x, y, x + w, y + h], fill=(176, 205, 226))
    # snow peaks
    d.polygon([(x, y + 78), (x + 34, y + 26), (x + 68, y + 78)], fill=(232, 236, 240))
    d.polygon([(x + 48, y + 78), (x + 88, y + 18), (x + 128, y + 78)], fill=(216, 222, 228))
    d.polygon([(x + 76, y + 34), (x + 88, y + 18), (x + 100, y + 34)], fill=(255, 255, 255))
    # flag line
    d.line([(x + 6, y + 12), (x + w - 6, y + 8)], fill=(60, 60, 60), width=2)
    for i, col in enumerate(((176, 32, 32), (240, 180, 40), (36, 92, 62),
                             (26, 50, 86), (240, 240, 240))):
        fx = x + 14 + i * 22
        d.polygon([(fx, y + 11), (fx + 16, y + 11), (fx + 8, y + 26)], fill=col)
    # flood water at the bottom
    d.rectangle([x, y + h - 34, x + w, y + h], fill=(52, 96, 128))
    d.line([(x + 8, y + h - 22), (x + w - 8, y + h - 22)], fill=(190, 220, 235), width=2)
    d.line([(x + 16, y + h - 12), (x + w - 16, y + h - 12)], fill=(190, 220, 235), width=2)


def art_berlin(d, x, y, w, h):
    """An embassy facade under a black-red-gold banner, a summons seal."""
    d.rectangle([x, y, x + w, y + h], fill=(238, 230, 210))
    d.rectangle([x, y, x + w, y + 24], fill=(20, 20, 20))
    d.rectangle([x, y + 24, x + w, y + 48], fill=(176, 32, 32))
    d.rectangle([x, y + 48, x + w, y + 72], fill=(240, 190, 40))
    # embassy: pediment, columns, door
    d.polygon([(x + 22, y + 88), (x + 66, y + 66), (x + 110, y + 88)], fill=(150, 128, 96))
    for cx in (30, 54, 78, 102):
        d.rectangle([x + cx, y + 88, x + cx + 7, y + h - 16], fill=(196, 170, 128))
    d.rectangle([x + 58, y + 104, x + 74, y + h - 16], fill=(90, 66, 44))
    # red seal bottom right
    d.ellipse([x + w - 34, y + h - 34, x + w - 10, y + h - 10], fill=RED)
    d.text((x + w - 28, y + h - 30), "!", font=face(SANS_BOLD, 16), fill=(255, 255, 255))


def art_flags(d, x, y, w, h):
    """Danish and French flags crossed over a handshake of two hands."""
    d.rectangle([x, y, x + w, y + h], fill=(226, 232, 240))
    # Denmark: red with white cross
    d.rectangle([x + 10, y + 14, x + 58, y + 52], fill=(176, 32, 32))
    d.rectangle([x + 10, y + 28, x + 58, y + 38], fill=(255, 255, 255))
    d.rectangle([x + 26, y + 14, x + 36, y + 52], fill=(255, 255, 255))
    # France: blue-white-red vertical
    d.rectangle([x + 74, y + 14, x + 90, y + 52], fill=(26, 50, 140))
    d.rectangle([x + 90, y + 14, x + 106, y + 52], fill=(255, 255, 255))
    d.rectangle([x + 106, y + 14, x + 122, y + 52], fill=(176, 32, 32))
    # handshake: two clasped hands, simplified
    d.ellipse([x + 34, y + 78, x + 98, y + h - 14], fill=(222, 184, 150))
    d.line([(x + 40, y + 92), (x + 92, y + 92)], fill=(160, 110, 80), width=3)
    d.line([(x + 46, y + 104), (x + 86, y + 104)], fill=(160, 110, 80), width=3)


def art_nobel(d, x, y, w, h):
    """A gold peace medal on a blue ribbon, its laurel broken."""
    d.rectangle([x, y, x + w, y + h], fill=(34, 52, 96))
    # ribbon
    d.polygon([(x + 52, y + 8), (x + 66, y + 8), (x + 60, y + 52)], fill=(176, 32, 32))
    d.polygon([(x + 66, y + 8), (x + 80, y + 8), (x + 72, y + 52)], fill=(255, 255, 255))
    # medal
    d.ellipse([x + 36, y + 52, x + 96, y + h - 14], fill=(220, 180, 60))
    d.ellipse([x + 44, y + 60, x + 88, y + h - 22], outline=(150, 110, 30), width=2)
    d.text((x + 58, y + 66), "PAX", font=face(SERIF_BOLD, 20), fill=(120, 84, 20))


def art_knesset(d, x, y, w, h):
    """A parliament hall: pediment, columns and a ballot box."""
    d.rectangle([x, y, x + w, y + h], fill=(238, 224, 196))
    d.polygon([(x + 18, y + 52), (x + 66, y + 22), (x + 114, y + 52)], fill=(176, 148, 108))
    d.ellipse([x + 52, y + 8, x + 80, y + 30], fill=(150, 120, 84))
    d.rectangle([x + 22, y + 52, x + 110, y + 60], fill=(160, 132, 96))
    for cx in (28, 52, 76, 100):
        d.rectangle([x + cx, y + 60, x + cx + 8, y + h - 30], fill=(196, 170, 128))
    d.rectangle([x + 18, y + h - 30, x + 114, y + h - 22], fill=(160, 132, 96))
    # ballot box in front
    d.rectangle([x + 52, y + 84, x + 80, y + h - 30], fill=NAVY)
    d.rectangle([x + 48, y + 78, x + 84, y + 84], fill=(18, 36, 64))
    d.line([(x + 58, y + 92), (x + 64, y + 100), (x + 76, y + 86)],
           fill=(46, 160, 70), width=4, joint="curve")


# ------------------------------------------------------------------ cards
def story_card(d, x, y, w, h, art, tag, tint, head, body):
    d.rectangle([x, y, x + w, y + h], outline=CARD_LINE, width=1)
    pic_w = 122
    art(d, x, y, pic_w, h)
    tx = x + pic_w + 12
    tw = w - pic_w - 24
    d.text((tx, y + 8), tag, font=face(SANS_BOLD, 14), fill=tint)
    lines = fit_text(d, head, face(SERIF_BOLD, 20), tw)
    yy = para(d, tx, y + 28, lines[:2], face(SERIF_BOLD, 20), INK, 24)
    blines = fit_text(d, body, face(SANS, 15), tw)
    para(d, tx, yy + 4, blines[:2], face(SANS, 15), SOFT, 19)


def main():
    img = Image.new("RGB", PAGE, PAPER)
    d = ImageDraw.Draw(img)
    left, right = EDGE, PAGE[0] - EDGE

    # ---- masthead
    hline(d, left, right, 14, 3)
    centre(d, 26, "THE WORLD IN ONE DAY", face(SERIF_BOLD, 54), INK)
    hline(d, left, right, 98, 1)
    centre(d, 108, "THURSDAY, 3 DECEMBER 2026", face(SANS_BOLD, 25), RED)
    centre(d, 140, "7 LEADS  ·  27 STORIES  ·  8 REGIONS  —  THE DAY IN ONE PICTURE",
           face(SANS, 16), FAINT)

    # ---- lead story: Hormuz tanker mine
    ly, lh = 168, 168
    d.rectangle([left, ly, right, ly + lh], outline=CARD_LINE, width=1)
    art_tanker(d, left, ly, 250, lh)
    tx = left + 250 + 16
    tw = right - tx - 14
    d.text((tx, ly + 10), "STRAIT OF HORMUZ  ·  IRAN", font=face(SANS_BOLD, 18), fill=RED)
    head = "Tanker explodes on a sea mine in the Strait of Hormuz"
    hlines = fit_text(d, head, face(SERIF_BOLD, 30), tw)
    yy = para(d, tx, ly + 36, hlines, face(SERIF_BOLD, 30), INK, 35)
    body = ("Iran's IRGC Navy says the tanker hit a mine on the strait's "
            "southern route and caught fire under US air cover.")
    blines = fit_text(d, body, face(SANS, 18), tw)
    para(d, tx, yy + 8, blines, face(SANS, 18), SOFT, 24)

    # ---- six picture stories, 2 columns x 3 rows
    cw = (right - left - GAP) // 2
    ch = 132
    gy = ly + lh + GAP
    stories = [
        (art_kyiv, "KYIV  ·  UKRAINE", RED,
         "Russian strike hits a Kyiv shopping centre",
         "At least 5 killed in Obolon as Russia's aerial attacks cross Ukraine."),
        (art_nepal, "KATHMANDU  ·  NEPAL", NAVY,
         "Nepal declares 3,915 missing flood victims dead",
         "August flood toll now 5,366, clearing the way for death certificates."),
        (art_berlin, "BERLIN  ·  GERMANY", BROWN,
         "Germany summons Russia's envoy over Kyiv blast",
         "Berlin protests after its embassy in Kyiv was damaged in the strikes."),
        (art_flags, "COPENHAGEN  ·  PARIS", NAVY,
         "Denmark and France sign a nuclear deterrence pact",
         "Frederiksen and Macron vow closer defence ties against Russian sabotage."),
        (art_nobel, "OSLO  ·  NORWAY", BROWN,
         "Nobel Peace Prize chief ousted in rare shake-up",
         "Labour removes committee head Jørgen Watne Frydnes from his post."),
        (art_knesset, "JERUSALEM  ·  ISRAEL", BROWN,
         "Eisenkot back on track to unseat Netanyahu",
         "Allied lawmakers break ranks to back a coalition relying on Arab parties."),
    ]
    for i, (art, tag, tint, head, body) in enumerate(stories):
        cx = left + (i % 2) * (cw + GAP)
        cy = gy + (i // 2) * (ch + GAP)
        story_card(d, cx, cy, cw, ch, art, tag, tint, head, body)

    # ---- briefs strip: twenty one-liners in two columns
    by = gy + 3 * ch + 2 * GAP + GAP
    d.rectangle([left, by, right, PAGE[1] - EDGE], fill=STRIP, outline=CARD_LINE)
    d.text((left + 14, by + 8), "ALSO TODAY — 20 MORE STORIES",
           font=face(SANS_BOLD, 16), fill=RED)
    briefs_left = [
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
    ]
    briefs_right = [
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
    ]
    bf = face(SANS, 14)
    col_w = (right - left - 28 - GAP) // 2
    for col, briefs in enumerate((briefs_left, briefs_right)):
        bx = left + 14 + col * (col_w + GAP)
        yy = by + 34
        for item in briefs:
            d.text((bx, yy), "•  " + item, font=bf, fill=SOFT)
            yy += 18
    foot = ("All stories first reported Thursday 3 December 2026  ·  Sources: Reuters, "
            "AP, BBC, Just Security, Al Jazeera  ·  make.fun")
    ff = face(SANS, 12)
    centre(d, PAGE[1] - 16, foot, ff, FAINT)

    img.save("entry.png", optimize=True)
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()
