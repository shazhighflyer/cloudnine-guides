"""Render the guide cards with Pillow and the site's Windows font choices.

Run "py -3.12 make_share_images.py" to render all cards, or pass guide slugs.
Set SITE_FONT_DIR to the folder containing georgiab.ttf, segoeui.ttf and
segoeuib.ttf to use the same fonts on another installation.
"""
import argparse
import os
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

from content.share_images import CARDS, TAX_NOTE

CREAM, COCOA, SAGE, DEEP = "#FBF7F0", "#332519", "#D7DFCF", "#5F7A5A"
FONT_DIR = Path(os.environ.get("SITE_FONT_DIR", "C:/Windows/Fonts"))
OUT = Path(__file__).resolve().parent / "assets" / "guide-images"


def font(name, size):
    return ImageFont.truetype(str(FONT_DIR / (name + ".ttf")), size)


def wrap(draw, text, face, width):
    lines = [""]
    for word in text.split():
        combined = (lines[-1] + " " + word).strip()
        if draw.textlength(combined, font=face) > width:
            lines.append(word)
        else:
            lines[-1] = combined
    return lines


def draw_card(card):
    question, answer, fictional, tax = card
    assert len(question.split()) <= 8
    image = Image.new("RGB", (1200, 630), CREAM)
    draw = ImageDraw.Draw(image)
    draw.rectangle((0, 0, 1200, 14), fill=DEEP)
    for size in range(94, 63, -2):
        headline = font("georgiab", size)
        title_lines = wrap(draw, question, headline, 1030)
        if len(title_lines) <= 2:
            break
    else:
        raise ValueError(question)
    for line, top in zip(title_lines, (94, 197)):
        draw.text((78, top), line, font=headline, fill=COCOA, anchor="lt")
    draw.rounded_rectangle((76, 340, 1124, 498), radius=16, fill=SAGE)
    draw.rectangle((76, 357, 84, 481), fill=DEEP)
    for size in range(66, 43, -2):
        reply = font("segoeuib", size)
        if draw.textlength(answer, font=reply) <= 966:
            break
    else:
        raise ValueError(answer)
    draw.text((107, 397 if fictional else 419), answer, font=reply, fill=COCOA, anchor="lm")
    if fictional:
        draw.text((108, 457), "Fictional example", font=font("segoeui", 36), fill=COCOA, anchor="lm")
    draw.line((76, 539, 1124, 539), fill=DEEP, width=1)
    draw.text((78, 577), "Cloud Nine Paper Studio", font=font("segoeuib", 28), fill=COCOA, anchor="lm")
    if tax:
        draw.text((1124, 577), TAX_NOTE, font=font("segoeui", 28), fill=COCOA, anchor="rm")
    return image


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("slugs", nargs="*")
    args = parser.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    for slug in args.slugs or CARDS:
        filename = OUT / (slug + ".jpg")
        draw_card(CARDS[slug]).save(filename, format="JPEG", quality=88, optimize=True)
        if filename.stat().st_size >= 200_000:
            raise ValueError(f"{filename.name} is too large")
        print(slug, filename.stat().st_size)


if __name__ == "__main__":
    main()
