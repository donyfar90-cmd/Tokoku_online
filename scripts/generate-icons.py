"""Ikon launcher Toko Online: tas belanja putih + centang di atas latar teal.
Menghasilkan assets/icons/app-{48,72,96,144,192,512}.png, app-fg-*.png dan icon-512.png."""
from PIL import Image, ImageDraw
import os

os.makedirs('assets/icons', exist_ok=True)
S = 1024
TEAL, DEEP, WHITE, GOLD = (20, 184, 166), (11, 82, 76), (255, 255, 255), (245, 158, 11)

def draw_icon(full_bleed=True):
    im = Image.new('RGBA', (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    if full_bleed:
        for y in range(S):  # gradien teal -> hijau tua
            t = y / S
            d.line((0, y, S, y), fill=tuple(int(TEAL[i] * (1 - t) + DEEP[i] * t) for i in range(3)) + (255,))
    # tali tas
    d.arc((340, 190, 684, 520), start=180, end=360, fill=WHITE, width=44)
    # badan tas
    d.rounded_rectangle((232, 400, 792, 840), radius=70, fill=WHITE)
    # label emas + centang
    d.ellipse((412, 520, 612, 720), fill=GOLD)
    d.line([(450, 625), (500, 676), (580, 570)], fill=WHITE, width=34, joint='curve')
    return im

full = draw_icon(True)
fg = draw_icon(False)
fg_small = Image.new('RGBA', (S, S), (0, 0, 0, 0))
f = fg.resize((int(S * .72), int(S * .72)), Image.LANCZOS)
fg_small.paste(f, (int(S * .14), int(S * .16)), f)

def rounded(im, r=0.22):
    m = Image.new('L', im.size, 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, *im.size), radius=int(im.size[0] * r), fill=255)
    out = Image.new('RGBA', im.size, (0, 0, 0, 0)); out.paste(im, (0, 0), m); return out

for size in [48, 72, 96, 144, 192, 512]:
    rounded(full.resize((size, size), Image.LANCZOS)).save(f'assets/icons/app-{size}.png')
    fg_small.resize((size, size), Image.LANCZOS).save(f'assets/icons/app-fg-{size}.png')
rounded(full.resize((512, 512), Image.LANCZOS)).save('assets/icons/icon-512.png')
print('ok')
