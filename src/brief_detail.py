#!/usr/bin/env python3
"""Five-section detail image renderer. Usage: brief_detail.py <spec.json> <out.png>
Spec: {"title":"12月24日 每日简报","sections":[{"name":"技术动态","items":[
 {"title":..,"detail":".. **keyword** ..","sharp":"..","importance":8,
  "sources":[{"name":"Anthropic","level":3}]}]},
 {"name":"今日总览","items":[{"title":"技术","detail":".."}]}]}
Credibility level: 3 first-party/top wire (green), 2 mainstream (blue), 1 community (yellow).
Importance dot: red 8-10, yellow 6-7, blue 1-5. Items sorted by importance desc in-block.
"""
import sys, os, json, hashlib, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import brief_card
from brief_card import PALETTES, font, hei, rgb, background, liquid_glass, glass_pill
from PIL import Image, ImageDraw, ImageFilter

def render(spec, out):
    title = spec["title"]; date = title.split()[0]
    palette = random.Random(int(hashlib.md5(title.encode()).hexdigest(),16)).choice(PALETTES)
    W, H = 1200, 3400
    brief_card.W, brief_card.H = W, H
    img = background(palette)
    scrim = Image.new("RGBA", img.size, (0,0,0,0))
    ImageDraw.Draw(scrim).ellipse([-260,-180,W*0.98,560], fill=rgb(palette[3])+(88,))
    img.paste(Image.alpha_composite(img.convert("RGBA"), scrim.filter(ImageFilter.GaussianBlur(90))).convert("RGB"), (0,0))
    shadow = Image.new("RGBA", img.size, (0,0,0,0))
    ImageDraw.Draw(shadow).text((72,42), date, font=font(118,True), fill=(0,0,0,110))
    img.paste(Image.alpha_composite(img.convert("RGBA"), shadow.filter(ImageFilter.GaussianBlur(10))).convert("RGB"), (0,0))
    d = ImageDraw.Draw(img, "RGBA")
    d.text((72,36), date, font=font(118,True), fill=(255,255,255,255))
    y = 204
    cred = {3:((46,160,113,90),(134,239,172,200),(220,252,231,255)),
            2:((80,110,240,80),(165,180,252,190),(219,234,254,255)),
            1:((217,160,40,72),(252,211,106,180),(254,243,199,255))}
    for sec in spec["sections"]:
        items = sorted(sec["items"], key=lambda it: -it.get("importance",0))
        ph = 86 + sum(150 if it.get("sharp") else 62 for it in items) + 20
        d = liquid_glass(img, (64,y,W-64,y+ph), tint_rgb=rgb(palette[3]))
        d.text((112,y+26), sec["name"], font=hei(42,True), fill=(255,255,255,255))
        iy = y + 92
        for it in items:
            t, detail, sharp = it["title"], it.get("detail",""), it.get("sharp","")
            if not sharp:
                d.text((112,iy), t, font=hei(38,True), fill=(254,240,200,255))
                d.text((112+int(d.textlength(t,font=hei(38,True)))+24, iy+10), detail, font=font(36), fill=(226,232,240,255))
                iy += 62; continue
            imp = it.get("importance",5)
            lamp = (220,60,70) if imp>=8 else (217,160,40) if imp>=6 else (80,110,240)
            dot = Image.new("RGBA",(72,72),(0,0,0,0))
            ImageDraw.Draw(dot).ellipse([0,0,71,71], fill=lamp+(255,))
            dot = dot.resize((18,18), Image.LANCZOS)
            img.paste(dot,(84,iy+22),dot); d = ImageDraw.Draw(img,"RGBA")
            d.text((112,iy), t, font=hei(38,True), fill=(254,240,200,255))
            sx = 112 + int(d.textlength(t,font=hei(38,True))) + 18
            for s in it.get("sources",[]):
                sw = int(d.textlength(s["name"],font=hei(26,True))) + 28
                fill,edge,ink = cred[s.get("level",2)]
                glass_pill(d,[sx,iy+12,sx+sw,iy+50],fill,edge)
                d.text((sx+sw/2,iy+31), s["name"], font=hei(26,True), fill=ink, anchor="mm")
                sx += sw + 10
            x = 112
            for i,seg in enumerate(detail.split("**")):
                hl = i % 2 == 1; f = font(34); w = int(d.textlength(seg,font=f))
                if hl and seg:
                    rng = random.Random(hash(seg) & 0xffff); y0,y1 = iy+80, iy+102
                    pts = [(x-3+rng.uniform(-4,6),y0+rng.uniform(2,7)),(x+w+3+rng.uniform(-6,4),y0+rng.uniform(0,5)),
                           (x+w+3+rng.uniform(-4,6),y1-rng.uniform(0,5)),(x-3+rng.uniform(-6,4),y1-rng.uniform(2,7))]
                    layer = Image.new("RGBA",(W*2,120),(0,0,0,0))
                    ImageDraw.Draw(layer).polygon([(px*2,(py-(iy+60))*2) for px,py in pts], fill=(250,204,21,48))
                    layer = layer.resize((W,60), Image.LANCZOS)
                    img.paste(layer,(0,iy+60),layer); d = ImageDraw.Draw(img,"RGBA")
                d.text((x,iy+58), seg, font=f, fill=(255,255,255,255) if hl else (226,232,240,255))
                x += w
            inner = sharp.strip("「」").rstrip("。")
            tw = int(d.textlength("「"+inner+"」",font=font(34,True))) + 30
            layer = Image.new("RGBA",(tw,56),(0,0,0,0)); ld = ImageDraw.Draw(layer)
            ld.text((12+int(ld.textlength("「",font=font(34,True))),4), inner, font=font(34,True), fill=(252,211,106,255))
            close_x = 100 + 12 + int(ld.textlength("「"+inner,font=font(34,True)))
            layer = layer.transform(layer.size, Image.AFFINE, (1,0.22,0,0,1,0), resample=Image.BICUBIC)
            img.paste(layer,(108,iy+100),layer); d = ImageDraw.Draw(img,"RGBA")
            d.text((112,iy+104), "「", font=font(34,True), fill=(252,211,106,255))
            d.text((close_x+2,iy+104), "」", font=font(34,True), fill=(252,211,106,255))
            iy += 150
        y += ph + 26
    img.crop((0,0,W,y+14)).save(out)
    print(out)

if __name__ == "__main__":
    render(json.load(open(sys.argv[1])), sys.argv[2])
