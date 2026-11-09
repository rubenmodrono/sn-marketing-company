#!/usr/bin/env python3
"""Cabina Roja v3: tipografía animada. Uso: render_v3.py spec.json
spec = {"out","src","ss","dur"(<=15),"bpm":130,"font":"anton|bungee|rubik|bowl","top":"nØr3mors3 · Madrid",
        "words":[[texto,t0,t1,"rojo"|"blanco"],...]}   ('\\n' separa líneas, '●' = punto rojo de S[🔴]LO)
Efectos: cada línea entra con rebote y escala (con desenfoque de movimiento), cortes en tira horizontal al entrar,
pulso al compás (bpm), vibración ligera, losa roja que se barre de izquierda a derecha."""
import json, math, random, subprocess, sys, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H, FPS = 1080, 1920, 30
HERE = os.path.dirname(os.path.abspath(__file__)); FD = os.path.join(HERE, "..", "fuentes")
FONTS = {"anton": ("Anton-Regular.ttf", 190), "bungee": ("Bungee-Regular.ttf", 130), "rubik": ("RubikGlitch-Regular.ttf", 150), "bowl": ("BowlbyOne-Regular.ttf", 130)}
RED, BONE = (229, 9, 20), (242, 240, 234)
def ease_back(x):
    c1 = 1.9; c3 = c1 + 1; x = min(max(x, 0), 1); return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2
def line_img(txt, font, color, slab):
    d0 = ImageDraw.Draw(Image.new("RGBA", (10, 10))); parts = txt.split("●"); ow = d0.textlength("O", font=font)
    tw = int(sum(d0.textlength(p, font=font) for p in parts) + ow * (len(parts) - 1)); pad = 36
    asc, desc = font.getmetrics(); im = Image.new("RGBA", (tw + pad * 2, asc + desc + pad), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if slab: d.rectangle((0, 8, im.width, im.height - 8), fill=RED + (255,))
    x = pad; y = pad // 2 - 4; fill = BONE if not slab else (255, 255, 255)
    for j, p in enumerate(parts):
        d.text((x, y), p, font=font, fill=fill + (255,), stroke_width=0 if slab else 6, stroke_fill=(0, 0, 0, 255)); x += d.textlength(p, font=font)
        if j < len(parts) - 1:
            bb = font.getbbox("O"); r = (bb[3] - bb[1]) / 2 * 0.86; cy = y + (bb[1] + bb[3]) / 2; cx = x + ow / 2
            d.ellipse((cx - r - 6, cy - r - 6, cx + r + 6, cy + r + 6), fill=(0, 0, 0, 255)); d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=RED + (255,)); x += ow
    if im.width > W - 120:   # ajusta al ancho de pantalla
        k = (W - 120) / im.width; im = im.resize((int(im.width * k), int(im.height * k)), Image.LANCZOS)
    return im
