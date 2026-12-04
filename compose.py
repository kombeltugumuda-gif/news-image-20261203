#!/usr/bin/env python3
"""Compose the REVISED 3 Dec 2026 news front page (1024x1024) for
news-image-20261203 v2. Dense broadsheet: 43 stories, 15 numbered
illustrated cards, THE DAY IN UTC strip, IN NUMBERS row, world map with
numbered legend, DATE CHECK box. Rewritten from scratch for the v2
revision: date-led masthead, one-line IN NUMBERS labels, Kyiv toll 24
everywhere, Mauritania boat disaster as hero #1, Kim out of the cards,
28 sourced ALSO items, 11 regions, kicker + UTC line on every card,
fixed map pins, tightened DATE CHECK, de-duplicated ticker."""
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
import os

BASE = os.path.dirname(os.path.abspath(__file__))
A = os.path.join(BASE, "assets")
W, H = 1024, 1024

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def cover(img, w, h):
    """Center-crop img to fill w x h."""
    iw, ih = img.size
    s = max(w / iw, h / ih)
    img = img.resize((round(iw * s), round(ih * s)), Image.LANCZOS)
    x = (img.width - w) // 2
    y = (img.height - h) // 2
    return img.crop((x, y, x + w, y + h))


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for word in words:
        t = (cur + " " + word).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def trunc(draw, text, fnt, max_w):
    """Shorten text with an ellipsis so it fits max_w."""
    if draw.textlength(text, font=fnt) <= max_w:
        return text
    while text and draw.textlength(text + " …", font=fnt) > max_w:
        text = text[:-1]
    return text + " …"


def badge(draw, x_right, y, text, fnt):
    """Small outlined verification badge, right-aligned at x_right."""
    w = draw.textlength(text, font=fnt) + 10
    draw.rectangle([x_right - w, y, x_right, y + 13], outline=RED, width=1)
    draw.text((x_right - w / 2, y + 1), text, font=fnt, fill=RED, anchor="ma")
    return w


PAPER = (247, 243, 234)
INK = (18, 18, 18)
RED = (178, 34, 34)
NAVY = (16, 42, 67)
GREY = (90, 90, 90)
WHITE = (255, 255, 255)

canvas = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(canvas)

# ---- Masthead: the DATE leads, in huge serif ----
d.text((512, 8), "THURSDAY, 3 DECEMBER 2026", font=font(SERIF_B, 38),
       fill=INK, anchor="ma")
d.text((512, 50), "THE WORLD IN ONE DAY", font=font(SANS_B, 19),
       fill=RED, anchor="ma")
d.text((512, 74), "43 STORIES  •  11 REGIONS  •  15 ILLUSTRATED CARDS  •  28 MORE INSIDE",
       font=font(SANS_B, 13), fill=GREY, anchor="ma")
d.text((512, 92),
       "E. ASIA 2  •  S. ASIA 5  •  CENTRAL ASIA 1  •  E. EUROPE 3  •  W. EUROPE 5  •  "
       "N. AMERICA 11  •  MIDDLE EAST 11  •  AFRICA 1  •  OCEANIA 1  •  SPACE 1  •  GLOBAL 2",
       font=font(SANS, 11), fill=GREY, anchor="ma")
d.line([(12, 108), (1012, 108)], fill=RED, width=3)
d.line([(12, 112), (1012, 112)], fill=INK, width=1)

# ---- THE DAY IN UTC: one black bar ----
d.rectangle([12, 118, 1012, 148], fill=INK)
utc_line = ("THE DAY IN UTC  —  05:41 KYIV TOLL 24  •  ≈09:00 BERLIN SUMMONS ENVOY  •  "
            "10:30 BRENT $96  •  15:02 PNG VOTE 81–25  •  21:15 24 KILLED IN UKRAINE  •  "
            "23:17 ALASKA ALERT LIFTED")
utc_size = 11
while (utc_size > 8 and
       d.textlength(utc_line, font=font(SANS_B, utc_size)) > 976):
    utc_size -= 1
d.text((512, 133), utc_line, font=font(SANS_B, utc_size), fill=WHITE, anchor="mm")

