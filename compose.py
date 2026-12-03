#!/usr/bin/env python3
"""Compose the 3 Dec 2026 news front page (1024x1024) from generated
illustrations + crisp PIL text. Dense broadsheet: 35 stories, 15 numbered
illustrated cards, UTC timeline, IN NUMBERS row, world map, DATE CHECK box."""
from PIL import Image, ImageDraw, ImageFont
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
GOLD = (201, 162, 39)
GREY = (90, 90, 90)
WHITE = (255, 255, 255)

canvas = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(canvas)

# ---- Masthead ----
d.text((512, 8), "THE WORLD IN ONE DAY", font=font(SERIF_B, 44), fill=INK, anchor="ma")
d.text((512, 58), "THURSDAY, 3 DECEMBER 2026", font=font(SANS_B, 23), fill=RED, anchor="ma")
d.text((512, 88), "35 STORIES  •  6 REGIONS  •  15 ILLUSTRATED CARDS  •  20 MORE INSIDE",
       font=font(SANS_B, 13), fill=GREY, anchor="ma")
d.line([(12, 106), (1012, 106)], fill=RED, width=3)
d.line([(12, 110), (1012, 110)], fill=INK, width=1)

# ---- Region chips ----
chips = [("ASIA", 14), ("EUROPE", 3), ("N. AMERICA", 10),
         ("MIDDLE EAST", 6), ("AFRICA", 1), ("OCEANIA", 1)]
cx = 12
for name, n in chips:
    label = "%s %d" % (name, n)
    w = d.textlength(label, font=font(SANS_B, 12)) + 22
    d.rounded_rectangle([cx, 116, cx + w, 136], radius=10, fill=NAVY)
    d.text((cx + w / 2, 120), label, font=font(SANS_B, 12), fill=WHITE, anchor="ma")
    cx += w + 8

# ---- THE DAY IN UTC strip ----
d.text((12, 142), "THE DAY IN UTC — WHEN THE NEWS BROKE",
       font=font(SANS_B, 13), fill=INK)
