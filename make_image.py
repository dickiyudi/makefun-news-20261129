#!/usr/bin/env python3
"""Generate the 1024x1024 news-summary image for 29 Nov 2026 (v2).
Lead story = Spain election, with a seat chart. Deterministic, offline.
Run: python3 make_image.py  ->  writes entry.png"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
BG = (250, 248, 242)
INK = (18, 18, 18)
DARK = (28, 32, 48)

def F(p, s):
    return ImageFont.truetype(p, s)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

# Header
d.rectangle([0, 0, W, 118], fill=DARK)
d.text((28, 14), "WORLD NEWS", font=F(SERIF_B, 54), fill=(255, 255, 255))
d.text((28, 76), "SUNDAY  •  29 NOVEMBER 2026", font=F(SANS_B, 24), fill=(255, 205, 80))
d.text((W - 28, 76), "THE DAY IN ONE PAGE", font=F(SANS_B, 20), fill=(200, 200, 200), anchor="ra")
d.text((28, 128), "Six stories that defined the day — elections, war, courts, music.",
       font=F(SANS, 23), fill=(70, 70, 70))

def wrap(text, f, max_w):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= max_w:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur:
        lines.append(cur)
    return lines

# ---- HERO: Spain ----
x, y, cw, ch = 28, 162, 968, 168
d.rectangle([x, y, x + cw, y + ch], fill=(255, 255, 255), outline=(210, 205, 195), width=2)
d.rectangle([x, y, x + cw, y + 50], fill=(178, 34, 34))
d.text((x + 14, y + 8), "1  •  SPAIN VOTES", font=F(SANS_B, 28), fill=(255, 255, 255))
d.text((x + cw - 14, y + 12), "LEAD STORY", font=F(SANS_B, 20), fill=(255, 205, 80), anchor="ra")
d.text((x + 14, y + 62), "Conservatives win most seats; far-right Vox set to enter",
       font=F(SANS_B, 26), fill=INK)
d.text((x + 14, y + 94), "national government for the first time since Franco.",
       font=F(SANS_B, 26), fill=INK)
# seat bars: preliminary count, 97.6% counted (ranges, not exact seats)
bars = [("PP 128-133", 130, (178, 34, 34)), ("PSOE 110-116", 113, (200, 60, 60)), ("VOX 63-64", 64, (60, 60, 60))]
bx = x + 14
for label, seats, col in bars:
    wpx = seats * 1.9
    d.rectangle([bx, y + 130, bx + wpx, y + 158], fill=col)
    d.text((bx + 6, y + 133), label, font=F(SANS_B, 18), fill=(255, 255, 255))
    bx += wpx + 8
d.text((bx + 10, y + 128), "PP+VOX 191-197", font=F(SANS_B, 20), fill=(178, 34, 34))
d.text((bx + 10, y + 150), "> 176 majority", font=F(SANS_B, 17), fill=(178, 34, 34))

# ---- Grid: 4 stories, 2x2 ----
stories = [
    ("2", "GAZA: MSF OUTRAGED", (120, 40, 90),
     "Two aid workers killed in a strike on a clinic.",
     "MSF says two watchmen died in an Israeli strike on its Gaza City clinic on Friday night. Its toll in Gaza since Oct 2023 is now 17. Israel says the men were Hamas fighters."),
    ("3", "AFGHANISTAN BLAST", (150, 90, 0),
     "Explosion near a school kills 7 pupils.",
     "A blast at a mining explosives depot near a school in Kunar province killed 7 students and injured about 100, officials said."),
    ("4", "TAIWAN VOTES", (0, 110, 70),
     "Ruling party gains; Taipei stays with the KMT.",
     "The DPP won 10 of 22 city and county posts, the KMT 11. The DPP took Taichung after 8 years; Chiang Wan-an held Taipei. A nuclear-power referendum passed."),
    ("5", "OPENAI v APPLE", (0, 70, 140),
     "OpenAI countersues Apple over trade secrets.",
     "OpenAI accuses Apple of stealing its secrets and pressuring suppliers for its AI devices. Apple denies it. Trial is set for July 2027."),
]
gx, gy = 28, 344
cw2, ch2, gap = 472, 258, 24
for i, (num, title, col, lead, body) in enumerate(stories):
    xx = gx + (i % 2) * (cw2 + gap)
    yy = gy + (i // 2) * (ch2 + gap)
    d.rectangle([xx, yy, xx + cw2, yy + ch2], fill=(255, 255, 255), outline=(210, 205, 195), width=2)
    d.rectangle([xx, yy, xx + cw2, yy + 52], fill=col)
    d.text((xx + 14, yy + 9), num, font=F(SANS_B, 30), fill=(255, 255, 255))
    d.text((xx + 52, yy + 10), title, font=F(SANS_B, 26), fill=(255, 255, 255))
    yyy = yy + 66
    for line in wrap(lead, F(SANS_B, 23), cw2 - 28):
        d.text((xx + 14, yyy), line, font=F(SANS_B, 23), fill=INK); yyy += 29
    yyy += 4
    for line in wrap(body, F(SANS, 21), cw2 - 28):
        d.text((xx + 14, yyy), line, font=F(SANS, 21), fill=(55, 55, 55)); yyy += 26

# ---- Bottom strip: Mike Love ----
x, y, cw, ch = 28, 892, 968, 72
d.rectangle([x, y, x + cw, y + ch], fill=(255, 255, 255), outline=(210, 205, 195), width=2)
d.rectangle([x, y, x + 300, y + ch], fill=(60, 60, 60))
d.text((x + 14, y + 18), "6  •  MIKE LOVE, 85", font=F(SANS_B, 26), fill=(255, 255, 255))
d.text((x + 316, y + 10), "Beach Boys co-founder dies: voice of 'California Girls'",
       font=F(SANS_B, 21), fill=INK)
d.text((x + 316, y + 38), "and 'Surfin' USA' died on Saturday, aged 85.",
       font=F(SANS, 21), fill=(55, 55, 55))

# Footer
fy = 978
d.rectangle([0, fy, W, fy + 3], fill=(178, 34, 34))
d.text((28, fy + 10), "Sources: Reuters, CNN, BBC, Focus Taiwan, AP  •  Reported 29 Nov 2026",
       font=F(SANS, 19), fill=(90, 90, 90))

img.save("entry.png", format="PNG", optimize=True)
print("saved entry.png", img.size)
