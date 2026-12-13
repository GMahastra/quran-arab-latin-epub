#!/usr/bin/env python3
"""Draw the EPUB cover (600x900 grayscale baseline JPEG) with the fonts in fonts/.

Needs Pillow built with libraqm for Arabic shaping (pip install pillow, plus the
libraqm system library; on Debian/Ubuntu: apt install libraqm0).

Usage: python3 scripts/make_cover.py build/cover.jpg
"""
import os, sys
from PIL import Image, ImageDraw, ImageFont, features

if not features.check('raqm'):
    sys.exit('Pillow has no libraqm support, so Arabic would not be shaped. Install libraqm first.')

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
F = lambda name: os.path.join(ROOT, 'fonts', name)
out = sys.argv[1] if len(sys.argv) > 1 else 'build/cover.jpg'
os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)

W, H = 600, 900
img = Image.new('L', (W, H), 255)
d = ImageDraw.Draw(img)
d.rectangle([28, 28, W - 29, H - 29], outline=0, width=4)
d.rectangle([42, 42, W - 43, H - 43], outline=0, width=1)


def center(text, y, font, **kw):
    b = d.textbbox((0, 0), text, font=font, **kw)
    d.text(((W - (b[2] - b[0])) / 2 - b[0], y), text, font=font, fill=0, **kw)


def diamonds(y):
    for i, x in enumerate(range(W // 2 - 60, W // 2 + 61, 30)):
        r = 7 if i == 2 else 4
        d.polygon([(x, y - r), (x + r, y), (x, y + r), (x - r, y)], fill=0)


diamonds(170)
ar = ImageFont.truetype(F('NotoNaskhArabic-Bold.ttf'), 70, layout_engine=ImageFont.Layout.RAQM)
center('القرآن الكريم', 225, ar, direction='rtl', language='ar')
diamonds(400)
center("AL-QUR'AN", 465, ImageFont.truetype(F('NotoSans-Bold.ttf'), 60))
center('Arab & Latin', 560, ImageFont.truetype(F('NotoSans-Regular.ttf'), 38))
d.line([(W // 2 - 90, 650), (W // 2 + 90, 650)], fill=0, width=2)
center('114 Surah  |  30 Juz  |  6.236 Ayat', 690, ImageFont.truetype(F('NotoSans-Regular.ttf'), 24))
center('Latin sesuai bacaan', 740, ImageFont.truetype(F('NotoSans-Regular.ttf'), 18))
img.save(out, 'JPEG', quality=88, progressive=False, optimize=False)
print(out)
