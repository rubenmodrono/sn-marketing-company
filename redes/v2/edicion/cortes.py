#!/usr/bin/env python3
"""Genera el vídeo base de cortes rápidos (sin texto). Uso: cortes.py spec.json
spec = {"out","dur","bpm":130,"seed":1,"src_dir":"carpeta con los .mov","audio":["IMG_1741",3]}
Elige tramos 'buenos' (donde sale Rubén) de todos los clips, uno nuevo cada 2 compases, sin repetir clip seguido.
Después: render_v3.py con src=<out> para añadir texto animado."""
import json, random, subprocess, sys
GOOD = {"IMG_1720": [(0, 10)], "IMG_1722": [(0, 4), (10.5, 13)], "IMG_1723": [(12, 19), (9, 10.3)],
        "IMG_1740": [(0, 12.5)], "IMG_1741": [(3, 19)], "IMG_1754": [(0, 2.5), (6, 14.5)]}
spec = json.load(open(sys.argv[1])); rnd = random.Random(spec.get("seed", 1))
d = round(60 / spec.get("bpm", 130) * 2, 3); n = int(spec["dur"] / d) + 1; segs = []; last = None
for i in range(n):
    f = rnd.choice([k for k in GOOD if k != last]); a, b = rnd.choice(GOOD[f]); ss = round(rnd.uniform(a, max(a, b - d - 0.1)), 2); segs.append((f, ss)); last = f
args = ["ffmpeg", "-v", "error", "-y"]
for f, ss in segs: args += ["-ss", str(ss), "-t", str(d + 0.05), "-i", f"{spec['src_dir']}/{f}.mov"]
af, ass = spec["audio"]; args += ["-ss", str(ass), "-t", str(spec["dur"]), "-i", f"{spec['src_dir']}/{af}.mov"]
fc = "".join(f"[{i}:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,fps=30,trim=duration={d},setpts=PTS-STARTPTS[v{i}];" for i in range(n))
fc += "".join(f"[v{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=0[v]"
args += ["-filter_complex", fc, "-map", "[v]", "-map", f"{n}:a", "-t", str(spec["dur"]), "-c:v", "libx264", "-crf", "16", "-preset", "fast", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", spec["out"]]
subprocess.run(args, check=True); print(spec["out"], [s[0][-4:] for s in segs])
