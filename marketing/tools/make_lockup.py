"""Draw the Mybizz contact lockup: logo, wordmark, website and email, white on a Professional Blue rounded panel.

The lockup is overlaid on films and Shorts by `subtitles.py burn` (marketing/film-production/
film-production-reference.md, process P11). It is drawn once at about 1000 pixels wide, and FFmpeg
scales it down for each frame shape, so it stays sharp.

The panel is Professional Blue (#0200BD), the same blue as the subtitle boxes, so the lockup reads on any
picture. The logo and wordmark are white, from marketing/brand-assets/mybizz-logo-white.png; the two text
lines are white Roboto Bold (fonts-roboto in WSL).

Run from WSL (Pillow is in the system Python):
  cd /mnt/c/data-mybizz-mgt/marketing/tools && python3 make_lockup.py
An existing lockup file is replaced only with --force.
"""
import argparse
import os
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(os.path.dirname(HERE), "brand-assets")
LOGO = os.path.join(ASSETS, "mybizz-logo-white.png")
OUT = os.path.join(ASSETS, "mybizz-lockup-contact.png")
FONT = "/usr/share/fonts/truetype/roboto/unhinted/RobotoTTF/Roboto-Bold.ttf"
BLUE = (2, 0, 189, 255)   # Professional Blue #0200BD, the panel
WHITE = (255, 255, 255, 255)  # logo and text
LINES = ("mybizz.live", "hello@mybizz.live")
WIDTH = 1000              # panel width in pixels
PAD = 56                  # space between the panel edge and the content
LOGO_WIDTH = 760          # logo and wordmark width
SIZES = (76, 64)          # text sizes of the two lines
GAP = 34                  # space between the logo and the first line
LINE_GAP = 12             # space between the two lines
RADIUS = 44               # corner radius of the panel
SCALE = 4                 # the panel mask is drawn four times larger for smooth corners


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--force", action="store_true", help="replace an existing lockup file")
    args = ap.parse_args()
    if os.path.exists(OUT) and not args.force:
        sys.exit("Exists, not overwritten (use --force): " + OUT)

    logo = Image.open(LOGO).convert("RGBA")
    logo = logo.resize((LOGO_WIDTH, round(logo.height * LOGO_WIDTH / logo.width)), Image.LANCZOS)
    fonts = [ImageFont.truetype(FONT, s) for s in SIZES]
    heights = [f.getbbox("Mh@y")[3] - f.getbbox("Mh@y")[1] for f in fonts]
    height = PAD + logo.height + GAP + heights[0] + LINE_GAP + heights[1] + PAD

    panel = Image.new("RGBA", (WIDTH, height), BLUE)
    draw = ImageDraw.Draw(panel)
    panel.alpha_composite(logo, ((WIDTH - logo.width) // 2, PAD))
    y = PAD + logo.height + GAP
    for text, font, h in zip(LINES, fonts, heights):
        top = font.getbbox("Mh@y")[1]
        w = draw.textlength(text, font=font)
        draw.text(((WIDTH - w) / 2, y - top), text, font=font, fill=WHITE)
        y += h + LINE_GAP

    mask = Image.new("L", (WIDTH * SCALE, height * SCALE), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, WIDTH * SCALE - 1, height * SCALE - 1), RADIUS * SCALE, fill=255)
    panel.putalpha(mask.resize((WIDTH, height), Image.LANCZOS))
    panel.save(OUT)
    print("Written: %s (%d x %d)" % (OUT, WIDTH, height))


if __name__ == "__main__":
    main()