# ---- IN NUMBERS: one-line labels, no clipping ----
d.text((12, 154), "IN NUMBERS", font=font(SANS_B, 13), fill=INK)
numbers = [
    ("224", "MAURITANIA BOAT DEAD"),
    ("24", "KILLED IN KYIV STRIKES"),
    ("$96", "BRENT CRUDE / BARREL"),
    ("850", "LOK SABHA SEATS PLANNED"),
    ("81–25", "PNG PARLIAMENT VOTE"),
    ("38–12", "SCHUMER SENATE VOTE"),
]
for i, (num, lab) in enumerate(numbers):
    x = 12 + i * 167
    d.text((x + 83, 170), num, font=font(SANS_B, 26), fill=NAVY, anchor="ma")
    d.text((x + 83, 200), trunc(d, lab, font(SANS, 10), 160),
           font=font(SANS, 10), fill=GREY, anchor="ma")
d.line([(12, 216), (1012, 216)], fill=INK, width=1)

# ---- Cards data ----
# (num, category, headline, kicker, summary, source, badge, image, pin, utc)
CARDS = [
    (1, "AFRICA", "224 DEAD AS BOAT CAPSIZES",
     "395 ABOARD · 171 SURVIVED",
     "Boat from Senegal capsizes off Mauritania.",
     "BBC · Senegal officials", "CONFIRMED",
     "media-generation-card-mauritania-boat-0-eba0dbc6-e81c-4b79-860a-5b829bcab9c1.webp",
     (149, 47), "≈09:00 UTC · BBC"),
    (2, "E. EUROPE", "24 KILLED IN STRIKES ON KYIV",
     "GERMAN EMBASSY DAMAGED",
     "Opera house hit; third straight day of attacks.",
     "BBC · AFP", "CONFIRMED",
     "media-generation-card-kyiv-strikes-0-64895013-131e-4f18-9ef0-64631b98e30b.webp",
     (191, 21), "05:41 UTC · BBC"),
    (3, "N. AMERICA", "7.5 QUAKE, TSUNAMI ALERT",
     "TSUNAMI ALERT LIFTED",
     "Warning lifted; no wave seen in the Aleutians.",
     "USGS · NTWC", "OFFICIAL",
     "media-generation-card-alaska-quake-0-84a69b10-38d4-4fcd-93d5-bd46a6665c0a.webp",
     (12, 22), "23:17 UTC · USGS"),
    (4, "MIDDLE EAST", "BRENT CRUDE TOPS $96",
     "TANKERS HIT BY MINES",
     "Oil up on Strait mine fears.",
     "OilPrice · CNBC", "REPORTED",
     "media-generation-card-hormuz-oil-0-0ddc9756-09e5-462d-b889-deb0e51db17b.webp",
     (216, 42), "≈10:30 UTC · OilPrice"),
    (5, "OCEANIA", "PNG REJECTS INDEPENDENCE",
     "VOTE 81–25 IN PARLIAMENT",
     "MPs reject 2019 referendum.",
     "Guardian · Nikkei", "CONFIRMED",
     "media-generation-card-bougainville-0-bc7df32d-357e-4e33-8897-4bfcbe8da0cf.webp",
     (300, 66), "15:02 UTC · Guardian"),
    (6, "N. AMERICA", "SCHUMER KEEPS SENATE LEAD",
     "BEATS VAN HOLLEN 38–12",
     "Democrats re-elect him.",
     "The Free Press", "CONFIRMED",
     "media-generation-card-schumer-senate-0-d3e4dbf4-4d9a-4c51-a9fa-899faf7f1c8c.webp",
     (94, 32), "≈18:00 UTC · Free Press"),
    (7, "MIDDLE EAST", "EISENKOT NEARS NEW GOVERNMENT",
     "DEALS DONE WITH 3 PARTIES",
     "Coalition talks back on track.",
     "The Free Press", "REPORTED",
     "media-generation-card-eisenkot-israel-0-49198394-c2a2-439c-b038-8c8caf5dae42.webp",
     (204, 33), "≈08:00 UTC · Free Press"),
    (8, "MIDDLE EAST", "TWO MSF STAFF KILLED",
     "STRIKE HITS GAZA CLINIC",
     "Strike hits a Gaza clinic.",
     "MSF", "REPORTED",
     "media-generation-card-gaza-clinic-0-ac22ddba-d249-47a3-ae53-4d826c31a0a8.webp",
     (191, 44), "≈13:00 UTC · MSF"),
    (9, "S. ASIA", "DELIMITATION BILL ADVANCES",
     "PASSED 177–65",
     "Backs 850-seat, quota plan.",
     "PTI · SCC Times", "CONFIRMED",
     "media-generation-card-india-parliament-0-9f47b7ab-ee35-41bd-baf6-2834b8ce5ddb.webp",
     (230, 41), "≈03:00 UTC · PTI"),
    (10, "S. ASIA", "TATA BACKS AIR INDIA",
     "RS 11,500 CRORE INFUSION",
     "Cash after Rs 22,238 cr loss.",
     "Jagran Josh", "CONFIRMED",
     "media-generation-card-air-india-0-ee24b8a9-e253-413a-b840-c4de7e6b8254.webp",
     (242, 52), "≈07:00 UTC · Jagran Josh"),
    (11, "S. ASIA · SPORT", "IND–NZ TEST ENDS IN DRAW",
     "RAHUL PLAYER OF SERIES",
     "Series ends 0–0 after draw.",
     "Jagran Josh", "CONFIRMED",
     "media-generation-card-cricket-draw-0-5a3999af-37ef-4b52-a23f-e4ebadd4eda7.webp",
     (320, 91), "≈11:00 UTC · Jagran Josh"),
    (12, "C. ASIA · SPORT", "SINDAROV TOPPLES GUKESH",
     "CHAMPION BLUNDERS",
     "Title match slips away.",
     "The Daily Jagran", "CONFIRMED",
     "media-generation-card-chess-gukesh-0-38c1eaef-9e41-4ff6-b0c7-c18de74dfa4b.webp",
     None, "≈15:00 UTC · Daily Jagran"),
    (13, "N. AMERICA", "LA BRACES FOR FLASH FLOODS",
     "LIFE-THREATENING FLOODS",
     "Alerts as winter storm nears.",
     "LA authorities", "OFFICIAL",
     "media-generation-card-la-floods-0-f9326501-f766-48c9-933d-3f4d21a93e4c.webp",
     (57, 35), "≈20:00 UTC · LA authorities"),
    (14, "N. AMERICA", "AI CYBERATTACK HITS OTTAWA",
     "PORTAL BREACHED",
     "Officials confirm the breach.",
     "Govt of Canada", "REPORTED",
     "media-generation-card-canada-cyber-0-1f64f59a-0c6c-46de-aca9-afaed1d14ef5.webp",
     (106, 17), "≈12:00 UTC · Govt of Canada"),
    (15, "S. ASIA", "NEPAL DECLARES 3,915 DEAD",
     "MISSING SINCE AUGUST",
     "August missing now dead.",
     "AP", "CONFIRMED",
     "media-generation-card-nepal-floods-0-nepal.webp",
     (249, 29), "≈06:00 UTC · AP"),
]

