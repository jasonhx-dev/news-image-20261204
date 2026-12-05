#!/usr/bin/env python3
"""Draw WORLD NEWS / Friday, 4 December 2026 as one 1024x1024 image.

24 verified stories from Friday 4 December 2026, grouped into 8 regions,
2 stories each. Every story is kept short enough to fit on two lines at
30px, so every line still reads cleanly at 300px wide. Sources: AP, Reuters,
Al Jazeera, BBC, UN News, RNZ, Economic Times, Just Security.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BG = (251, 249, 244)        # warm paper white
NAVY = (11, 42, 74)         # header
GOLD = (232, 184, 75)       # date accent
INK = (28, 28, 28)          # body text
MUTED = (110, 110, 105)     # footer

FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

# (region label, accent colour, [stories])
GROUPS = [
    ("UKRAINE & EUROPE", (31, 78, 121), [
        "Blast at Russia's Sarov nuclear centre kills five.",
        "Russian strikes hit a Kyiv mall for a third day.",
    ]),
    ("MIDDLE EAST", (139, 69, 19), [
        "Houthi strike kills Syria's navy chief, 3 officers.",
        "Gaza force of 500 troops due in 30\u201360 days.",
    ]),
    ("ASIA-PACIFIC", (46, 107, 52), [
        "Papua unrest death toll rises to 62.",
        "Kim Jong Un ends first state visit to China.",
    ]),
    ("SOUTH ASIA", (107, 78, 155), [
        "Nepal declares 3,915 missing flood victims dead.",
        "Thousands protest in Myanmar over ICJ ruling.",
    ]),
    ("AFRICA", (176, 125, 43), [
        "The Gambia votes Saturday; Barrow seeks third term.",
        "West Africa sea tragedy leaves over 100 dead.",
    ]),
    ("AMERICAS", (14, 107, 122), [
        "Venezuela's Gonz\u00e1lez returns from exile in Spain.",
        "California\u2013Tijuana storm kills at least three.",
    ]),
    ("UNITED STATES", (122, 31, 43), [
        "US sheds 6,000 jobs in November.",
        "Nvidia misses SEC filing deadline; shares plunge.",
    ]),
    ("WORLD", (61, 61, 61), [
        "Nasdaq falls 2.4% in Nvidia-led AI selloff.",
        "Sydney bakes at 39\u00b0C in first summer heatwave.",
    ]),
]


def wrap(draw, text, font, max_w):
    """Greedy word wrap by pixel width; returns list of lines."""
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=font) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    title_font = ImageFont.truetype(FONT_BOLD, 56)
    date_font = ImageFont.truetype(FONT_BOLD, 32)
    label_font = ImageFont.truetype(FONT_BOLD, 27)
    body_font = ImageFont.truetype(FONT_REG, 30)
    foot_font = ImageFont.truetype(FONT_REG, 15)

    # ---- header ----
    d.rectangle([0, 0, W, 100], fill=NAVY)
    d.text((36, 10), "WORLD NEWS", font=title_font, fill=(255, 255, 255))
    d.text((36, 64), "Friday, 4 December 2026", font=date_font, fill=GOLD)
    d.rectangle([0, 100, W, 104], fill=GOLD)

    # ---- grid: 2 columns x 4 rows ----
    margin, gutter = 36, 24
    col_w = (W - 2 * margin - gutter) // 2
    top, bottom = 120, 1012
    row_h = (bottom - top) // 4
    line_h = 37

    for i, (label, colour, stories) in enumerate(GROUPS):
        col, row = i % 2, i // 2
        x = margin + col * (col_w + gutter)
        y = top + row * row_h
        # label bar
        d.rectangle([x, y, x + 10, y + 30], fill=colour)
        d.text((x + 20, y - 2), label, font=label_font, fill=colour)
        d.line([x, y + 38, x + col_w, y + 38], fill=(210, 205, 195), width=1)
        ty = y + 50
        for story in stories:
            lines = wrap(d, story, body_font, col_w - 22)
            assert len(lines) <= 2, f"story wraps to {len(lines)} lines: {story}"
            d.text((x + 22, ty), "\u2022", font=body_font, fill=colour)
            for ln in lines:
                d.text((x + 40, ty), ln, font=body_font, fill=INK)
                ty += line_h
            ty += 10  # gap between stories
        assert ty <= y + row_h + 4, f"cell overflows: {label} ends at {ty}"

    img.save("entry.png", "PNG")
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()
