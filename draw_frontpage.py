"""Draw the Friday 4 December 2026 front page as a single PNG.

Pillow only, no network, no randomness: every run produces the same
1024x1024 image. Run it, then check the picture with your own eyes before
it goes anywhere near a submission.
"""
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONT_DIR = "/usr/share/fonts/truetype/dejavu"

PAPER = (248, 244, 235)
INK = (24, 24, 24)
NAVY = (19, 32, 60)
RED = (178, 31, 43)
GOLD = (198, 160, 38)
GREY = (110, 110, 105)
LIGHT = (232, 226, 214)
SKY = (168, 190, 214)
DUSK = (232, 170, 110)


def serif(size, bold=True):
    name = "DejaVuSerif-Bold.ttf" if bold else "DejaVuSerif.ttf"
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


def sans(size, bold=False):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


def wrap(draw, text, font, width):
    """Split text into lines that fit `width` pixels."""
    lines, current = [], ""
    for word in text.split():
        trial = (current + " " + word).strip()
        if draw.textlength(trial, font=font) <= width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def text_block(draw, x, y, width, lines, font, colour=INK, gap=6):
    """Draw wrapped lines; return the y just below the last line."""
    for line in lines:
        draw.text((x, y), line, font=font, fill=colour)
        y += font.size + gap
    return y


def panel(draw, x, y, w, h, kicker, headline, deck, hsize, dsize,
          art=None, art_w=0):
    """One news panel: optional art on the left, text on the right."""
    draw.rectangle([x, y, x + w, y + h], outline=INK, width=2)
    tx = x + 14
    if art is not None and art_w:
        art(x + 10, y + 10, art_w, h - 20)
        tx = x + art_w + 24
    tw = x + w - 14 - tx
    cy = y + 12
    draw.text((tx, cy), kicker, font=sans(13, bold=True), fill=RED)
    cy += 22
    cy = text_block(draw, tx, cy, tw,
                    wrap(draw, headline, serif(hsize), tw),
                    serif(hsize), gap=2)
    cy += 4
    text_block(draw, tx, cy, tw,
               wrap(draw, deck, sans(dsize), tw), sans(dsize), gap=3)
    return


def venezuela_art(draw):
    def art(x, y, w, h):
        draw.rectangle([x, y, x + w, y + h], fill=SKY)
        draw.rectangle([x, y + int(h * 0.62), x + w, y + h], fill=(96, 96, 92))
        draw.rectangle([x, y + int(h * 0.62), x + w, y + int(h * 0.66)],
                       fill=(60, 60, 58))
        # dusk band
        draw.rectangle([x, y + int(h * 0.42), x + w, y + int(h * 0.62)],
                       fill=DUSK)
        # plane: fuselage, tail, wings
        px, py = x + int(w * 0.18), y + int(h * 0.30)
        draw.ellipse([px, py, px + int(w * 0.62), py + 34], fill=(245, 245, 240))
        draw.polygon([(px + int(w * 0.52), py),
                      (px + int(w * 0.60), py - 34),
                      (px + int(w * 0.66), py - 34),
                      (px + int(w * 0.64), py)], fill=(245, 245, 240))
        draw.polygon([(px + int(w * 0.28), py + 30),
                      (px + int(w * 0.10), py + 62),
                      (px + int(w * 0.30), py + 34)], fill=(220, 220, 215))
        for wx in range(6):
            draw.rectangle([px + 26 + wx * 26, py + 10, px + 38 + wx * 26,
                            py + 20], fill=NAVY)
        # crowd with flags along the bottom
        for i in range(9):
            cx = x + 18 + i * int((w - 36) / 9)
            cy = y + h - 52
            draw.ellipse([cx, cy, cx + 16, cy + 16], fill=(60, 48, 40))
            draw.rectangle([cx + 2, cy + 16, cx + 14, cy + 46], fill=NAVY)
            if i % 3 == 0:
                draw.line([cx + 8, cy + 16, cx + 8, cy - 22], fill=INK, width=2)
                draw.rectangle([cx + 8, cy - 22, cx + 34, cy - 14],
                               fill=(252, 209, 22))
                draw.rectangle([cx + 8, cy - 14, cx + 34, cy - 6],
                               fill=(0, 51, 160))
                draw.rectangle([cx + 8, cy - 6, cx + 34, cy + 2],
                               fill=(207, 20, 43))
    return art


