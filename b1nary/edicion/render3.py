#!/usr/bin/env python3
"""b1nary reels v3: animated typography styles. Usage: render3.py <spec.json> <id> <style> <out.mp4> [maxdur]
styles: flyer | gothic | glitch"""
import json, subprocess, sys, os, math, random, shutil
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops

F = "/tmp/claude-0/b1/fonts/ttf/"
SRC = "/tmp/claude-0/b1/dl/src.mov"
W, H, FPS = 1080, 1920, 30
FG_H = 1000
VID_Y = (H - FG_H) // 2
BPM = 125.0
BEAT = 60 / BPM


def font(name, size):
    return ImageFont.truetype(F + name + ".ttf", size)


def ease_out(x):
    x = max(0.0, min(1.0, x))
    return 1 - (1 - x) ** 3


def draw_centered(img, text, fnt, cy, fill=(255, 255, 255, 255), tracking=0, scale=1.0, glow=0, alpha=1.0, stroke=0, colors=None, maxw=None):
    if alpha <= 0:
        return
    # render text to its own layer, with tracking
    tmp = Image.new("RGBA", (W * 2, 400), (0, 0, 0, 0))
    d = ImageDraw.Draw(tmp)
    x = 20
    for ci, ch in enumerate(text):
        col = colors[ci] if colors and ci < len(colors) and colors[ci] else fill
        d.text((x, 100), ch, font=fnt, fill=col, stroke_width=stroke, stroke_fill=col)
        x += d.textlength(ch, font=fnt) + tracking + stroke
    bbox = tmp.getbbox()
    if not bbox:
        return
    layer = tmp.crop(bbox)
    if maxw and layer.width * scale > maxw:
        scale = maxw / layer.width
    if scale != 1.0:
        layer = layer.resize((max(1, int(layer.width * scale)), max(1, int(layer.height * scale))), Image.LANCZOS)
    if alpha < 1:
        a = layer.split()[3].point(lambda v: int(v * alpha))
        layer.putalpha(a)
    px = (W - layer.width) // 2
    py = int(cy - layer.height / 2)
    if glow:
        g = Image.new("RGBA", img.size, (0, 0, 0, 0))
        g.alpha_composite(layer, (px, py))
        g = g.filter(ImageFilter.GaussianBlur(glow))
        img.alpha_composite(g)
        img.alpha_composite(g)
    img.alpha_composite(layer, (max(0, px), py))
    return layer.width


def beat_pulse(t, t0):
    if t < t0:
        return 0
    ph = ((t - t0) % BEAT) / BEAT
    return math.exp(-ph * 6)


# ---------- styles ----------

def style_flyer(img, t, lines, dur):
    big = font("unbounded-latin-800", 84)
    small = font("space-mono-latin-700", 30)
    draw_centered(img, "B2B  ·  LIVE FROM HOME", small, 150, fill=(255, 255, 255, 200), tracking=6)
    ys = [270, 370, 470]
    for i, ln in enumerate(lines):
        if t < ln["from"] or t > ln.get("to", dur):
            continue
        k = ease_out((t - ln["from"]) / 0.22)
        sc = 1.35 - 0.35 * k
        draw_centered(img, ln["t"].upper(), big, ln.get("cy", ys[min(i, 2)]), scale=sc, alpha=min(1, k * 1.6), glow=10, tracking=-2)
    bf = font("unbounded-latin-800", 46)
    draw_centered(img, "B1NARY", bf, VID_Y + FG_H + 70, fill=(255, 255, 255, 235), tracking=10)
    draw_centered(img, "techno · progressive · madrid", small, VID_Y + FG_H + 130, fill=(255, 255, 255, 140), tracking=2)


def style_gothic(img, t, lines, dur):
    goth = font("unifrakturmaguntia-latin-400", 120)
    mono = font("space-mono-latin-400", 34)
    ys = [280, 400, 500]
    for i, ln in enumerate(lines):
        if t < ln["from"] or t > ln.get("to", dur):
            continue
        dt = t - ln["from"]
        # strobe-in: flicker 4 frames then hold
        fr = int(dt * FPS)
        if fr < 6 and fr % 2 == 1:
            continue
        f = goth if i == 0 else mono
        txt = ln["t"] if i == 0 else ln["t"].upper()
        draw_centered(img, txt, f, ln.get("cy", ys[min(i, 2)]), glow=14 if i == 0 else 6,
                      fill=(240, 240, 255, 255), tracking=0 if i == 0 else 8)
    bf = font("unifrakturmaguntia-latin-400", 70)
    draw_centered(img, "b1nary", bf, VID_Y + FG_H + 80, glow=10)


