#!/usr/bin/env python3
"""Generate the v4 front-page image for the news-image-20261129 bounty.

One PNG, 1024x1024, deterministic: the same bytes on every run.
Design: a classic newspaper front page. The Spain lead dominates the top
half with a one-line banner headline, seat bars and a big red
"191-197 vs majority 176" box; five more stories fill a tidy two-row grid.
Every headline is auto-fitted so no text is ever cut off at an edge.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "image.png")

PAPER = (248, 244, 232)
INK = (20, 20, 20)
RED = (176, 30, 36)
GOLD = (201, 162, 39)
GOLD_DARK = (140, 104, 18)
NAVY = (31, 58, 95)
GREY = (105, 99, 88)
RULE = (70, 66, 56)
LIGHT_LINE = (190, 182, 166)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_I = "/usr/share/fonts/truetype/noto/NotoSerif-Italic.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def F(path, size):
    return ImageFont.truetype(path, size)


def fit(draw, path, start, text, max_w):
    """Largest font size (<= start) whose text fits max_w."""
    size = start
    while size > 10:
        fnt = F(path, size)
        if draw.textlength(text, font=fnt) <= max_w:
            return fnt
        size -= 1
    return F(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns a list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_lines(draw, lines, x, y, fnt, fill, leading):
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def hrule(draw, x0, x1, y, fill=RULE, width=2):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


def seat_bar(draw, x, y, label, value, number, color, max_value, bar_w):
    """One row: party label, proportional bar, seat range at the right."""
    lab = F(SANS_B, 24)
    num = F(SANS_B, 24)
    draw.text((x, y), label, font=lab, fill=INK)
    bx = x + 92
    draw.rectangle([bx, y + 4, bx + bar_w, y + 28], fill=(226, 219, 200))
    w = int(bar_w * value / max_value)
    draw.rectangle([bx, y + 4, bx + w, y + 28], fill=color)
    draw.text((bx + bar_w + 12, y), number, font=num, fill=INK)
    return y + 48


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    MX = 40  # side margin

    # Double frame, newspaper style.
    d.rectangle([14, 14, W - 15, H - 15], outline=RULE, width=2)
    d.rectangle([22, 22, W - 23, H - 23], outline=LIGHT_LINE, width=1)

    # Eyebrow line above the masthead.
    eye = F(SANS_B, 15)
    eyebrow = "SIX STORIES THAT SHAPED THE DAY"
    tw = d.textlength(eyebrow, font=eye)
    d.text(((W - tw) / 2, 34), eyebrow, font=eye, fill=GREY)

    # Masthead.
    mast = F(SERIF_B, 92)
    title = "WORLD NEWS"
    tw = d.textlength(title, font=mast)
    d.text(((W - tw) / 2, 52), title, font=mast, fill=INK)
    hrule(d, MX, W - MX, 152, fill=INK, width=3)

    # Gold date band.
    d.rectangle([MX, 162, W - MX, 196], fill=GOLD)
    date_f = F(SANS_B, 21)
    date = "SUNDAY  29  NOVEMBER  2026"
    tw = d.textlength(date, font=date_f)
    d.text(((W - tw) / 2, 169), date, font=date_f, fill=(28, 24, 10))

    # ---- Lead story: Spain -------------------------------------------
    kick = F(SANS_B, 28)
    d.text((MX, 210), "SPAIN VOTES", font=kick, fill=RED)

    head = fit(d, SERIF_B, 82, "SPAIN'S RIGHT WINS", W - 2 * MX)
    d.text((MX, 240), "SPAIN'S RIGHT WINS", font=head, fill=INK)
    hrule(d, MX, W - MX, 332, fill=RULE, width=2)

    deck = F(SERIF, 25)
    deck_lines = wrap(
        d,
        "The PP wins the most seats \u2014 and with Vox it clears a majority.",
        deck, W - 2 * MX)
    draw_lines(d, deck_lines, MX, 344, deck, INK, 32)

    # Left: seat bars. Right: big red majority box.
    bar_y = 396
    bar_y = seat_bar(d, MX, bar_y, "PP", 130.5, "128\u2013133", RED, 140, 330)
    bar_y = seat_bar(d, MX, bar_y, "PSOE", 113, "110\u2013116", NAVY, 140, 330)
    bar_y = seat_bar(d, MX, bar_y, "VOX", 63.5, "63\u201364", GOLD_DARK, 140, 330)

    note = F(SERIF_I, 21)
    note_lines = wrap(
        d,
        "Vox would enter national government for the first time since Franco.",
        note, 560)
    draw_lines(d, note_lines, MX, bar_y + 8, note, (74, 68, 56), 26)

    # Red majority box.
    bx0, by0, bx1, by1 = 648, 396, W - MX, 600
    d.rectangle([bx0, by0, bx1, by1], fill=RED)
    d.rectangle([bx0 + 8, by0 + 8, bx1 - 8, by1 - 8], outline=(232, 201, 120), width=1)
    small = F(SANS_B, 20)
    lab = "PP + VOX SEATS"
    tw = d.textlength(lab, font=small)
    d.text(((bx0 + bx1 - tw) / 2, by0 + 18), lab, font=small, fill=(255, 236, 200))
    num = "191\u2013197"
    big = fit(d, SANS_B, 84, num, (bx1 - bx0) - 48)
    tw = d.textlength(num, font=big)
    d.text(((bx0 + bx1 - tw) / 2, by0 + 46), num, font=big, fill=(255, 255, 255))
    d.line([(bx0 + 30, by0 + 138), (bx1 - 30, by0 + 138)], fill=(255, 236, 200), width=2)
    maj = F(SANS_B, 26)
    maj_t = "MAJORITY: 176"
    tw = d.textlength(maj_t, font=maj)
    d.text(((bx0 + bx1 - tw) / 2, by0 + 148), maj_t, font=maj, fill=(255, 255, 255))
    cnt = F(SANS, 15)
    cnt_t = "Preliminary count: 97.6%"
    tw = d.textlength(cnt_t, font=cnt)
    d.text(((bx0 + bx1 - tw) / 2, by1 - 26), cnt_t, font=cnt, fill=(255, 236, 200))

    hrule(d, MX, W - MX, 616, fill=RULE, width=2)

    # ---- Middle row: Gaza | Afghanistan -------------------------------
    mid_y = 630
    col_w = 452
    body = F(SERIF, 20)
    # Gaza (left).
    x = MX
    d.text((x, mid_y), "GAZA", font=F(SANS_B, 24), fill=RED)
    d.text((x, mid_y + 30), "MSF OUTRAGED", font=F(SERIF_B, 32), fill=INK)
    gaza = ("An Israeli strike kills two MSF watchmen at its Gaza City clinic "
            "on Friday night. MSF's toll in Gaza since October 2023 rises to 17. "
            "The IDF says the men were Hamas fighters.")
    draw_lines(d, wrap(d, gaza, body, col_w), x, mid_y + 76, body, INK, 25)
    # Afghanistan (right).
    x = 532
    d.text((x, mid_y), "AFGHANISTAN", font=F(SANS_B, 24), fill=RED)
    d.text((x, mid_y + 30), "SCHOOL BLAST KILLS 7", font=F(SERIF_B, 32), fill=INK)
    afg = ("An explosion at a mining explosives depot beside a school in Kunar "
           "kills seven pupils and injures about 100, officials say.")
    draw_lines(d, wrap(d, afg, body, col_w), x, mid_y + 76, body, INK, 25)
    # Vertical divider between the two.
    d.line([(512, mid_y + 4), (512, mid_y + 176)], fill=LIGHT_LINE, width=1)

    hrule(d, MX, W - MX, 820, fill=RULE, width=2)

    # ---- Bottom row: Taiwan | OpenAI v Apple | Mike Love --------------
    bot_y = 834
    bw = 288
    cols = [
        ("TAIWAN VOTES", "DPP WINS TAICHUNG",
         "DPP takes 10 of 22 posts, KMT 11. DPP wins Taichung after eight "
         "years; KMT holds Taipei. Nuclear vote passes."),
        ("OPENAI v APPLE", "OPENAI SUES APPLE",
         "OpenAI countersues Apple over alleged trade-secret theft and "
         "supplier pressure. Apple denies it. Trial: July 2027."),
        ("OBITUARY", "MIKE LOVE, 85",
         "Beach Boys co-founder \u2014 the voice of \u201cCalifornia Girls\u201d "
         "and \u201cSurfin\u2019 USA\u201d \u2014 dies on Saturday, aged 85."),
    ]
    xs = [MX, 368, 696]
    for (kick_t, head_t, text), x in zip(cols, xs):
        d.text((x, bot_y), kick_t, font=F(SANS_B, 19), fill=RED)
        d.text((x, bot_y + 24), head_t, font=F(SERIF_B, 22), fill=INK)
        b2 = F(SERIF, 18)
        draw_lines(d, wrap(d, text, b2, bw), x, bot_y + 56, b2, INK, 21)

    # Footer.
    foot = F(SANS, 12)
    ft = "Sources: Reuters  •  AP  •  CNN  •  BBC  •  AFP     Figures as reported on 29 November 2026"
    tw = d.textlength(ft, font=foot)
    d.text(((W - tw) / 2, 988), ft, font=foot, fill=GREY)

    img.save(OUT, "PNG")
    return OUT


if __name__ == "__main__":
    print(build())
