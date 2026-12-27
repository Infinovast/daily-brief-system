#!/usr/bin/env python3
"""Render a liquid-glass brief card PNG from a JSON spec.

Spec: {"title": "M月D日 每日简报", "hero": str,
       "keywords": [{"text": str, "importance": 1-10}]}
Background palette is picked at random (seeded by title, so one issue
keeps one palette) from 19 curated palettes (10 film-still color cards + 9 UI/UX Pro Max conversions).
Usage: brief_card.py spec.json out.png
"""
import hashlib
import json
import random
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

REG = "/home/hatch/workspace/goals/goal/hidden_files/fonts/LXGWWenKai-Regular.ttf"
BOLD = "/home/hatch/workspace/goals/goal/hidden_files/fonts/LXGWWenKai-Medium.ttf"
W, H = 1200, 1500

# 19 palettes: [light, warm/accent, cool/accent, dark]
PALETTES = [
    ("F4E6D2", "E59654", "1F6E6A", "0A1114"),  # Tokyo Midnight
    ("FCE3C4", "E08266", "6A587B", "181722"),  # California Haze
    ("F7DFC2", "B23532", "265952", "120A0A"),  # Hong Kong 1962
    ("F8F2EC", "D6A4A8", "5E758E", "171C24"),  # Parisian Dawn
    ("FAF0DC", "E2AF6F", "9E5B34", "1A130F"),  # Arrakis Gold
    ("F2EDF6", "D47B9E", "3A589C", "0C1020"),  # Seoul Afterglow
    ("EFF4F6", "9CB8C6", "335B5E", "0D171C"),  # Nordic Winter
    ("FAF1E1", "D97B54", "5E6B47", "1C1612"),  # Roman Afternoon
    ("EAF3F5", "78B0BE", "244A73", "07111F"),  # Ocean Solitude
    ("F4F3EE", "BAB8B1", "545558", "0D0E10"),  # Silver Gelatin
    ["FAFAF9", "A16207", "1C1917", "0C0A09"],  # #4 E-commerce Luxury
    ["FEF2F2", "A16207", "DC2626", "450A0A"],  # #34 Restaurant/Food Service
    ["F8FAFC", "A16207", "1E3A8A", "1E40AF"],  # #38 Hotel/Hospitality
    ["FEF2F2", "A16207", "7C2D12", "450A0A"],  # #64 Brewery/Winery
    ["DDDCE4", "CA8A04", "1E1B4B", "090816"],  # #77 Theater/Cinema
    ["FFFBEB", "D97706", "78716C", "0F172A"],  # #93 Notes & Writing App
    ["FAF5FF", "059669", "7C3AED", "0F172A"],  # #98 Meditation & Mindfulness
    ["FFFBEB", "6366F1", "92400E", "0F172A"],  # #100 Diary & Journal App
    ["DBEBE1", "D97706", "15803D", "062612"]  # #122 Card & Board Game
]


def font(size, bold=False):
    return ImageFont.truetype(BOLD if bold else REG, size)


HEI = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
HEI_REG = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"


def hei(size, bold=False):
    return ImageFont.truetype(HEI if bold else HEI_REG, size, index=2)  # SC


def rgb(hexstr):
    return tuple(int(hexstr[i:i + 2], 16) for i in (0, 2, 4))