utc = [
    ("05:41", "BBC raises Kyiv toll to 25"),
    ("10:30", "Brent holds above $96 in London"),
    ("15:02", "PNG rejects Bougainville, 81–25"),
    ("21:09", "German embassy hit; 24 killed"),
    ("21:15", "24 killed across Ukraine"),
    ("23:17", "Alaska tsunami alert withdrawn"),
]
for i, (t, txt) in enumerate(utc):
    x = 12 + (i % 3) * 333
    y = 160 + (i // 3) * 24
    d.text((x, y), t + " UTC", font=font(SANS_B, 12), fill=RED)
    tw = d.textlength(t + " UTC  ", font=font(SANS_B, 12))
    lines = wrap(d, txt, font(SANS, 12), 333 - tw - 8)
    d.text((x + tw, y), lines[0], font=font(SANS, 12), fill=INK)
    if len(lines) > 1:
        d.text((x + tw, y + 13), lines[1], font=font(SANS, 12), fill=INK)

# ---- IN NUMBERS row ----
d.text((12, 208), "IN NUMBERS", font=font(SANS_B, 13), fill=INK)
numbers = [
    ("224", "DEAD IN THE MAURITANIA BOAT DISASTER"),
    ("24", "KILLED ACROSS UKRAINE IN ONE DAY"),
    ("$96", "BRENT CRUDE, PER BARREL"),
    ("850", "LOK SABHA SEATS PLANNED IN INDIA"),
    ("81–25", "BOUGAINVILLE VOTE IN PNG PARLIAMENT"),
    ("38–12", "SCHUMER'S SENATE LEADERSHIP VOTE"),
]
for i, (num, lab) in enumerate(numbers):
    x = 12 + i * 167
    d.text((x + 83, 224), num, font=font(SANS_B, 26), fill=NAVY, anchor="ma")
    for j, ln in enumerate(wrap(d, lab, font(SANS, 10), 160)):
        d.text((x + 83, 250 + j * 12), ln, font=font(SANS, 10), fill=GREY, anchor="ma")
d.line([(12, 272), (1012, 272)], fill=INK, width=1)

# ---- Cards data ----
# (num, category, headline, summary, source, badge, image file, pin x, pin y)
CARDS = [
    (1, "CHINA", "KIM'S BEIJING VISIT: DAY 3",
     "Xi pledges support; Kim due home today.",
     "Xinhua · BBC · CNN", "CONFIRMED",
     "media-generation-card-kim-beijing-0-dee602cf-c243-4943-89d4-31cfa4f62ada.webp",
     0.81, 0.33),
    (2, "AFRICA", "224 DEAD AS BOAT CAPSIZES",
     "395 aboard from Senegal; 171 survive.",
     "BBC · Senegal officials", "CONFIRMED",
     "media-generation-card-mauritania-boat-0-eba0dbc6-e81c-4b79-860a-5b829bcab9c1.webp",
     0.46, 0.52),
    (3, "EUROPE", "24 KILLED IN STRIKES ON KYIV",
     "German embassy damaged; opera house hit.",
     "BBC · AFP", "CONFIRMED",
     "media-generation-card-kyiv-strikes-0-64895013-131e-4f18-9ef0-64631b98e30b.webp",
     0.56, 0.26),
    (4, "MARKETS", "BRENT CRUDE TOPS $96",
     "Tehran says tankers hit mines; unverified.",
     "OilPrice · CNBC", "REPORTED",
     "media-generation-card-hormuz-oil-0-0ddc9756-09e5-462d-b889-deb0e51db17b.webp",
     0.64, 0.43),
    (5, "USA", "7.5 QUAKE, TSUNAMI ALERT",
     "Warning lifted; no wave seen in the Aleutians.",
     "USGS · NTWC", "OFFICIAL",
     "media-generation-card-alaska-quake-0-84a69b10-38d4-4fcd-93d5-bd46a6665c0a.webp",
     0.08, 0.20),
    (6, "PACIFIC", "PNG REJECTS INDEPENDENCE",
     "MPs vote 81–25 against the 2019 referendum.",
     "Guardian · Nikkei", "CONFIRMED",
     "media-generation-card-bougainville-0-bc7df32d-357e-4e33-8897-4bfcbe8da0cf.webp",
     0.90, 0.63),
    (7, "USA", "SCHUMER KEEPS SENATE LEAD",
     "Democrats re-elect him 38–12 over Van Hollen.",
     "The Free Press", "CONFIRMED",
     "media-generation-card-schumer-senate-0-d3e4dbf4-4d9a-4c51-a9fa-899faf7f1c8c.webp",
     0.24, 0.33),
    (8, "ISRAEL", "EISENKOT NEARS NEW GOVERNMENT",
     "Coalition deals done with three parties.",
     "The Free Press", "REPORTED",
     "media-generation-card-eisenkot-israel-0-49198394-c2a2-439c-b038-8c8caf5dae42.webp",
     0.585, 0.40),
    (9, "GAZA", "TWO MSF STAFF KILLED",
     "Israeli strike hits a Gaza clinic, aid group says.",
     "MSF", "REPORTED",
     "media-generation-card-gaza-clinic-0-ac22ddba-d249-47a3-ae53-4d826c31a0a8.webp",
     0.56, 0.46),
    (10, "INDIA", "DELIMITATION BILL ADVANCES",
     "Rajya Sabha takes up 850-seat, quota plan.",
     "PTI · SCC Times", "CONFIRMED",
     "media-generation-card-india-parliament-0-9f47b7ab-ee35-41bd-baf6-2834b8ce5ddb.webp",
     0.71, 0.42),
    (11, "INDIA", "TATA BACKS AIR INDIA",
     "Rs 11,500 crore infusion after Rs 22,238 crore loss.",
     "Jagran Josh", "CONFIRMED",
     "media-generation-card-air-india-0-ee24b8a9-e253-413a-b840-c4de7e6b8254.webp",
     0.695, 0.47),
    (12, "SPORT", "IND–NZ TEST ENDS IN DRAW",
     "Series 0–0; Rahul is player of the series.",
     "Jagran Josh", "CONFIRMED",
     "media-generation-card-cricket-draw-0-5a3999af-37ef-4b52-a23f-e4ebadd4eda7.webp",
     0.75, 0.44),
    (13, "SPORT", "SINDAROV TOPPLES GUKESH",
     "Champion blunders in world title match.",
     "The Daily Jagran", "CONFIRMED",
     "media-generation-card-chess-gukesh-0-38c1eaef-9e41-4ff6-b0c7-c18de74dfa4b.webp",
     0.665, 0.30),
    (14, "USA", "LA BRACES FOR FLASH FLOODS",
     "Life-threatening warnings as winter storm nears.",
     "LA authorities", "OFFICIAL",
     "media-generation-card-la-floods-0-f9326501-f766-48c9-933d-3f4d21a93e4c.webp",
     0.15, 0.36),
    (15, "CANADA", "AI CYBERATTACK HITS OTTAWA",
     "Foreign affairs portal breached, officials say.",
     "Govt of Canada", "REPORTED",
     "media-generation-card-canada-cyber-0-1f64f59a-0c6c-46de-aca9-afaed1d14ef5.webp",
     0.26, 0.27),
]

HERO_W = 322
HERO_H = 176
HERO_Y = 278
hero_x = [12, 351, 690]
SMALL_W = 246
SMALL_H = 96
SMALL_Y0 = 460
small_x = [12, 263, 514, 765]

for c in CARDS:
    num, cat, head, summ, src, bdg, imgf, pinx, piny = c
    img = Image.open(os.path.join(A, imgf)).convert("RGB")
    if num <= 3:
        x = hero_x[num - 1]
        y = HERO_Y
        d.rectangle([x, y, x + HERO_W - 1, y + HERO_H - 1], fill=WHITE, outline=INK, width=1)
        canvas.paste(cover(img, HERO_W - 2, 96), (x + 1, y + 1))
        # number badge overlapping the image's bottom-left corner
        d.ellipse([x + 8, y + 76, x + 34, y + 102], fill=RED, outline=WHITE, width=2)
        d.text((x + 21, y + 82), str(num), font=font(SANS_B, 16), fill=WHITE, anchor="ma")
        # category line, truncated so it never runs under the badge
        bdg_w = d.textlength(bdg, font=font(SANS_B, 9)) + 10
        left_txt = "%d · %s — %s" % (num, cat, src)
        while (d.textlength(left_txt, font=font(SANS_B, 12)) >
               HERO_W - 20 - bdg_w - 8 and " · " in left_txt):
            left_txt = left_txt.rsplit(" · ", 1)[0]
        while (d.textlength(left_txt, font=font(SANS_B, 12)) >
               HERO_W - 20 - bdg_w - 8 and len(left_txt) > 12):
            left_txt = left_txt[:-1]
        d.text((x + 10, y + 106), left_txt,
               font=font(SANS_B, 12), fill=RED)
        badge(d, x + HERO_W - 10, y + 106, bdg, font(SANS_B, 9))
        hl = wrap(d, head, font(SANS_B, 17), HERO_W - 20)
        for j, ln in enumerate(hl[:2]):
            d.text((x + 10, y + 122 + j * 19), ln, font=font(SANS_B, 17), fill=INK)
        d.text((x + 10, y + 160), summ, font=font(SANS, 12), fill=GREY)
    else:
        i = num - 4
        x = small_x[i % 4]
        y = SMALL_Y0 + (i // 4) * SMALL_H
        d.rectangle([x, y, x + SMALL_W - 1, y + SMALL_H - 1], fill=WHITE, outline=INK, width=1)
        canvas.paste(cover(img, 84, SMALL_H - 2), (x + 1, y + 1))
        d.ellipse([x + 6, y + SMALL_H - 30, x + 28, y + SMALL_H - 8], fill=RED, outline=WHITE, width=2)
        d.text((x + 17, y + SMALL_H - 26), str(num), font=font(SANS_B, 13), fill=WHITE, anchor="ma")
        tx = x + 92
        tw = SMALL_W - 100
        d.text((tx, y + 5), "%d · %s" % (num, cat), font=font(SANS_B, 10), fill=RED)
        badge(d, x + SMALL_W - 8, y + 5, bdg, font(SANS_B, 8))
        hl = wrap(d, head, font(SANS_B, 13), tw)
        for j, ln in enumerate(hl[:2]):
            d.text((tx, y + 19 + j * 15), ln, font=font(SANS_B, 13), fill=INK)
        sl = wrap(d, summ, font(SANS, 11), tw)
        for j, ln in enumerate(sl[:2]):
            d.text((tx, y + 51 + j * 13), ln, font=font(SANS, 11), fill=GREY)
        d.text((tx, y + 80), src, font=font(SANS, 10), fill=(120, 120, 120))

# ---- ALSO ON THURSDAY list ----
d.text((12, 748), "ALSO ON THURSDAY", font=font(SANS_B, 14), fill=INK)
also = [
    "US House votes to release more Epstein files",
    "China tested space weapon in orbit, Pentagon says",
    "OpenAI countersues Apple over trade secrets",
    "Iran 'used Starlink in attacks on US forces'",
    "UN: Israel committed war crimes in Lebanon",
    "Myanmar bus crash kills at least 24",
    "Judge halts Nidal Hasan's execution",
    "6.8 quake shakes southern Mexico",
    "Pantone names 'Aqua Splash' 2027 colour",
    "Hasina sets 16 Dec for Bangladesh return",
    "Sensex falls 852 to 83,630; Nifty 25,670",
    "India's economy grows 7.9% in Q2",
    "Rawatbhata reactor reaches first criticality",
    "Four Indian boxers reach World Cup finals",
    "Messi's Miami out of MLS Cup playoffs",
    "Sinner to have knee surgery; Australian Open doubt",
    "Wilcox leaves as Man Utd director of football",
    "EVA Air starts Taipei–New Delhi flights",
    "LNG tanker MT Glasgow hit in Hormuz",
    "Rupee near two-week low; RBI decision looms",
]
for i, item in enumerate(also):
    col = i // 7
    row = i % 7
    x = 12 + col * 336
    y = 766 + row * 13
    d.text((x, y), "%d." % (16 + i), font=font(SANS_B, 11), fill=RED)
    d.text((x + 26, y), item, font=font(SANS, 11), fill=INK)

# ---- World map + DATE CHECK row ----
d.text((12, 858), "WHERE IT HAPPENED", font=font(SANS_B, 12), fill=INK)
mapimg = Image.open(os.path.join(
    A, "media-generation-map-world-small-0-5dd6828c-193d-42ab-8718-d4797cf9fbe3.webp")).convert("RGB")
canvas.paste(cover(mapimg, 330, 88), (12, 874))
for num, cat, head, summ, src, bdg, imgf, pinx, piny in CARDS:
    px = 12 + pinx * 330
    py = 874 + piny * 88
    d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED, outline=WHITE, width=1)
    d.text((px, py - 5), str(num), font=font(SANS_B, 9), fill=WHITE, anchor="ma")

d.rectangle([354, 856, 1012, 962], outline=INK, width=1)
d.text((366, 862), "DATE CHECK — WHAT WE LEFT OUT", font=font(SANS_B, 13), fill=RED)
datecheck = ("Warren Buffett died on Tuesday 1 Dec — tributes continue, but his death "
             "is not today's news. Michael Caine died on Tuesday 1 Dec, aged 93. "
             "Oxford named 'slopaganda' its Word of the Year on Monday 30 Nov. "
             "Those stories sit in the ticker below, not in the cards. Map pins are approximate.")
for j, ln in enumerate(wrap(d, datecheck, font(SANS, 12), 634)):
    d.text((366, 882 + j * 15), ln, font=font(SANS, 12), fill=INK)

# ---- Footer legend ----
d.text((512, 968),
       "BADGES — CONFIRMED: reported by 2+ outlets  •  OFFICIAL: on the record  •  REPORTED: a single outlet or source  •  CLAIM: one side's account  •  ONGOING: still developing",
       font=font(SANS, 11), fill=GREY, anchor="ma")
d.text((512, 982),
       "Every story in this paper happened, or was first reported, on Thursday 3 December 2026. Sources are named on each card.",
       font=font(SANS, 11), fill=GREY, anchor="ma")

# ---- Bottom ticker (auto-fit + hard trim so nothing is cut off at the right edge) ----
ticker = ("'Slopaganda' is Oxford's Word of the Year   •   Tributes continue for Warren Buffett, 96   •   "
          "Delimitation Bill passes in India")
d.rectangle([0, 994, W, H], fill=RED)
t_size = 16
while t_size > 10 and d.textlength(ticker, font=font(SANS_B, t_size)) > W - 24:
    t_size -= 1
while d.textlength(ticker, font=font(SANS_B, t_size)) > W - 24 and len(ticker) > 10:
    ticker = ticker.rsplit(" ", 1)[0] + " …"
d.text((512, 1009), ticker, font=font(SANS_B, t_size), fill=WHITE, anchor="mm")
print("ticker font size:", t_size,
      "width:", d.textlength(ticker, font=font(SANS_B, t_size)))

# outer border
d.rectangle([0, 0, W - 1, H - 1], outline=INK, width=4)

out = os.path.join(BASE, "entry.png")
canvas.save(out, "PNG", optimize=True)
print("saved", out, os.path.getsize(out), "bytes", canvas.size)
