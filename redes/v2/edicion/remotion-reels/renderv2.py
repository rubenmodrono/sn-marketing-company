import subprocess, json, os, sys
M=json.load(open("src/manifest3.json"))
names={"Reel1":"reel1_solo-x-operation_mie11_v2","Reel2":"reel2_espera-al-golpe_vie13_v2","Reel3":"reel3_pongo-este-tema_sab14_v2","Story1":"story1_solo_v2","Story2":"story2_funka04_v2","Story3":"story3_gracias_v2"}
os.makedirs("out2",exist_ok=True)
for c in ["Reel2","Story1","Reel1","Story2","Story3","Reel3"]:
    raw=f"out2/{c}.mp4"
    subprocess.run(["npx","remotion","render","src/index.ts",c,raw,"--codec","h264","--crf","20","--scale","0.6667","--concurrency","3","--log=error"],stdout=open(f"out2/{c}.log","w"),stderr=subprocess.STDOUT)
    dur=M[c]["total"]/30
    vb=int((6.05e6*8/dur)-96000)
    vb=min(vb,3800000)
    fin=f"out2/{names[c]}.mp4"
    subprocess.run(["ffmpeg","-v","error","-y","-i",raw,"-c:v","libx264","-preset","slow","-b:v",str(vb),"-maxrate",str(int(vb*1.1)),"-bufsize",str(vb*2),"-pix_fmt","yuv420p","-c:a","aac","-b:a","96k","-movflags","+faststart",fin])
    open("out2/progress.txt","a").write(f"{c} {os.path.getsize(fin)}\n")
open("out2/progress.txt","a").write("ALL\n")
