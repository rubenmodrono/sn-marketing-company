import sys,json,subprocess,random,os
from PIL import Image
N='noche/'; out=sys.argv[1]; names=sys.argv[2].split(','); dur=14; beat=60/130*2
fps=30; W,H=1080,1920
import numpy as np
cmd=["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(fps),"-i","-","-ss","3","-t",str(dur),"-i","specka/IMG_1741.mov",
 "-map","0:v","-map","1:a","-t",str(dur),"-c:v","libx264","-crf","20","-pix_fmt","yuv420p","-c:a","aac","-b:a","160k",out]
p=subprocess.Popen(cmd,stdin=subprocess.PIPE)
imgs=[]
for n in names:
    im=Image.open(N+n).convert('RGB'); 
    s=max(W*1.25/im.width,H*1.25/im.height); im=im.resize((int(im.width*s),int(im.height*s)),Image.LANCZOS); imgs.append(im)
rnd=random.Random(3); nf=dur*fps; seg=int(beat*fps)
for f in range(nf):
    k=f//seg; im=imgs[k%len(imgs)]; t=(f%seg)/seg
    z=1.0+0.12*t+(0.06*(1-t)**3)   # punch en el golpe
    cw,ch=W/ z/1.25*1.0, H/ z/1.25*1.0
    cw=im.width/ (1.25*z)*1.0; ch=cw*H/W
    if ch>im.height: ch=im.height; cw=ch*W/H
    ox=(0.5+0.04*(k%3-1)); cx=im.width*ox; cy=im.height*0.5
    box=(int(cx-cw/2),int(cy-ch/2),int(cx+cw/2),int(cy+ch/2))
    box=(max(0,box[0]),max(0,box[1]),min(im.width,box[2]),min(im.height,box[3]))
    fr=im.crop(box).resize((W,H),Image.BILINEAR)
    a=np.asarray(fr,dtype=np.float32)
    if f%seg<3: a=np.clip(a*1.5+20,0,255)  # flash
    p.stdin.write(a.astype(np.uint8).tobytes())
p.stdin.close(); p.wait()