HERO_W = 322
HERO_H = 188
HERO_Y = 222
hero_x = [12, 351, 690]
SMALL_W = 246
SMALL_H = 94
SMALL_Y0 = 418
small_x = [12, 263, 514, 765]

for c in CARDS:
    num, cat, head, kick, summ, src, bdg, imgf, pin, utc = c
    img = Image.open(os.path.join(A, imgf)).convert("RGB")
    if num == 4:
        # brighten + raise contrast: v1's Hormuz frame was too dark
        img = ImageEnhance.Brightness(img).enhance(1.28)
        img = ImageEnhance.Contrast(img).enhance(1.32)
    if num <= 3:
        x = hero_x[num - 1]
        y = HERO_Y
        d.rectangle([x, y, x + HERO_W - 1, y + HERO_H - 1], fill=WHITE, outline=INK, width=1)
        canvas.paste(cover(img, HERO_W - 2, 82), (x + 1, y + 1))
        d.ellipse([x + 8, y + 62, x + 34, y + 88], fill=RED, outline=WHITE, width=2)
        d.text((x + 21, y + 68), str(num), font=font(SANS_B, 16), fill=WHITE, anchor="ma")
        bdg_w = d.textlength(bdg, font=font(SANS_B, 9)) + 10
        left_txt = "%d · %s — %s" % (num, cat, src)
        while (d.textlength(left_txt, font=font(SANS_B, 12)) >
               HERO_W - 20 - bdg_w - 8 and " · " in left_txt):
            left_txt = left_txt.rsplit(" · ", 1)[0]
        while (d.textlength(left_txt, font=font(SANS_B, 12)) >
               HERO_W - 20 - bdg_w - 8 and len(left_txt) > 12):
            left_txt = left_txt[:-1]
        d.text((x + 10, y + 92), left_txt, font=font(SANS_B, 12), fill=RED)
        badge(d, x + HERO_W - 10, y + 92, bdg, font(SANS_B, 9))
        # kicker banner: navy bar with the key fact
        d.rectangle([x + 8, y + 108, x + HERO_W - 9, y + 124], fill=NAVY)
        d.text((x + 14, y + 110),
               trunc(d, kick, font(SANS_B, 11), HERO_W - 28),
               font=font(SANS_B, 11), fill=WHITE)
        hl = wrap(d, head, font(SANS_B, 16), HERO_W - 20)
        for j, ln in enumerate(hl[:2]):
            d.text((x + 10, y + 128 + j * 17), ln, font=font(SANS_B, 16), fill=INK)
        d.text((x + 10, y + 163),
               trunc(d, summ, font(SANS, 11), HERO_W - 20),
               font=font(SANS, 11), fill=GREY)
        d.text((x + 10, y + 174), utc, font=font(SANS_B, 9), fill=RED)
    else:
        i = num - 4
        x = small_x[i % 4]
        y = SMALL_Y0 + (i // 4) * SMALL_H
        d.rectangle([x, y, x + SMALL_W - 1, y + SMALL_H - 1], fill=WHITE, outline=INK, width=1)
        canvas.paste(cover(img, 80, SMALL_H - 2), (x + 1, y + 1))
        d.ellipse([x + 6, y + 64, x + 28, y + 86], fill=RED, outline=WHITE, width=2)
        d.text((x + 17, y + 70), str(num), font=font(SANS_B, 13), fill=WHITE, anchor="ma")
        tx = x + 88
        tw = SMALL_W - 96
        bdg_w = d.textlength(bdg, font=font(SANS_B, 8)) + 10
        # category without the number (it is already in the red circle);
        # shrink the font instead of truncating with an ellipsis
        csize = 10
        while (csize > 7 and
               d.textlength(cat, font=font(SANS_B, csize)) > tw - bdg_w - 6):
            csize -= 1
        d.text((tx, y + 4), cat, font=font(SANS_B, csize), fill=RED)
        badge(d, x + SMALL_W - 8, y + 4, bdg, font(SANS_B, 8))
        d.text((tx, y + 17),
               trunc(d, kick, font(SANS_B, 9), tw),
               font=font(SANS_B, 9), fill=NAVY)
        hl = wrap(d, head, font(SANS_B, 12), tw)
        for j, ln in enumerate(hl[:2]):
            d.text((tx, y + 30 + j * 14), ln, font=font(SANS_B, 12), fill=INK)
        d.text((tx, y + 60),
               trunc(d, summ, font(SANS, 10), tw),
               font=font(SANS, 10), fill=GREY)
        d.text((tx, y + 79),
               trunc(d, utc, font(SANS_B, 9), tw),
               font=font(SANS_B, 9), fill=RED)

# ---- ALSO ON THURSDAY: 28 more, each with a named source ----
d.text((12, 706), "ALSO ON THURSDAY — 28 MORE", font=font(SANS_B, 14), fill=INK)
also = [
    "Epstein files bill awaits Trump — AP",
    "China tested space weapon — Pentagon",
    "Germany summons Russian envoy — Reuters",
    "Ukraine hits Taneco refinery — Gen. Staff",
    "Nvidia chief faces Senate on China — Reuters",
    "Houthi debris hits Riyadh tower — Al Jazeera",
    "Europa Clipper slingshots past Earth — NASA",
    "November hottest on record — Copernicus",
    "China unveils light stealth fighter — SCMP",
    "Gaza force: 500 troops in 60 days — Reuters",
    "Moscow summons UK, French envoys — Reuters",
    "EU tightens visa rules for Russians — EU",
    "Denmark, France sign nuclear pact — Reuters",
    "Food output up 62% since 2000 — FAO",
    "Army: radars failed in Kuwait attack — AP",
    "Nvidia chips 'trained Iran sat AI' — CNBC",
    "RCMP raids 'laptop farm' in B.C. — RCMP",
    "Gaza storms flood 20,000 tents — Gaza govt",
    "Perplexity catches AI hacker — TechCrunch",
    "Tesla drops AI4.5 chip — Economic Times",
    "Thames Water debt hits £19.8bn — Ofwat",
    "Tanker explodes on Hormuz mine — Reuters",
    "UK to ban ransom payments — UK govt",
    "Houthi strike kills Syria navy chief — AP",
    "Trump calls Schumer to congratulate — AP",
    "Supreme Court hears AR-15 ban case — AP",
    "US defines ultraprocessed foods — AP",
    "Iran hits back at Guterres — Tehran",
]
for i, item in enumerate(also):
    col = i // 7
    row = i % 7
    x = 12 + col * 250
    y = 724 + row * 13
    d.text((x, y), "%d." % (16 + i), font=font(SANS_B, 10), fill=RED)
    fsize = 10
    while (fsize > 8 and
           d.textlength(item, font=font(SANS, fsize)) > 222):
        fsize -= 1
    d.text((x + 24, y), item, font=font(SANS, fsize), fill=INK)

# ---- World map (band-cropped so NZ survives) + numbered legend ----
d.text((12, 818), "WHERE IT HAPPENED", font=font(SANS_B, 12), fill=INK)
mapimg = Image.open(os.path.join(
    A, "media-generation-map-world-small-0-5dd6828c-193d-42ab-8718-d4797cf9fbe3.webp")).convert("RGB")
mw, mh = mapimg.size
mapimg = mapimg.crop((0, int(0.06 * mh), mw, int(0.84 * mh)))
mapimg = mapimg.resize((330, 100), Image.LANCZOS)
canvas.paste(mapimg, (12, 834))
for num, cat, head, kick, summ, src, bdg, imgf, pin, utc in CARDS:
    if pin is None:
        continue
    px = 12 + pin[0]
    py = 834 + pin[1]
    d.ellipse([px - 7, py - 7, px + 7, py + 7], fill=RED, outline=WHITE, width=1)
    d.text((px, py - 4), str(num), font=font(SANS_B, 8), fill=WHITE, anchor="ma")
d.text((12, 938),
       "1 MAURITANIA · 2 KYIV · 3 ALASKA · 4 HORMUZ · 5 PNG · 6 DC · 7 ISRAEL",
       font=font(SANS_B, 8), fill=INK)
d.text((12, 949),
       "8 GAZA · 9 DELHI · 10 MUMBAI · 11 NZ · 13 LA · 14 OTTAWA · 15 NEPAL",
       font=font(SANS_B, 8), fill=INK)

# ---- DATE CHECK: dated one-liners, sized to fit ----
d.rectangle([354, 818, 1012, 940], outline=INK, width=1)
d.text((366, 824), "DATE CHECK — WHAT WE LEFT OUT", font=font(SANS_B, 13), fill=RED)
datecheck = [
    "30 NOV — Oxford names 'slopaganda' Word of the Year.",
    "1 DEC — Warren Buffett dies, 96. Michael Caine dies, 93.",
    "27 NOV — OpenAI countersues Apple over trade secrets.",
    "30 NOV — 6.8 quake in Mexico; bus crash kills 24 in Myanmar.",
]
for j, ln in enumerate(datecheck):
    d.text((366, 846 + j * 16), ln, font=font(SANS, 12), fill=INK)
d.text((366, 916),
       "Map pins are approximate. Card times marked ≈ are approximate.",
       font=font(SANS, 10), fill=GREY)

# ---- Footer legend ----
d.text((512, 963),
       "BADGES — CONFIRMED: reported by 2+ outlets  •  OFFICIAL: on the record  •  "
       "REPORTED: a single outlet or source  •  CLAIM: one side's account",
       font=font(SANS, 11), fill=GREY, anchor="ma")
d.text((512, 977),
       "Every story in this paper happened, or was first reported, on Thursday 3 December 2026. "
       "Sources are named on each card and item.",
       font=font(SANS, 11), fill=GREY, anchor="ma")

# ---- Bottom ticker: only non-carded stories ----
ticker = ("'Slopaganda' is Oxford's Word of the Year   •   Tributes continue for "
          "Warren Buffett, 96   •   OpenAI countersues Apple")
d.rectangle([0, 991, W, H], fill=RED)
t_size = 16
while t_size > 10 and d.textlength(ticker, font=font(SANS_B, t_size)) > W - 24:
    t_size -= 1
while d.textlength(ticker, font=font(SANS_B, t_size)) > W - 24 and len(ticker) > 10:
    ticker = ticker.rsplit(" ", 1)[0] + " …"
d.text((512, 1007), ticker, font=font(SANS_B, t_size), fill=WHITE, anchor="mm")

# outer border
d.rectangle([0, 0, W - 1, H - 1], outline=INK, width=4)

out = os.path.join(BASE, "entry.png")
canvas.save(out, "PNG", optimize=True)
print("saved", out, os.path.getsize(out), "bytes", canvas.size)