def blend(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def background(palette):
    light, warm, cool, dark = (rgb(c) for c in palette)
    sw, sh = 300, 375
    img = Image.new("RGB", (sw, sh))
    px = img.load()
    for y in range(sh):
        v = y / sh
        for x in range(sw):
            u = x / sw
            # warm glow left, cool glow right, light top, dark bottom
            c = blend(warm, cool, min(max((u - 0.15) / 0.7, 0), 1))
            c = blend(light, c, min(max(v / 0.45, 0), 1))
            c = blend(c, dark, 0.88 * min(max((v - 0.5) / 0.5, 0), 1) ** 1.3)
            px[x, y] = c
    img = img.resize((W, H), Image.BICUBIC).filter(ImageFilter.GaussianBlur(30))
    # film grain
    noise = Image.effect_noise((W, H), 14).convert("L")
    img = Image.blend(img, Image.merge("RGB", (noise, noise, noise)), 0.05)
    return img


def liquid_glass(img, box, radius=40, tint_rgb=(8, 16, 38)):
    """Dark Liquid Glass : deep translucent tint over a
    blurred, saturated backdrop; hairline light border; diagonal sheen;
    inner-glow bevel."""
    from PIL import ImageEnhance
    x0, y0, x1, y1 = box
    shadow = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(shadow).rounded_rectangle([x0, y0 + 6, x1, y1 + 6], radius, fill=(0, 0, 0, 110))
    img.paste(Image.alpha_composite(img.convert("RGBA"),
              shadow.filter(ImageFilter.GaussianBlur(10))).convert("RGB"), (0, 0))
    crop = img.crop(box).filter(ImageFilter.GaussianBlur(16))
    crop = ImageEnhance.Color(crop).enhance(1.7)
    crop = Image.alpha_composite(crop.convert("RGBA"),
                                 Image.new("RGBA", crop.size, tint_rgb + (64,)))
    # diagonal sheen streaks
    sheen = Image.new("L", crop.size, 0)
    sp = sheen.load()
    for yy in range(crop.size[1]):
        for xx in range(0, crop.size[0], 2):
            t = (xx / crop.size[0] * 0.7 + yy / crop.size[1] * 0.55)
            v = int(38 * max(0.0, 1 - abs(t - 0.55) / 0.28) ** 2)
            sp[xx, yy] = v
            if xx + 1 < crop.size[0]:
                sp[xx + 1, yy] = v
    crop = Image.composite(Image.new("RGBA", crop.size, (200, 220, 255, 255)), crop, sheen)
    mask = Image.new("L", crop.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, crop.size[0] - 1, crop.size[1] - 1], radius, fill=255)
    img.paste(crop, (x0, y0), mask)
    d = ImageDraw.Draw(img, "RGBA")
    for i, alpha in enumerate((45, 28, 15)):
        d.rounded_rectangle([x0 + 2 + i * 3, y0 + 2 + i * 3, x1 - 2 - i * 3, y1 - 2 - i * 3],
                            radius - 2 - i * 3, outline=(190, 215, 255, alpha), width=2)
    d.rounded_rectangle(box, radius, outline=(255, 255, 255, 55), width=2)
    return d


def glass_pill(d, box, fill, border):
    """Inner glass card: translucent tint, hairline tinted border, top glow."""
    x0, y0, x1, y1 = box
    r = (y1 - y0) // 2
    d.rounded_rectangle(box, r, fill=fill, outline=border, width=2)
    d.rounded_rectangle([x0 + 3, y0 + 3, x1 - 3, y1 - 3], r - 3,
                        outline=(255, 255, 255, 55), width=1)


