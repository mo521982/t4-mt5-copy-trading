#!/usr/bin/env python3
"""XINHUI API 跟单推广思维导图（天蓝海洋风）— 可复现：python3 make_mindmap.py
源数据 mindmap_data.json，输出 mindmap.png（同目录）。"""
import json, math, os, random
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = json.load(open(os.path.join(HERE, "mindmap_data.json"), encoding="utf-8"))
OUT = os.path.join(HERE, "mindmap.png")
W, H = 3200, 2050
BOLD = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
REG = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
def font(size, bold=False):
    return ImageFont.truetype(BOLD if bold else REG, size, index=2)  # SC

def hex2rgb(h): return tuple(int(h[i:i+2], 16) for i in (1, 3, 5))

# --- ocean gradient background ---
img = Image.new("RGB", (W, H))
px = img.load()
top, mid, bot = (224, 242, 254), (186, 230, 253), (125, 211, 252)
for y in range(H):
    t = y / H
    c = tuple(int(top[i] + (mid[i]-top[i]) * (t*2)) if t < .5 else int(mid[i] + (bot[i]-mid[i]) * ((t-.5)*2)) for i in range(3))
    for x in range(0, W, 4):
        for dx in range(4):
            if x+dx < W: px[x+dx, y] = c
ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
# soft waves at bottom + bubbles
for k, (amp, base, alpha) in enumerate([(28, H-120, 70), (36, H-70, 90), (24, H-30, 110)]):
    pts = [(x, base + amp*math.sin(x/420 + k*1.7)) for x in range(0, W+40, 40)] + [(W, H), (0, H)]
    od.polygon(pts, fill=(2, 132, 199, alpha))
random.seed(7)
for _ in range(90):
    x, y, r = random.randint(0, W), random.randint(0, H), random.randint(4, 26)
    od.ellipse([x-r, y-r, x+r, y+r], outline=(255, 255, 255, 70), width=2)
img = Image.alpha_composite(img.convert("RGBA"), ov)
d = ImageDraw.Draw(img)

def text_center(cx, y, s, f, fill):
    d.text((cx, y), s, font=f, fill=fill, anchor="ma")

# title
text_center(W//2, 46, DATA["title"], font(78, True), (3, 64, 110))
text_center(W//2, 150, DATA["subtitle"], font(40), (3, 105, 161))

# layout
card_w, gap_y, top_y = 1245, 26, 245
col_x = [560, 560 + card_w + 70]
# card heights from line counts (header 64 + lines*46 + padding)
def card_h(c): return 64 + len(c["lines"])*46 + 30
cols = [DATA["cards_left"], DATA["cards_right"]]
col_h = [sum(card_h(c) for c in col) + gap_y*(len(col)-1) for col in cols]
avail = H - top_y - 190
scale = min(1.0, avail / max(col_h))
# center node
cx0, cy0, cw, ch = 70, top_y + int(max(col_h)*scale)//2 - 330, 400, 660
d.rounded_rectangle([cx0, cy0, cx0+cw, cy0+ch], 42, fill=(2, 110, 190))
d.rounded_rectangle([cx0, cy0, cx0+cw, cy0+ch], 42, outline=(255,255,255), width=4)
y = cy0 + 70
for i, line in enumerate(DATA["center"]):
    if not line: y += 34; continue
    f = font(62, True) if i < 2 else font(40, i >= 6)
    text_center(cx0+cw//2, y, line, f, (255, 255, 255)); y += 84 if i < 2 else 62

def draw_card(x, y, c):
    h = int(card_h(c) * scale) if scale < 1 else card_h(c)
    col = hex2rgb(c["color"])
    d.rounded_rectangle([x, y+6, x+card_w, y+h+6], 30, fill=(2, 80, 140, 60))
    d.rounded_rectangle([x, y, x+card_w, y+h], 30, fill=(255, 255, 255))
    # header with rounded top only
    d.rounded_rectangle([x, y, x+card_w, y+64], 30, fill=col)
    d.rectangle([x, y+34, x+card_w, y+64], fill=col)
    d.ellipse([x+24, y+12, x+64, y+52], outline=(255,255,255), width=3)
    d.text((x+44, y+32), c["no"], font=font(28 if len(c["no"])==1 else 22, True), fill=(255,255,255), anchor="mm")
    d.text((x+82, y+10), c["title"], font=font(40, True), fill=(255,255,255))
    ly = y + 80
    for line in c["lines"]:
        d.ellipse([x+36, ly+16, x+48, ly+28], fill=col)
        d.text((x+64, ly), line, font=font(36), fill=(30, 41, 59))
        ly += 46
    return h

for ci, col in enumerate(cols):
    y = top_y
    for c in col:
        h = draw_card(col_x[ci], y, c)
        # connector from center node to left column / between columns
        midy = y + h//2
        if ci == 0:
            d.line([(cx0+cw, cy0+ch//2), (cx0+cw+45, cy0+ch//2), (cx0+cw+45, midy), (col_x[0], midy)],
                   fill=hex2rgb(c["color"]), width=5)
        y += h + gap_y

# flow + risk footer
fy = H - 168
d.rounded_rectangle([70, fy, W-70, fy+62], 31, fill=(3, 105, 161))
text_center(W//2, fy+10, DATA["flow"], font(38, True), (255, 255, 255))
text_center(W//2, fy+80, DATA["risk"], font(32, True), (120, 53, 15))

# watermark bottom-right, small semi-transparent
wm = Image.new("RGBA", (W, H), (0,0,0,0)); wd = ImageDraw.Draw(wm)
wd.text((W-36, H-24), DATA["watermark"], font=font(30, True), fill=(255,255,255,150), anchor="rb")
img = Image.alpha_composite(img, wm).convert("RGB")
img.save(OUT, optimize=True)
print(OUT, img.size, os.path.getsize(OUT))