def main():
    spec = json.load(open(sys.argv[1])); dur = min(spec.get("dur", 15), 15); n = int(dur * FPS); bpm = spec.get("bpm", 130); beat = 60 / bpm
    fname, size = FONTS[spec.get("font", "anton")]; font = ImageFont.truetype(os.path.join(FD, fname), size)
    phrases = []
    for txt, a, b, col in spec["words"]:
        lines = txt.upper().split("\n"); imgs = [line_img(l, font, col, col == "rojo") for l in lines]
        phrases.append((a, b, imgs, col))
    cmd = ["ffmpeg", "-v", "error", "-y", "-ss", str(spec["ss"]), "-t", str(dur), "-i", spec["src"],
           "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-"]
    top = spec.get("top", "nØr3mors3").replace("'", "").replace(":", " ")
    mono = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
    mu = float(spec.get("muffle", 0))   # POV de entrada: sonido apagado de calle y luz que sube durante 'muffle' s
    ramp = (f"eq=eval=frame:brightness='-0.55*max(0,1-t/{mu})':contrast=1.18:saturation=0.92," if mu else "eq=contrast=1.18:saturation=0.92:brightness=-0.03,")
    lp = (f"lowpass=f=320:enable='lt(t,{mu})',volume=0.8:enable='lt(t,{mu})'," if mu else "")
    fc = ("[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,fps=30," + ramp +
          f"zoompan=z='1+0.06*on/{n}':d=1:s=1080x1920:fps=30,noise=alls=5:allf=t,vignette=PI/4.5[v0];[v0][1:v]overlay=0:0:shortest=1[v1];"
          f"[v1]drawtext=fontfile={mono}:text='{top}':x=78:y=232:fontsize=38:fontcolor=white@0.92:shadowcolor=black:shadowx=2:shadowy=2,"
          "drawbox=x=78:y=300:w=22:h=22:color=0xE50914@1:t=fill:enable='lt(mod(t,1),0.6)',"
          "drawtext=fontfile=" + mono + ":text='REC 00\\:%{eif\\:t\\:d\\:2}':x=116:y=294:fontsize=30:fontcolor=white@0.9:shadowcolor=black:shadowx=2:shadowy=2[vo];"
          "[0:a]aresample=48000,aformat=channel_layouts=stereo," + lp + "loudnorm=I=-13:TP=-1,afade=t=out:st=" + str(max(dur - 0.7, 0)) + ":d=0.7[ao]")
    cmd += ["-filter_complex", fc, "-map", "[vo]", "-map", "[ao]", "-t", str(dur), "-c:v", "libx264", "-preset", "medium", "-crf", "23", "-maxrate", "9M", "-bufsize", "18M",
            "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", spec["out"]]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE); rnd = random.Random(7)
    for f in range(n):
        t = f / FPS; canvas = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        for a, b, imgs, col in phrases:
            if not (a <= t < b): continue
            lt = t - a; total_h = sum(i.height for i in imgs) * 0.86; y = 1010 - total_h / 2
            pulse = 1 + 0.045 * math.exp(-((lt % beat) / beat) * 7)          # golpe al compás
            for k, im in enumerate(imgs):
                lk = lt - k * 0.09                                          # entrada escalonada por línea
                if lk < 0: y += im.height * 0.86; continue
                e = ease_back(lk / 0.32); sc = max(e, 0.01) * (1 if lk > 0.32 else 1.0) * pulse * (1 + 0.012 * math.sin(t * 9))
                layer = im
                if lk < 0.32:                                               # desenfoque de movimiento y barrido de losa al entrar
                    layer = im.filter(ImageFilter.GaussianBlur(max(0, (0.32 - lk) * 14)))
                    if col == "rojo":
                        cut = int(im.width * min(1, lk / 0.22)); m = Image.new("L", im.size, 0); m.paste(255, (0, 0, cut, im.height))
                        layer = Image.composite(layer, Image.new("RGBA", im.size, (0, 0, 0, 0)), m)
                nw, nh = max(1, int(im.width * sc)), max(1, int(im.height * sc)); layer = layer.resize((nw, nh), Image.LANCZOS)
                if lk < 0.14 or (lt % (beat * 4)) < 0.05:                   # cortes en tira (glitch corto)
                    arr = np.array(layer); h = arr.shape[0]; 
                    for _ in range(4):
                        y0 = rnd.randrange(0, max(1, h - 20)); hh = rnd.randrange(8, 36); arr[y0:y0 + hh] = np.roll(arr[y0:y0 + hh], rnd.randrange(-40, 40), axis=1)
                    layer = Image.fromarray(arr)
                jx = rnd.randint(-3, 3) if (lt % beat) < 0.07 else 0         # vibración en el golpe
                px = int(60 - (nw - im.width) / 2 + jx); py = int(y - (nh - im.height * 0.86) / 2)
                canvas.alpha_composite(layer, (max(px, -layer.width + 1), py)) if px >= 0 and py >= 0 else canvas.paste(layer, (px, py), layer)
                y += im.height * 0.86
        p.stdin.write(canvas.tobytes())
    p.stdin.close(); p.wait(); print(spec["out"])
main()
