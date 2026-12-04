#!/usr/bin/env python3
"""Build entry.png: a newspaper front page summarising world news
for Thursday, 3 December 2026. Drawn with Pillow only; no network,
no external assets. Output: entry.png, 1024x1024, under 1 MiB."""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 244, 232)
INK = (17, 17, 17)
RED = (163, 18, 18)
GREY = (85, 85, 85)
RULE = (17, 17, 17)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_centered(draw, y, text, fnt, fill=INK, x0=0, x1=W):
    w = draw.textlength(text, font=fnt)
    draw.text(((x0 + x1 - w) / 2, y), text, font=fnt, fill=fill)
    return y + fnt.size + 4


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    m = 42  # margin
    inner = W - 2 * m

    # ---------- Masthead ----------
    y = 30
    y = draw_centered(d, y, "THE WORLD", font(SERIF_B, 92))
    d.line([(m, y + 2), (W - m, y + 2)], fill=RULE, width=4)
    y += 12
    y = draw_centered(
        d, y, "THURSDAY, DECEMBER 3, 2026  \u2022  ONE IMAGE, SEVEN STORIES",
        font(SANS_B, 21), fill=GREY)
    d.line([(m, y + 4), (W - m, y + 4)], fill=RULE, width=2)
    y += 18

    # ---------- Lead story: Iran / Strait of Hormuz ----------
    f_kick = font(SANS_B, 22)
    d.text((m, y), "IRAN WAR  \u2014  STRAIT OF HORMUZ", font=f_kick, fill=RED)
    y += 32
    f_head = font(SERIF_B, 50)
    for line in wrap(d, "Tanker hits mine in Strait of Hormuz", f_head, inner):
        d.text((m, y), line, font=f_head, fill=INK)
        y += 60
    f_deck = font(SANS, 22)
    deck = ("An oil tanker explodes and catches fire after striking a sea "
            "mine while leaving the strait, Iran's Revolutionary Guard "
            "says, as U.S. military aircraft fly overhead.")
    for line in wrap(d, deck, f_deck, inner):
        d.text((m, y), line, font=f_deck, fill=INK)
        y += 30
    y += 8
    d.line([(m, y), (W - m, y)], fill=RULE, width=3)
    y += 16

    # ---------- Six more stories, 2 columns x 3 rows ----------
    stories = [
        ("UKRAINE",
         "Russian strike hits Kyiv shopping centre",
         "At least four people killed in the Obolon district; the German "
         "embassy is damaged as drones kill at least six around the capital."),
        ("UNITED STATES",
         "Nvidia chief grilled in the Senate",
         "CEO Jensen Huang testifies in public for the first time over an "
         "alleged Chinese spy affair and AI chips reaching China."),
        ("NEPAL",
         "3,915 flood missing declared dead",
         "Nepal declares nearly 4,000 people missing since the August "
         "floods legally dead, clearing the way for death certificates."),
        ("MARKETS",
         "Bitcoin plunges 14% to $52,000",
         "The NSA urges an urgent shift to post-quantum cryptography; "
         "cyber-security stocks jump as crypto tumbles."),
        ("ISRAEL",
         "Eisenkot bid to oust Netanyahu revives",
         "The prime minister-elect is back on track to form a coalition "
         "after allies break with their leader's rejection."),
        ("WASHINGTON",
         "Senate clears Epstein files release",
         "The Senate approves the transparency bill unanimously; it now "
         "heads to President Trump."),
    ]

    col_w = (inner - 28) // 2
    row_h = 178
    f_skick = font(SANS_B, 17)
    f_shead = font(SERIF_B, 25)
    f_sbody = font(SANS, 17)

    for i, (kicker, head, body) in enumerate(stories):
        col = i % 2
        row = i // 2
        x = m + col * (col_w + 28)
        cy = y + row * row_h
        if col == 1:
            d.line([(m + col_w + 14, cy), (m + col_w + 14, cy + row_h - 16)],
                   fill=(180, 175, 160), width=1)
        d.text((x, cy), kicker, font=f_skick, fill=RED)
        cy += 26
        for line in wrap(d, head, f_shead, col_w):
            d.text((x, cy), line, font=f_shead, fill=INK)
            cy += 30
        cy += 2
        for line in wrap(d, body, f_sbody, col_w):
            d.text((x, cy), line, font=f_sbody, fill=(40, 40, 40))
            cy += 23

    # ---------- Footer ----------
    fy = H - 34
    d.line([(m, fy - 8), (W - m, fy - 8)], fill=RULE, width=1)
    draw_centered(d, fy, "Sources: Reuters, AP, ABC News, Investopedia, Just Security",
                  font(SANS, 15), fill=GREY)

    img.save("entry.png", "PNG", optimize=True)
    print("saved entry.png")


if __name__ == "__main__":
    main()
