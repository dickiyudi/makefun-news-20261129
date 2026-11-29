"""Build the 29 November 2026 world-news infographic (1024x1024 PNG).

One clear lead story (Spain) on top, then five short stories below.
Every string is short on purpose so no text is ever cut off.
Run: python3 make_image.py  ->  writes image.png next to this file.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Split text into lines that fit max_w pixels."""
    words, lines, cur = text.split(), [], ""
    for word in words:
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


def text_block(draw, x, y, lines, fnt, fill, leading):
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def card(draw, x, y, w, h, accent, kicker, headline, body):
    draw.rectangle([x, y, x + w, y + h], fill="#FFFFFF",
                   outline="#C9CDD3", width=2)
    draw.rectangle([x, y, x + w, y + 10], fill=accent)
    draw.text((x + 18, y + 22), kicker, font=font(BOLD, 22), fill=accent)
    head = wrap(draw, headline, font(BOLD, 32), w - 36)
    text_block(draw, x + 18, y + 52, head, font(BOLD, 32),
               "#111111", 38)
    body_lines = wrap(draw, body, font(REG, 24), w - 36)
    text_block(draw, x + 18, y + 52 + len(head) * 38 + 8,
               body_lines, font(REG, 24), "#333333", 30)


def seat_bar(draw, x, y, label, seats_text, seats_num, colour, max_seats=200):
    draw.text((x, y), label, font=font(BOLD, 28), fill="#111111")
    bar_x = x + 110
    bar_w = int(seats_num / max_seats * 400)
    draw.rectangle([bar_x, y + 4, bar_x + 400, y + 30], fill="#E8EAED")
    draw.rectangle([bar_x, y + 4, bar_x + bar_w, y + 30], fill=colour)
    draw.text((bar_x + 400 + 12, y), seats_text, font=font(BOLD, 28),
              fill="#111111")


def main():
    img = Image.new("RGB", (W, H), "#FFFFFF")
    d = ImageDraw.Draw(img)

    # Header: masthead plus a gold date band, so the date is unmissable.
    d.rectangle([0, 0, W, 118], fill="#0B2545")
    d.text((32, 22), "WORLD NEWS", font=font(BOLD, 74), fill="#FFFFFF")
    d.rectangle([0, 118, W, 166], fill="#F2B705")
    d.text((32, 124), "SUNDAY  29  NOVEMBER  2026",
           font=font(BOLD, 32), fill="#111111")

    # Lead story: Spain. Biggest type on the page, big seat bars,
    # and one huge combined-seats number on the right.
    d.text((32, 188), "LEAD STORY  —  SPAIN VOTES",
           font=font(BOLD, 30), fill="#C1121F")
    d.text((32, 226), "SPAIN'S RIGHT WINS",
           font=font(BOLD, 76), fill="#111111")
    d.text((32, 312), "PP leads the count — Vox set to enter government",
           font=font(REG, 29), fill="#333333")
    seat_bar(d, 32, 372, "PP", "128–133", 130, "#1D6FB8")
    seat_bar(d, 32, 418, "PSOE", "110–116", 113, "#C1121F")
    seat_bar(d, 32, 464, "VOX", "63–64", 63, "#2E7D32")
    d.rectangle([712, 366, 992, 516], outline="#C1121F", width=3)
    d.text((728, 384), "191–197", font=font(BOLD, 50), fill="#C1121F")
    d.text((736, 448), "PP + Vox seats", font=font(BOLD, 26),
           fill="#111111")
    d.text((736, 480), "Majority: 176", font=font(REG, 26),
           fill="#333333")

    # Row 1: three short stories, equal cards.
    card(d, 24, 548, 312, 208, "#C1121F", "GAZA",
         "MSF OUTRAGED",
         "2 aid workers killed in a strike on its clinic.")
    card(d, 356, 548, 312, 208, "#7A4A00", "AFGHANISTAN",
         "SCHOOL BLAST",
         "7 pupils killed, about 100 hurt in a Kunar depot blast.")
    card(d, 688, 548, 312, 208, "#1D6FB8", "TAIWAN VOTES",
         "DPP WINS 10 OF 22",
         "KMT holds Taipei; the nuclear vote passes.")

    # Row 2: two wider stories.
    card(d, 24, 776, 476, 176, "#5B2D8E", "OPENAI v APPLE",
         "OPENAI SUES APPLE",
         "Countersuit over trade secrets; Apple denies it. Trial July 2027.")
    card(d, 524, 776, 476, 176, "#0B2545", "OBITUARY",
         "MIKE LOVE, 85",
         "Beach Boys voice of “California Girls” dies.")

    d.text((32, 972), "Sources: Reuters  •  CNN  •  BBC  •  AP  •  Focus Taiwan",
           font=font(REG, 22), fill="#666666")
    img.save("image.png")


if __name__ == "__main__":
    main()
