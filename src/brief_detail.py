#!/usr/bin/env python3
"""Five-section detail image renderer. Usage: brief_detail.py <spec.json> <out.png>
Spec: {"title":"12月24日 每日简报","sections":[{"name":"技术动态","items":[
 {"title":..,"detail":".. **keyword** ..","sharp":"..","importance":8,
  "sources":[{"name":"Anthropic","level":3}]}]},
 {"name":"今日总览","items":[{"title":"技术","detail":".."}]}]}
Credibility level: 3 first-party/top wire (green), 2 mainstream (blue), 1 community (yellow).
Importance dot: red 8-10, yellow 6-7, blue 1-5. Items sorted by importance desc in-block.
"""
import sys, os, json, hashlib, random, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import brief_card
from brief_card import PALETTES, font, hei, rgb, background, liquid_glass, glass_pill
from PIL import Image, ImageDraw, ImageFilter

def render(spec, out):
    title = spec["title"]; date = title.split()[0]
    palette = random.Random(int(hashlib.md5(title.encode()).hexdigest(),16)).choice(PALETTES)
    secs=[x for x in spec["sections"] if "总览" not in x["name"]]
    H = 118 + sum(24+sum(242 if it.get("sharp") else 62 for it in sec["items"])+8+40 for sec in secs) + 40
    W = 1200
    brief_card.W, brief_card.H = W, H
    img = background(palette)
    scrim = Image.new("RGBA", img.size, (0,0,0,0))
    ImageDraw.Draw(scrim).ellipse([-260,-180,W*0.98,560], fill=rgb(palette[3])+(88,))
    img.paste(Image.alpha_composite(img.convert("RGBA"), scrim.filter(ImageFilter.GaussianBlur(90))).convert("RGB"), (0,0))
    d = ImageDraw.Draw(img, "RGBA")
    import datetime as _dt
    full = spec.get("full_date") or f"{_dt.date.today().year}年{date}"
    d.text((W//2, 59), full, font=font(56,True), fill=(255,255,255,220), anchor="mm")
    y = 118
    cred = {3:((46,160,113,90),(134,239,172,200),(220,252,231,255)),
            2:((80,110,240,80),(165,180,252,190),(219,234,254,255)),
            1:((217,160,40,72),(252,211,106,180),(254,243,199,255))}
    for sec in [x for x in spec["sections"] if "总览" not in x["name"]]:
        items = sorted(sec["items"], key=lambda it: -it.get("importance",0))
        ph = 24 + sum(242 if it.get("sharp") else 62 for it in items) + 8
        d = liquid_glass(img, (64,y,W-64,y+ph), tint_rgb=rgb(palette[3]))
        en = {"技术动态":"TECH","财经要点":"FINANCE","时政观察":"POLITICS","社区讨论":"COMMUNITY","本周精华":"WEEK","本月精华":"MONTH"}.get(sec["name"],"")
        if en:
            wm = Image.new("RGBA", img.size, (0,0,0,0)); wd = ImageDraw.Draw(wm)
            wf = hei(132,True); ww = wd.textlength(en, font=wf)
            wd.text((W-96-ww, y+ph-168), en, font=wf, fill=(255,255,255,40), stroke_width=2, stroke_fill=(255,255,255,72))
            img.paste(Image.alpha_composite(img.convert("RGBA"), wm).convert("RGB"), (0,0))
            d = ImageDraw.Draw(img, "RGBA")
        iy = y + 24
        for it in items:
            t, detail, sharp = it["title"], it.get("detail",""), it.get("sharp","")
            if not sharp:
                d.text((112,iy), t, font=hei(46,True), fill=(254,240,200,255))
                d.text((112+int(d.textlength(t,font=hei(46,True)))+24, iy+10), detail, font=font(42), fill=(226,232,240,255))
                iy += 62; continue
            imp = it.get("importance",5)
            lamp = (220,60,70) if imp>=8 else (217,160,40) if imp>=6 else (80,110,240)
            dot = Image.new("RGBA",(72,72),(0,0,0,0))
            ImageDraw.Draw(dot).ellipse([0,0,71,71], fill=lamp+(255,))
            dot = dot.resize((18,18), Image.LANCZOS)
            img.paste(dot,(84,iy+26),dot); d = ImageDraw.Draw(img,"RGBA")
            ABBR = {"OpenAI":"OAI","半岛电视台":"半岛","Reuters":"路透","Dow Jones":"道琼斯","读卖新闻":"读卖","朝日新闻":"朝日","月之暗面":"Kimi","Hacker News":"HN","Blumefield":"Blume","新华社":"新华","法新社":"法新","香港01":"港01"}
            srcs = [dict(x) for x in it.get("sources",[])]
            for x in srcs:
                n = x["name"]
                # remove only attribution-style mentions; keep modifiers that affect accuracy (e.g. Anthropic模型)
                t = re.sub(r"^" + re.escape(n) + r"[：:]\s*", "", t)
                t = re.sub(r"^" + re.escape(n) + r"(?=热议|比|称|报道)", "", t)
                t = re.sub(r"据" + re.escape(n) + r"(报道|消息)?[，,]?\s*", "", t)
            def capw(ss): return sum(int(d.textlength(x["name"],font=hei(30,True)))+38 for x in ss)
            # abbreviate sources (longest first) before ever shrinking the title
            for x in sorted(srcs, key=lambda z: -len(z["name"])):
                if d.textlength(t, font=hei(46,True)) + capw(srcs) <= W-224: break
                if x["name"] in ABBR: x["name"] = ABBR[x["name"]]
            tsize = 46
            while tsize > 34 and d.textlength(t, font=hei(tsize,True)) + capw(srcs) > W-224:
                tsize -= 1
            d.text((112,iy), t, font=hei(tsize,True), fill=(254,240,200,255))
            sx = 112 + int(d.textlength(t,font=hei(tsize,True))) + 18
            for s in srcs:
                sw = int(d.textlength(s["name"],font=hei(30,True))) + 28
                fill,edge,ink = cred[s.get("level",2)]
                glass_pill(d,[sx,iy+13,sx+sw,iy+57],fill,edge)
                d.text((sx+sw/2,iy+35), s["name"], font=hei(30,True), fill=ink, anchor="mm")
                sx += sw + 10
            x = 112
            dsize = 42
            for i,seg in enumerate(detail.split("**")):
                hl = i % 2 == 1; f = font(dsize); w = int(d.textlength(seg,font=f))
                if hl and seg:
                    rng = random.Random(hash(seg) & 0xffff); y0,y1 = iy+110, iy+136
                    pts = [(x-3+rng.uniform(-4,6),y0+rng.uniform(2,7)),(x+w+3+rng.uniform(-6,4),y0+rng.uniform(0,5)),
                           (x+w+3+rng.uniform(-4,6),y1-rng.uniform(0,5)),(x-3+rng.uniform(-6,4),y1-rng.uniform(2,7))]
                    layer = Image.new("RGBA",(W*2,120),(0,0,0,0))
                    ImageDraw.Draw(layer).polygon([(px*2,(py-(iy+86))*2) for px,py in pts], fill=(250,204,21,90))
                    layer = layer.resize((W,60), Image.LANCZOS)
                    img.paste(layer,(0,iy+86),layer); d = ImageDraw.Draw(img,"RGBA")
                d.text((x,iy+84), seg, font=f, fill=(255,255,255,255))
                x += w
            inner = sharp.strip("「」").rstrip("。")
            tw = int(d.textlength("「"+inner+"」",font=font(42,True))) + 30
            layer = Image.new("RGBA",(tw,56),(0,0,0,0)); ld = ImageDraw.Draw(layer)
            ld.text((12+int(ld.textlength("「",font=font(42,True))),4), inner, font=font(42,True), fill=(252,211,106,255))
            total = int(d.textlength("「"+inner+"」",font=font(42,True)))
            ox = (W - total)//2 - 16
            close_x = ox - 12 + 12 + int(ld.textlength("「"+inner,font=font(42,True)))
            layer = layer.transform(layer.size, Image.AFFINE, (1,0.22,0,0,1,0), resample=Image.BICUBIC)
            img.paste(layer,(ox-4,iy+164),layer); d = ImageDraw.Draw(img,"RGBA")
            d.text((ox,iy+168), "「", font=font(42,True), fill=(252,211,106,255))
            d.text((close_x+2,iy+169), "」", font=font(42,True), fill=(252,211,106,255))
            iy += 242
        y += ph + 40
    img = img.crop((0,0,W,y))
    if out.lower().endswith((".jpg",".jpeg")):
        img.resize((1080,int(img.height*1080/img.width)), Image.LANCZOS).convert("RGB").save(out, quality=88, optimize=True, progressive=True)
    else:
        img.save(out)
    print(out)

if __name__ == "__main__":
    render(json.load(open(sys.argv[1])), sys.argv[2])