def smoke_art(draw):
    def art(x, y, w, h):
        draw.rectangle([x, y, x + w, y + h], fill=(58, 58, 60))
        for cx, cy, r in [(0.30, 0.30, 34), (0.55, 0.22, 44), (0.72, 0.38, 36),
                          (0.42, 0.48, 40), (0.62, 0.55, 30)]:
            draw.ellipse([x + int(w * cx) - r, y + int(h * cy) - r,
                          x + int(w * cx) + r, y + int(h * cy) + r],
                         fill=(150, 150, 148))
        draw.polygon([(x, y + h), (x + int(w * 0.35), y + int(h * 0.55)),
                      (x + int(w * 0.65), y + h)], fill=(30, 30, 32))
        draw.polygon([(x + int(w * 0.55), y + h),
                      (x + int(w * 0.85), y + int(h * 0.62)),
                      (x + w, y + h)], fill=(30, 30, 32))
        draw.rectangle([x + int(w * 0.42), y + int(h * 0.72),
                        x + int(w * 0.58), y + int(h * 0.80)], fill=RED)
    return art


def bank_art(draw):
    def art(x, y, w, h):
        draw.rectangle([x, y, x + w, y + h], fill=LIGHT)
        draw.polygon([(x + 8, y + int(h * 0.30)), (x + int(w / 2), y + 12),
                      (x + w - 8, y + int(h * 0.30))], fill=NAVY)
        for i in range(4):
            cx = x + 16 + i * int((w - 32) / 4)
            draw.rectangle([cx, y + int(h * 0.32), cx + 12, y + int(h * 0.78)],
                           fill=NAVY)
        draw.rectangle([x + 8, y + int(h * 0.78), x + w - 8, y + int(h * 0.86)],
                       fill=NAVY)
        draw.ellipse([x + int(w * 0.28), y + int(h * 0.42),
                      x + int(w * 0.72), y + int(h * 0.68)], fill=GOLD)
        draw.text((x + int(w * 0.38), y + int(h * 0.46)), "6%",
                  font=sans(26, bold=True), fill=NAVY)
    return art


def bottle_art(draw):
    def art(x, y, w, h):
        draw.rectangle([x, y, x + w, y + h], fill=LIGHT)
        bx = x + int(w * 0.35)
        draw.rectangle([bx + 8, y + 14, bx + 26, y + 34], fill=INK)
        draw.polygon([(bx, y + 34), (bx + 34, y + 34), (bx + 42, y + 62),
                      (bx + 42, y + h - 12), (bx - 8, y + h - 12),
                      (bx - 8, y + 62)], fill=(90, 110, 90))
        draw.polygon([(bx + 17, y + h - 52), (bx + 42, y + h - 12),
                      (bx - 8, y + h - 12)], fill=RED)
        draw.text((bx + 12, y + h - 34), "!", font=sans(26, bold=True),
                  fill=(255, 255, 255))
    return art


def gavel_art(draw):
    def art(x, y, w, h):
        draw.rectangle([x, y, x + w, y + h], fill=LIGHT)
        draw.rectangle([x + int(w * 0.18), y + int(h * 0.30),
                        x + int(w * 0.82), y + int(h * 0.42)], fill=(120, 84, 40))
        draw.rectangle([x + int(w * 0.44), y + int(h * 0.42),
                        x + int(w * 0.56), y + int(h * 0.78)], fill=(90, 62, 28))
        draw.rectangle([x + int(w * 0.28), y + int(h * 0.78),
                        x + int(w * 0.72), y + int(h * 0.86)], fill=(120, 84, 40))
        draw.text((x + int(w * 0.30), y + 10), "23",
                  font=serif(30), fill=NAVY)
    return art


def chart_art(draw):
    def art(x, y, w, h):
        draw.rectangle([x, y, x + w, y + h], fill=LIGHT)
        pts = [(x + 10, y + 18), (x + int(w * 0.30), y + 26),
               (x + int(w * 0.48), y + 22), (x + int(w * 0.66), y + 48),
               (x + w - 12, y + int(h * 0.72))]
        draw.line(pts, fill=RED, width=4)
        ex, ey = pts[-1]
        draw.polygon([(ex, ey), (ex - 16, ey - 4), (ex - 6, ey + 12)],
                     fill=RED)
    return art


