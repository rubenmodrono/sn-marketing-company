#!/usr/bin/env python3
"""Genera stories 1080x1920 en estilo glitch b1nary.
Uso: stories_pack.py <spec.json> <out_dir>
spec = lista de {"id","src":"ruta .jpg (still del set)","lines":[["TEXTO",cy],...],"badge":"texto pequeño abajo"}
Necesita Pillow, ffmpeg y las fuentes de b1nary/branding/fuentes."""
import json, subprocess, sys, os, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "render3.py")).read().rsplit("\nmain()", 1)[0]
src = src.replace('F = "/tmp/claude-0/b1/fonts/ttf/"', 'F = os.path.join(HERE, "..", "branding", "fuentes") + "/"')
exec(src)
W, H = 1080, 1920
def background(still, out):
    fc = ("[0:v]split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=40:3,eq=brightness=-0.25:saturation=0.7[bg];"
          "[b]scale=1776:-2,crop=1080:1000:'(iw*0.43)-540':(ih-1000)/2,eq=contrast=1.12:saturation=1.1,colorbalance=bs=0.06:rm=0.04,unsharp=5:5:0.7[fg];"
          "[bg][fg]overlay=0:460,vignette=PI/5[o]")
    subprocess.run(["ffmpeg","-v","error","-y","-i",still,"-filter_complex",fc,"-map","[o]","-frames:v","1",out],check=True)
def main_pack():
    spec = json.load(open(sys.argv[1])); outd = sys.argv[2]; os.makedirs(outd, exist_ok=True)
    mono = font("space-mono-latin-700", 92); small = font("space-mono-latin-400", 34); tiny = font("space-mono-latin-400", 26)
    for s in spec:
        bg = f"{outd}/_bg_{s['id']}.png"; background(s["src"], bg)
        img = Image.open(bg).convert("RGBA")
        random.seed(s["id"]); layer = Image.new("RGBA", (W, H), (0,0,0,0))
        bits = "".join(random.choice("01") for _ in range(40))
        draw_centered(layer, bits, tiny, 150, fill=(255,255,255,70), tracking=4)
        for txt, cy in s["lines"]:
            txt = txt.upper(); rnd = random.Random(txt)
            cols = [(255,221,0,255) if (c.isalnum() and rnd.random() < 0.28) else None for c in txt]
            draw_centered(layer, txt, mono, cy, tracking=2, glow=6, stroke=1, colors=cols, maxw=1000)
        draw_centered(layer, "b1nary", font("space-mono-latin-700", 48), 1560, tracking=12)
        if s.get("badge"): draw_centered(layer, s["badge"].upper(), small, 1640, fill=(255,221,0,255), tracking=4, maxw=1000)
        img.alpha_composite(layer); img.convert("RGB").save(f"{outd}/story-{s['id']}.jpg", quality=93); os.remove(bg)
        print(f"{outd}/story-{s['id']}.jpg")
main_pack()
