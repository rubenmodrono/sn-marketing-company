#!/usr/bin/env python3
"""Render b1nary reels v2. Usage: render2.py <spec.json> <id> <outdir>"""
import json, subprocess, sys, os
from PIL import Image, ImageDraw, ImageFont

SRC = "/tmp/claude-0/b1/dl/src.mov"
INTER_SB = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
MONO = "/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-Bold.ttf"
W, H = 1080, 1920
FG_H = 1000
VID_Y = (H - FG_H) // 2  # 460
TMP = "/tmp/claude-0/b1/png"
os.makedirs(TMP, exist_ok=True)


def text_png(path, text, style):
    img = Image.new("RGBA", (W, 260), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    if style == "pill":
        f = ImageFont.truetype(INTER_SB, 56)
        bb = d.textbbox((0, 0), text, font=f)
        tw, th = bb[2] - bb[0], bb[3] - bb[1]
        px, py = 40, 26
        x0 = (W - tw) // 2 - px
        y0 = (260 - th) // 2 - py
        d.rounded_rectangle([x0, y0, x0 + tw + 2 * px, y0 + th + 2 * py], radius=28, fill=(0, 0, 0, 225))
        d.text(((W - tw) // 2 - bb[0], (260 - th) // 2 - bb[1]), text, font=f, fill=(255, 255, 255, 255))
    else:  # minimal: lowercase white, soft shadow
        f = ImageFont.truetype(INTER_SB, 60)
        bb = d.textbbox((0, 0), text, font=f)
        tw, th = bb[2] - bb[0], bb[3] - bb[1]
        x, y = (W - tw) // 2 - bb[0], (260 - th) // 2 - bb[1]
        sh = Image.new("RGBA", img.size, (0, 0, 0, 0))
        ImageDraw.Draw(sh).text((x + 3, y + 4), text, font=f, fill=(0, 0, 0, 170))
        from PIL import ImageFilter
        sh = sh.filter(ImageFilter.GaussianBlur(5))
        img = Image.alpha_composite(sh, img)
        d = ImageDraw.Draw(img)
        d.text((x, y), text, font=f, fill=(255, 255, 255, 255))
    img.save(path)


def brand_png(path):
    img = Image.new("RGBA", (W, 120), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    f = ImageFont.truetype(MONO, 40)
    t = "b1nary"
    bb = d.textbbox((0, 0), t, font=f)
    d.text(((W - (bb[2] - bb[0])) // 2, 30), t, font=f, fill=(255, 255, 255, 190))
    img.save(path)


def main():
    spec = json.load(open(sys.argv[1]))[sys.argv[2]]
    out = os.path.join(sys.argv[3], spec["file"])
    dur = spec["dur"]
    brand = f"{TMP}/brand.png"
    brand_png(brand)
    inputs = ["-ss", str(spec["start"]), "-t", str(dur), "-i", SRC, "-loop", "1", "-t", str(dur), "-i", brand]
    fc = [
        "[0:v]split[a][b]",
        "[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=36:3,eq=brightness=-0.18:saturation=0.8[bg]",
        # slow push-in on the performance
        f"[b]scale=w='trunc(1776*(1+0.06*t/{dur})/2)*2':h=-2:eval=frame,crop=1080:{FG_H}:'(iw*0.43)-540':(ih-{FG_H})/2,eq=contrast=1.06:saturation=1.08,unsharp=5:5:0.7[fg]",
        f"[bg][fg]overlay=0:{VID_Y}[v0]",
        f"[v0][1:v]overlay=0:{VID_Y + FG_H + 10}[v1]",
    ]
    last = "v1"
    for i, tx in enumerate(spec["texts"]):
        p = f"{TMP}/{sys.argv[2]}_{i}.png"
        text_png(p, tx["t"], spec.get("style", "minimal"))
        inputs += ["-loop", "1", "-t", str(dur), "-i", p]
        idx = 2 + i
        a, b = tx["from"], tx.get("to", dur)
        y = tx.get("y", VID_Y - 230)
        fade = "" if spec.get("style") == "pill" else f",fade=t=in:st={a}:d=0.18:alpha=1"
        fc.append(f"[{idx}:v]format=rgba{fade}[t{i}]")
        fc.append(f"[{last}][t{i}]overlay=0:{y}:enable='between(t,{a},{b})'[v{i+2}]")
        last = f"v{i+2}"
    fc.append(f"[{last}]format=yuv420p[vout]")
    fc.append(f"[0:a]loudnorm=I=-12:TP=-1:LRA=9,afade=t=out:st={dur-0.7}:d=0.7[aout]")
    cmd = ["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", ";".join(fc),
           "-map", "[vout]", "-map", "[aout]", "-r", "30", "-c:v", "libx264", "-preset", "slow", "-crf", "19",
           "-profile:v", "high", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", out]
    subprocess.run(cmd, check=True)
    print(out)


main()
