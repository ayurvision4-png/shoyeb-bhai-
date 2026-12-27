# -*- coding: utf-8 -*-
# Renders cards/list_<key>_<0..3>.jpg (1080x1920): 0 = hook (all locked), 1 = items 1-3, 2 = items 4-5, 3 = full recap (save this)
import os
from PIL import Image, ImageDraw, ImageFont
from list_data import LISTS
W, H = 1080, 1920
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
YEL, CREAM, DARK = (255, 212, 0), (255, 246, 224), (22, 30, 24)
def fnt(s): return ImageFont.truetype(BOLD, s)
def fit(d, t, mw, size, mn=40):
    while size > mn and d.textlength(t, font=fnt(size)) > mw: size -= 4
    return fnt(size)
def bg():
    im = Image.new("RGB", (W, H)); d = ImageDraw.Draw(im)
    for y in range(H):
        k = y / H; d.line((0, y, W, y), fill=(int(10 + 10 * k), int(52 + 40 * (1 - abs(k - .45))), int(40 + 14 * k)))
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); o = ImageDraw.Draw(ov)
    for cx, cy, r, a in ((130, 520, 360, 22), (980, 1180, 420, 18), (560, 1680, 300, 16)): o.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(255, 212, 0, a))
    return Image.alpha_composite(im.convert("RGBA"), ov).convert("RGB")
def stroke(d, x, y, t, f, fill, sw=8): d.text((x, y), t, font=f, fill=fill, stroke_width=sw, stroke_fill=(0, 0, 0))
def pill(im, i, text, state):  # state: on | dim | lock
    d = ImageDraw.Draw(im, "RGBA"); y0 = 600 + i * 126; x0, x1 = 70, 1010
    if state == "lock":
        d.rounded_rectangle((x0, y0, x1, y0 + 106), 53, outline=(255, 246, 224, 150), width=4, fill=(255, 255, 255, 18))
        d.ellipse((x0 + 12, y0 + 11, x0 + 96, y0 + 95), fill=(255, 246, 224, 70)); f = fnt(52); n = str(i + 1)
        d.text((x0 + 54 - d.textlength(n, font=f) / 2, y0 + 24), n, font=f, fill=(255, 255, 255, 200))
        d.text((x0 + 130, y0 + 20), "?  ?  ?", font=fnt(52), fill=(255, 246, 224, 150)); return
    a = 255 if state == "on" else 120
    d.rounded_rectangle((x0, y0, x1, y0 + 106), 53, fill=CREAM + (a,))
    d.ellipse((x0 + 12, y0 + 11, x0 + 96, y0 + 95), fill=YEL + (a,)); f = fnt(52); n = str(i + 1)
    d.text((x0 + 54 - d.textlength(n, font=f) / 2, y0 + 24), n, font=f, fill=(20, 14, 6, a))
    ft = fit(d, text, x1 - x0 - 150 - 24, 50, 32); d.text((x0 + 124, y0 + 53 - ft.size * 0.62), text, font=ft, fill=DARK + (a,))
def card(l1, l2, items, k, out):
    im = bg(); d = ImageDraw.Draw(im)
    chip = "DESI TIPS  •  SAVE KARO" if k != 3 else "SAVE KARO  •  DOST KO BHEJO"; f = fnt(40); tw = d.textlength(chip, font=f)
    d.rounded_rectangle(((W - tw) / 2 - 36, 236, (W + tw) / 2 + 36, 322), 43, fill=(255, 255, 255)); d.text(((W - tw) / 2, 252), chip, font=f, fill=(20, 14, 6))
    f1 = fit(d, l1, W - 120, 78, 44); stroke(d, (W - d.textlength(l1, font=f1)) / 2, 350, l1, f1, (255, 255, 255))
    f2 = fit(d, l2, W - 100, 112, 56); stroke(d, (W - d.textlength(l2, font=f2)) / 2, 440, l2, f2, YEL, 10)
    st = {0: ["lock"] * 5, 1: ["on"] * 3 + ["lock"] * 2, 2: ["dim"] * 3 + ["on"] * 2, 3: ["on"] * 5}[k]
    for i in range(5): pill(im, i, items[i], st[i])
    im.save(out, quality=92)
if __name__ == "__main__":
    os.makedirs("cards", exist_ok=True)
    for key, _, l1, l2, items, *_ in LISTS:
        for k in range(4): card(l1, l2, items, k, f"cards/list_{key}_{k}.jpg")
    print("cards done")