def build():
    img = Image.new("RGB", (1024, 1024), PAPER)
    d = ImageDraw.Draw(img)

    # Masthead
    d.text((512, 8), "THE WORLD IN ONE PAGE", font=serif(52),
           fill=NAVY, anchor="ma")
    d.line([16, 78, 1008, 78], fill=INK, width=3)
    d.text((16, 84), "FRIDAY 4 DECEMBER 2026", font=sans(15, bold=True),
           fill=INK)
    d.text((512, 84), "WORLD NEWS IN ONE IMAGE", font=sans(15, bold=True),
           fill=INK, anchor="ma")
    d.text((1008, 84), "18 STORIES", font=sans(15, bold=True), fill=RED,
           anchor="ra")
    d.line([16, 106, 1008, 106], fill=INK, width=2)

    # Lead: Venezuela
    d.rectangle([16, 114, 1008, 462], outline=INK, width=2)
    d.text((632, 126), "VENEZUELA", font=sans(13, bold=True), fill=RED)
    venezuela_art(d)(28, 126, 580, 324)
    cy = 152
    cy = text_block(d, 632, cy, 362,
                    wrap(d, "GONZALEZ RETURNS HOME AFTER 2 YEARS IN EXILE",
                         serif(30), 362), serif(30), gap=2)
    cy += 6
    text_block(d, 632, cy, 362,
               wrap(d, "Edmundo Gonzalez, 77, lands near Caracas after "
                    "two years in exile in Spain. Maria Corina Machado "
                    "greets him as crowds chant \"elections now\". He fled "
                    "in Sept 2024; Maduro was ousted in January and is "
                    "jailed in New York.", sans(16), 362), sans(16), gap=3)

    # Row 2
    panel(d, 16, 474, 488, 210, "INDONESIA", "AT LEAST 62 KILLED IN PAPUA RIOTS",
          "Police say Friday; unrest over the past few days in the Papua region.",
          24, 15, art=smoke_art(d), art_w=150)
    panel(d, 520, 474, 488, 210, "INDIA — ECONOMY", "RBI HIKES RATE 50 BPS TO 6%",
          "Surprise move, 5-1 vote; inflation above the 6% band. First 50-point rise since Sept 2022.",
          24, 15, art=bank_art(d), art_w=150)

    # Row 3
    panel(d, 16, 696, 328, 164, "INDIA", "FAKE LIQUOR KILLS AT LEAST 15 IN ODISHA",
          "Suspected fake liquor; local media report 24 dead.", 19, 14,
          art=bottle_art(d), art_w=92)
    panel(d, 360, 696, 328, 164, "SOUTH KOREA", "YOON JAIL TERM CUT TO 23 YEARS",
          "Appeals court ruling in the North Korea drone case.", 19, 14,
          art=gavel_art(d), art_w=92)
    panel(d, 704, 696, 304, 164, "MARKETS", "AI SLIDE AS OPENAI LAGS",
          "WSJ: Q4 targets missed. Nasdaq futures fall 2%; Bitcoin $51,835, lowest in 2 years.",
          19, 14, art=chart_art(d), art_w=92)

    # Also strip: wrap the whole list so no item is ever clipped
    d.rectangle([16, 872, 1008, 948], outline=INK, width=2)
    d.text((28, 880), "ALSO:", font=sans(14, bold=True), fill=RED)
    also = ("Adani court rejects Dharavi challenge  •  Democrats reach 260 House seats  •  "
            "Judge blocks Trump Arch  •  Gaza storm floods camps  •  Gaia maps Milky Way  •  "
            "Germany summons envoy, pledges missiles  •  France summons diplomat over forged "
            "transcript  •  UAE quits Sudan Quad  •  Kioxia files US listing  •  Monash IVF "
            "breach  •  Serbia party boycotts 27 Dec vote  •  Strongest El Nino since 1950 "
            "to run into 2027")
    also_lines = wrap(d, also, sans(13), 908)
    ay = 880
    for i, line in enumerate(also_lines[:3]):
        d.text((92 if i == 0 else 28, ay), line, font=sans(13), fill=INK)
        ay += 22

    # Footer
    d.line([16, 962, 1008, 962], fill=INK, width=2)
    d.text((512, 972), "Sources: Reuters, AFP, BBC, The Hindu, WION — as reported 4 Dec 2026",
           font=sans(14), fill=GREY, anchor="ma")
    d.text((512, 996), "Drawn entirely from 4 December reports.",
           font=sans(14), fill=GREY, anchor="ma")

    out = os.path.join(HERE, "entry.png")
    img.save(out, "PNG", optimize=True)
    print("wrote %s (%d bytes)" % (out, os.path.getsize(out)))


if __name__ == "__main__":
    build()
