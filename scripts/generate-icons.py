"""Ikon launcher Toko Online: tas belanja putih di atas latar teal."""
from PIL import Image, ImageDraw
import os

os.makedirs('assets/icons', exist_ok=True)
S = 1024
TEAL, DEEP, CREAM, GOLD = (20, 184, 166), (15, 118, 110), (255, 255, 255), (253, 224, 71)

def draw_icon(full_bleed=True):
    im = Image.new('RGBA', (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    if full_bleed:
        for y in range(S):
            t = y / S
            c = tuple(int(TEAL[i] * (1 - t) + DEEP[i] * t) for i in range(3)) + (255,)
            d.line((0, y, S, y), fill=c)
    d.arc((340, 190, 684, 560), start=180, end=360, fill=CREAM, width=48)       # tali tas
    d.rounded_rectangle((220, 380, 804, 840), radius=70, fill=CREAM)            # badan tas
    d.polygon([(512, 520), (560, 610), (660, 620), (588, 685), (608, 780),
               (512, 730), (416, 780), (436, 685), (364, 620), (464, 610)], fill=DEEP)  # bintang
    d.ellipse((330, 330, 380, 380), fill=GOLD); d.ellipse((644, 330, 694, 380), fill=GOLD)
    return im

full, fg = draw_icon(True), draw_icon(False)
fg_small = Image.new('RGBA', (S, S), (0, 0, 0, 0))
f = fg.resize((int(S * .72), int(S * .72)), Image.LANCZOS)
fg_small.paste(f, (int(S * .14), int(S * .16)), f)

def rounded(im, r=0.22):
    m = Image.new('L', im.size, 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, *im.size), radius=int(im.size[0] * r), fill=255)
    out = Image.new('RGBA', im.size, (0, 0, 0, 0)); out.paste(im, (0, 0), m); return out

for size in [48, 72, 96, 144, 192, 512]:
    rounded(full.resize((size, size), Image.LANCZOS)).save(f'assets/icons/toko-{size}.png')
    fg_small.resize((size, size), Image.LANCZOS).save(f'assets/icons/toko-fg-{size}.png')
for size in (192, 512):
    rounded(full.resize((size, size), Image.LANCZOS)).save(f'www_customer/icon-{size}.png')
print('ok')