def main():
    spec = json.load(open(sys.argv[1], encoding="utf-8"))
    out = sys.argv[2]
    title = spec["title"]
    date, _, kind = title.partition(" ")
    keywords = spec.get("keywords", [])

    global H
    if spec.get("wordcloud"):
        H = 1900
    seed = int(hashlib.md5(title.encode()).hexdigest(), 16)
    palette = random.Random(seed).choice(PALETTES)
    img = background(palette)
    d = ImageDraw.Draw(img, "RGBA")

    # date, dominant
    scrim = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(scrim).ellipse([-260, -180, W * 0.98, 620], fill=rgb(palette[3]) + (88,))
    img.paste(Image.alpha_composite(img.convert("RGBA"),
              scrim.filter(ImageFilter.GaussianBlur(90))).convert("RGB"), (0, 0))
    d = ImageDraw.Draw(img, "RGBA")
    y = 84
    size = 168
    while d.textlength(date, font=font(size, True)) > W - 144 and size > 60:
        size -= 8
    # soft, blurred title shadows (soft shadow)
    shadow = Image.new("RGBA", img.size, (0, 0, 0, 0))
    sd = ImageDraw.Draw(shadow)
    sd.text((72, y + 6), date, font=font(size, True), fill=(0, 0, 0, 110))
    ty = y + size + 48
    if kind:
        sd.text((76, ty + 4), kind, font=font(62, True), fill=(0, 0, 0, 100))
        ty += 92
    if spec.get("hero"):
        sd.text((76, ty + 4), spec["hero"], font=font(46, True), fill=(0, 0, 0, 100))
    img.paste(Image.alpha_composite(img.convert("RGBA"),
              shadow.filter(ImageFilter.GaussianBlur(10))).convert("RGB"), (0, 0))
    d = ImageDraw.Draw(img, "RGBA")
    d.text((72, y), date, font=font(size, True), fill=(255, 255, 255, 255))
    y += size + 48
    if kind:
        d.text((76, y), kind, font=font(62, True), fill=(255, 255, 255, 245))
        y += 92
    if spec.get("hero"):
        d.text((76, y), spec["hero"], font=font(46, True), fill=(255, 255, 255, 240))
        y += 76

    if keywords:
        # measure pill rows inside the glass panel
        inner_x, inner_w = 112, W - 224
        rows, row, x = [], [], inner_x
        for k in keywords:
            kt = k["text"] if isinstance(k, dict) else k
            w = int(d.textlength(kt, font=hei(40, True))) + 64
            if x + w > inner_x + inner_w and row:
                rows.append(row); row, x = [], inner_x
            row.append((k, kt, w)); x += w + 18
        if row:
            rows.append(row)
        panel_y = y + 28
        panel_h = H - 64 - panel_y
        d = liquid_glass(img, (64, panel_y, W - 64, panel_y + panel_h), tint_rgb=rgb(palette[3]))

        def tint(imp):
            if imp is None: return (120, 150, 220, 56)
            if imp >= 8: return (220, 60, 70, 78)       # red glass
            if imp >= 6: return (217, 160, 40, 72)      # yellow glass
            return (80, 110, 240, 78)                   # blue glass

        def edge(imp):
            if imp is None: return (170, 195, 255, 140)
            if imp >= 8: return (252, 165, 165, 190)
            if imp >= 6: return (252, 211, 106, 190)
            return (165, 180, 252, 190)

        def ink(imp):
            if imp is None: return (226, 232, 240, 255)
            if imp >= 8: return (254, 202, 202, 255)
            if imp >= 6: return (253, 230, 138, 255)
            return (199, 210, 254, 255)

        py = panel_y + 48
        row_gap = 18
        for row in rows:
            x = inner_x
            total = sum(w for _, _, w in row) + 18 * (len(row) - 1)
            scale = inner_w / total
            for k, kt, w in row:
                w = int(w * scale)
                imp = k.get("importance") if isinstance(k, dict) else None
                glass_pill(d, [x, py, x + w, py + 72], tint(imp), edge(imp))
                d.text((x + w / 2, py + 36), kt, font=hei(40, True),
                       fill=ink(imp), anchor="mm")
                x += w + 18
            py += 72 + row_gap
        if any(isinstance(k, dict) and k.get("importance") is not None for k in keywords):
            lx = inner_x
            for label, imp in [("重要度 8-10", 9), ("6-7", 6), ("1-5", 3)]:
                glass_pill(d, [lx, py + 6, lx + 36, py + 32], tint(imp), edge(imp))
                d.text((lx + 46, py + 2), label, font=font(27), fill=(203, 213, 225, 255))
                lx += 46 + int(d.textlength(label, font=font(27))) + 42
            py += 58
        cloud = spec.get("wordcloud") or []
        if cloud:
            d.line([inner_x, py + 6, inner_x + inner_w, py + 6], fill=(255, 255, 255, 70), width=2)
            top, bottom = py + 14, panel_y + panel_h - 30
            # WordCloudLexicon style: hottest word at the center, spiral
            # dense packing outward; size by weight, color/alpha fade with
            # distance from center (continuous gradient into the background).
            import math
            words = sorted(cloud, key=lambda w: -w.get("weight", 1))
            wmax = max(w.get("weight", 1) for w in words)
            cx0, cy0 = inner_x + inner_w / 2, (top + bottom) / 2
            max_r = math.hypot(inner_w / 2, (bottom - top) / 2)
            placed_rects = []
            for wd in words:
                ratio = wd.get("weight", 1) / wmax
                size = int(30 + 66 * ratio)
                fnt = font(size, ratio >= 0.7)
                tw = int(d.textlength(wd["text"], font=fnt))
                th = size
                # spiral search for a free spot, center first
                spot = None
                for step in range(9000):
                    ang = step * 0.35
                    rad = step * 0.85
                    px = cx0 + rad * math.cos(ang) * 1.25
                    py_ = cy0 + rad * math.sin(ang) * 0.82
                    rect = (px - tw / 2 - 10, py_ - th / 2 - 6,
                            px + tw / 2 + 10, py_ + th / 2 + 6)
                    if rect[0] < inner_x or rect[2] > inner_x + inner_w:
                        continue
                    if rect[1] < top or rect[3] > bottom:
                        continue
                    if any(not (rect[2] < r[0] or rect[0] > r[2] or
                                rect[3] < r[1] or rect[1] > r[3])
                           for r in placed_rects):
                        continue
                    spot = (px, py_, rect)
                    break
                if spot is None:
                    continue
                px, py_, rect = spot
                placed_rects.append(rect)
                dist = min(math.hypot(px - cx0, py_ - cy0) / max_r, 1.0)
                alpha = int(255 - 150 * dist)
                col = blend((255, 255, 255), rgb(palette[1]), dist * 0.85)
                # important words reuse their keyword importance color
                for k in keywords:
                    if isinstance(k, dict) and k.get("importance") is not None and \
                            (wd["text"] in k["text"] or k["text"] in wd["text"]):
                        col = tint(k["importance"])[:3]
                        alpha = max(alpha, 235)
                        break
                d.text((px, py_ - size / 2), wd["text"], font=fnt,
                       fill=col + (alpha,), anchor="ma")
    if out.lower().endswith((".jpg",".jpeg")):
        img.resize((1080,int(img.height*1080/img.width)), Image.LANCZOS).convert("RGB").save(out, quality=88, optimize=True, progressive=True)
    else:
        img.save(out)
    print(out, img.size, palette)


if __name__ == "__main__":
    main()