def style_glitch(img, t, lines, dur):
    mono = font("space-mono-latin-700", 92)
    tiny = font("space-mono-latin-400", 26)
    random.seed(int(t * FPS))
    # binary ticker
    bits = "".join(random.choice("01") for _ in range(40))
    draw_centered(img, bits, tiny, 150, fill=(255, 255, 255, 70), tracking=4)
    ys = [280, 370, 460]
    t0 = 0.2
    pulse = beat_pulse(t, t0)
    for i, ln in enumerate(lines):
        if t < ln["from"] or t > ln.get("to", dur):
            continue
        txt = ln["t"].upper()
        rnd = random.Random(txt)
        ycols_full = [(255, 221, 0, 255) if (c.isalnum() and rnd.random() < 0.28) else None for c in txt]
        random.seed(int(t * FPS))
        n = int((t - ln["from"]) / 0.035)  # typewriter
        shown = txt[:n]
        ycols = ycols_full[:n]
        cursor = "_" if (n < len(txt) or int(t * 2) % 2 == 0) and i == len([l for l in lines if l["from"] <= t]) - 1 else ""
        cy = ln.get("cy", ys[min(i, 2)])
        if cy > VID_Y + FG_H // 2 and shown:
            ImageDraw.Draw(img).rectangle([0, cy - 55, W, cy + 55], fill=(0, 0, 0, 170))
        if pulse > 0.6:
            off = int(10 * pulse)
            draw_centered(img, shown + cursor, mono, cy, fill=(255, 40, 80, 170), tracking=2, alpha=1, stroke=1, maxw=1000)
            layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
            draw_centered(layer, shown + cursor, mono, cy, fill=(0, 230, 255, 170), tracking=2, stroke=1, maxw=1000)
            img.alpha_composite(ImageChops.offset(layer, off, 0))
        draw_centered(img, shown + cursor, mono, cy, tracking=2, glow=6, stroke=1, colors=ycols, maxw=1000)
    bf = font("space-mono-latin-700", 48)
    draw_centered(img, "b1nary", bf, VID_Y + FG_H + 70, tracking=12)
    draw_centered(img, "01100010 00110001", tiny, VID_Y + FG_H + 125, fill=(255, 255, 255, 110), tracking=4)


STYLES = {"flyer": style_flyer, "gothic": style_gothic, "glitch": style_glitch}


def main():
    spec = json.load(open(sys.argv[1]))[sys.argv[2]]
    style = sys.argv[3]
    out = sys.argv[4]
    dur = float(sys.argv[5]) if len(sys.argv) > 5 else spec["dur"]
    fdir = f"/tmp/claude-0/b1/frames_{sys.argv[2]}_{style}"
    shutil.rmtree(fdir, ignore_errors=True)
    os.makedirs(fdir)
    n = int(dur * FPS)
    for k in range(n):
        t = k / FPS
        img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        STYLES[style](img, t, spec["texts"], dur)
        img.save(f"{fdir}/{k:05d}.png", compress_level=1)
    grade = {
        "flyer": "eq=contrast=1.12:saturation=1.15:gamma=0.95",
        "gothic": "eq=contrast=1.18:saturation=0.75:gamma=0.92,colorbalance=bs=0.08:rs=-0.04",
        "glitch": "eq=contrast=1.12:saturation=1.1,colorbalance=bs=0.06:rm=0.04",
    }[style]
    fc = ";".join([
        "[0:v]split[a][b]",
        "[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=40:3,eq=brightness=-0.25:saturation=0.7[bg]",
        f"[b]scale=w='trunc(1776*(1+0.06*t/{dur})/2)*2':h=-2:eval=frame,crop=1080:{FG_H}:'(iw*0.43)-540':(ih-{FG_H})/2,{grade},unsharp=5:5:0.7[fg]",
        f"[bg][fg]overlay=0:{VID_Y},vignette=PI/5,noise=alls=4:allf=t[v0]",
        "[v0][1:v]overlay=0:0[v1]",
        f"[2:v]format=rgba,fade=t=in:st={dur-2.2}:d=0.5:alpha=1[lg]",
        "[v1][lg]overlay=0:0,format=yuv420p[vout]",
        f"[0:a]loudnorm=I=-12:TP=-1:LRA=9,afade=t=out:st={dur-0.7}:d=0.7[aout]",
    ])
    cmd = ["ffmpeg", "-v", "error", "-y", "-ss", str(spec["start"]), "-t", str(dur), "-i", SRC,
           "-framerate", str(FPS), "-i", f"{fdir}/%05d.png",
           "-loop", "1", "-framerate", str(FPS), "-t", str(dur), "-i", "/tmp/claude-0/b1/endcard.png", "-filter_complex", fc,
           "-map", "[vout]", "-map", "[aout]", "-r", "30", "-t", str(dur), "-c:v", "libx264", "-preset", "medium", "-crf", "22", "-maxrate", "9M", "-bufsize", "18M",
           "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", out]
    subprocess.run(cmd, check=True)
    shutil.rmtree(fdir, ignore_errors=True)
    print(out)


main()
