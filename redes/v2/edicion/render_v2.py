#!/usr/bin/env python3
"""Estilo 'CABINA ROJA' de nØr3mors3 (reels y stories). Uso:
  render_v2.py reel  spec.json     spec={"out","src","ss","dur"(<=15),"words":[[texto,t0,t1,"rojo"|"blanco"],...],"top":"texto pequeño","bpm":130}
  render_v2.py story spec.json     spec={"out","src","ss","dur"(14),"words":[...],"top":"..."}  (vídeo 1080x1920 con audio)
Texto: Inter Black MAYÚSCULAS, alineado a la izquierda, corte en seco (sin fundidos), una palabra roja por frase.
Marca: punto rojo REC parpadeante + contador de tiempo + 'nØr3mors3' arriba a la izquierda. Look: contraste alto, grano, viñeta."""
import json, subprocess, sys, os, tempfile
from PIL import Image, ImageDraw, ImageFont
W, H = 1080, 1920
INTER = "/usr/share/fonts/opentype/inter/Inter-Black.otf"
MONO = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
RED, BONE = (229, 9, 20, 255), (242, 240, 234, 255)
def card(text, color, path, size=150):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    f = ImageFont.truetype(INTER, size)
    lines = text.upper().split("\\n") if "\\n" in text else text.upper().split("\n")
    y = 1000 - (len(lines) * size * 0.95) / 2
    for ln in lines:
        while d.textlength(ln, font=f) > W - 150 and f.size > 70: f = ImageFont.truetype(INTER, f.size - 6)
        fill = BONE; x = 78; ow = d.textlength("O", font=f)
        if color == "rojo":   # losa roja con texto blanco: se lee sobre cualquier luz de sala
            d.rectangle((60, y + 4, 78 + d.textlength(ln.replace("●", "O"), font=f) + 26, y + size * 0.95 + 2), fill=RED)
        for j, part in enumerate(ln.split("●")):          # '●' = punto rojo de S[🔴]LO
            d.text((x, y), part, font=f, fill=fill, stroke_width=4, stroke_fill=(0, 0, 0, 235)); x += d.textlength(part, font=f)
            if j < len(ln.split("●")) - 1:
                bb = f.getbbox("O"); r = (bb[3] - bb[1]) / 2 * 0.9; cy = y + (bb[1] + bb[3]) / 2; cx = x + ow / 2
                d.ellipse((cx - r - 4, cy - r - 4, cx + r + 4, cy + r + 4), fill=(0, 0, 0, 235)); d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=RED); x += ow
        y += size * 0.95
    
    im.save(path)
def main():
    mode, spec = sys.argv[1], json.load(open(sys.argv[2]))
    tmp = tempfile.mkdtemp(); dur = min(spec.get("dur", 15), 15 if mode == "reel" else 60)
    ins = ["-ss", str(spec["ss"]), "-t", str(dur), "-i", spec["src"]]
    fc = ("[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,fps=30,"
          "eq=contrast=1.18:saturation=0.92:brightness=-0.03,"
          f"zoompan=z='1+0.06*on/{int(dur*30)}':d=1:s=1080x1920:fps=30,noise=alls=5:allf=t,vignette=PI/4.5[v0];")
    last = "v0"; k = 1
    for i, (txt, a, b, col) in enumerate(spec["words"]):
        p = f"{tmp}/w{i}.png"; card(txt, col, p); ins += ["-loop", "1", "-i", p]
        fc += f"[{last}][{k}:v]overlay=0:0:shortest=1:enable='between(t,{a},{b})'[x{i}];"; last = f"x{i}"; k += 1
    top = spec.get("top", "nØr3mors3").replace("'", "").replace(":", " ")
    fc += (f"[{last}]drawtext=fontfile={MONO}:text='{top}':x=78:y=232:fontsize=38:fontcolor=white@0.92:shadowcolor=black:shadowx=2:shadowy=2,"
           f"drawbox=x=78:y=300:w=22:h=22:color=0xE50914@1:t=fill:enable='lt(mod(t,1),0.6)',"
           "drawtext=fontfile=" + MONO + ":text='REC 00\\:%{eif\\:t\\:d\\:2}':x=116:y=294:fontsize=30:fontcolor=white@0.9:shadowcolor=black:shadowx=2:shadowy=2[vo];"
           "[0:a]aresample=48000,aformat=channel_layouts=stereo,loudnorm=I=-13:TP=-1,afade=t=out:st=" + str(max(dur - 0.7, 0)) + ":d=0.7[ao]")
    cmd = ["ffmpeg", "-v", "error", "-y"] + ins + ["-filter_complex", fc, "-map", "[vo]", "-map", "[ao]", "-t", str(dur),
           "-c:v", "libx264", "-preset", "medium", "-crf", "24", "-maxrate", "9M", "-bufsize", "18M", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", spec["out"]]
    subprocess.run(cmd, check=True); print(spec["out"])
main()
