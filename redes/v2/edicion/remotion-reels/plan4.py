import json, subprocess, math, os
os.makedirs('public',exist_ok=True)
from prep import path
B=json.load(open("bpm.json")); old=json.load(open("src/manifest.json"))
FPS=30; SCALE="scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30"
DUR={}
def cdur(c):
    if c not in DUR:
        DUR[c]=float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",path(c)],capture_output=True,text=True).stdout)
    return DUR[c]
used=[]
for k,v in old.items():
    if k.startswith("story"):
        for s in v: used.append((s["clip"],s["t0"]-0.6,s["t0"]+s["frames"]/FPS+0.6))
cursor={}
def free(c,a,b): return all(not(u[0]==c and a<u[2] and b>u[1]) for u in used)
def pick(pool,dur,rr):
    n=len(pool)
    for k in range(n):
        c=pool[(rr[0]+k)%n]; s=cursor.get(c,1.0)
        while s+dur<=cdur(c)-0.5:
            if free(c,s,s+dur):
                used.append((c,s-0.3,s+dur+0.3)); cursor[c]=s+dur+0.3; rr[0]=(rr[0]+k+1)%n; return c,s
            s+=0.4
    raise SystemExit("pool agotado "+str(pool))
def extract(c,s,dur,out,audio):
    cmd=["ffmpeg","-v","error","-y","-ss",f"{s:.3f}","-i",path(c),"-t",f"{dur:.3f}","-vf",SCALE]
    cmd+=(["-af",f"aresample=48000,afade=t=in:d=0.006,afade=t=out:st={dur-0.006:.3f}:d=0.006","-c:a","aac","-b:a","128k"] if audio else ["-an"])
    cmd+=["-c:v","libx264","-crf","21","-preset","fast","-g","15","-pix_fmt","yuv420p",out]
    for _ in range(3):
        subprocess.run(cmd)
        d=subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",out],capture_output=True,text=True).stdout.strip()
        if d and abs(float(d)-dur)<0.2: return
    raise SystemExit("extract fallo "+out)
def beatsnap(c,t):
    bpm,ph=B[c];per=60/bpm;return ph+math.ceil((t-ph)/per)*per
TR={"whip":7,"flashWhite":6,"flashRed":6,"punch":6,"dip":4}
CYC=["whip","flashWhite","punch","dip","flashRed"]
def trans_for(i,n,forced=None):
    # transicion cada 3 cortes (tras los cortes 2,5,8..), forced = {i:kind}
    if forced and i in forced: return forced[i]
    return CYC[(i//3)%5] if (i+1)%3==0 else None
def build(prefix,shots,per_of,tag,forced=None,audio=False,mark=None):
    """shots: list of (clip, start_s, beats) ; per_of(i)-> seconds per beat. Boundaries on beat grid (accumulated beats)."""
    segs=[]; nb=0
    for i,(c,s,nbts) in enumerate(shots):
        per=per_of(i)
        a=round(nb*per*FPS); b=round((nb+nbts)*per*FPS)
        k=trans_for(i,len(shots),forced); d=TR[k] if (k and i<len(shots)-1) else 0
        fr=(b-a)+d
        out=f"public/{prefix}_{i}.mp4"; extract(c,s,fr/FPS+0.05,out,audio)
        seg={"file":f"{prefix}_{i}.mp4","frames":fr,"mute":not audio,"clip":c,"t0":round(s,2)}
        if d: seg["tr"]={"kind":k,"d":d}
        segs.append(seg); nb+=nbts
    return segs
def base_audio(c,tA,dur,out):
    subprocess.run(["ffmpeg","-v","error","-y","-ss",f"{tA:.3f}","-i",path(c),"-t",f"{dur:.3f}","-vn","-af","aresample=48000","-c:a","aac","-b:a","128k",out],check=True)
M={}
# ============ REEL 1 Collab ~28 s, audio por fragmento ============
pista=["IMG_2994","IMG_3024","IMG_3032","IMG_3034"]
START=9; ENDSLAB=75; TOTAL=855
rr=[0]; shots=[]; clips=[]; t=START; i=0
while True:
    nbts=6 if i%2==0 else 4
    c,s=pick(pista,2.9,rr); s=beatsnap(c,s); per=60/B[c][0]
    fr=round(nbts*per*FPS)
    if t+fr>TOTAL-ENDSLAB: break
    shots.append((c,s,nbts)); clips.append(c); t+=fr; i+=1
# cada clip tiene su propio BPM: per_of por indice
segs=build("r1",shots,lambda i:60/B[clips[i]][0],"r1",audio=True)
# como cada shot usa su propio per, las fronteras acumuladas deben recalcularse: ajustamos sumando frames reales
tot=START+sum((sg["frames"]-(sg["tr"]["d"] if "tr" in sg else 0)) for sg in segs)
M["Reel1"]={"total":TOTAL,"segs":segs,"marks":{"start":START,"slab":tot}}
print("reel1 shots",len(segs),"slab at",tot,flush=True)
# ============ REEL 2 Espera al golpe ~14 s (audio IMG_2989 continuo, drop 21.1 s) ============
c0="IMG_2989"; bpm,ph=B[c0]; per=60/bpm; fb=lambda b:round(b*per*FPS)
nD=20; tD=21.1
tA=ph+round((tD-nD*per-ph)/per)*per
TB=34
base_audio(c0,tA,TB*per+0.05,"public/reel2_audio.m4a")
rr=[0]; rp=[0]
cab=["IMG_2984","IMG_2985","IMG_3006","IMG_3015","IMG_2988"]
post=["IMG_3025","IMG_3033","IMG_3020","IMG_3008","IMG_3009"]
beats=[6,4,4,6,4,6]  # 0,6,10,14,20,24,30
shots=[]
for i,nb_ in enumerate(beats):
    if i==0: shots.append((c0,tA,nb_))
    elif i<4: c,s=pick(cab,nb_*per+0.4,rr); shots.append((c,s,nb_))
    else: c,s=pick(post,nb_*per+0.4,rp); shots.append((c,s,nb_))
segs=build("r2",shots,lambda i:per,"r2",forced={2:"whip",3:"punch",4:"flashWhite"},audio=False)
# el golpe: transicion tras el plano 3 (indice 3) -> punch en pulso 20
M["Reel2"]={"total":fb(TB),"audio":"reel2_audio.m4a","segs":segs,"marks":{"hook2":fb(3),"cd":[fb(14),fb(16),fb(18)],"cdLen":fb(2),"drop":fb(20),"slab":fb(30)}}
print("reel2 total",fb(TB),"tA",round(tA,2),flush=True)
# ============ REEL 3 Pongo este tema ~48 s (audio IMG_2983 continuo, drop 32.5 s) ============
c0="IMG_2983"; bpm,ph=B[c0]; per=60/bpm; fb=lambda b:round(b*per*FPS)
nD=74; tD=nD*per+ph; tA=ph
TB=int((cdur(c0)-0.3-tA)/per); TB-=TB%2
base_audio(c0,tA,TB*per+0.05,"public/reel3_audio.m4a")
rr=[0]; rp=[0]
cab=["IMG_2984","IMG_2985","IMG_3006","IMG_3015","IMG_2988","IMG_2989","IMG_3005","IMG_3007","IMG_3017","IMG_2982","IMG_2986","IMG_3014"]
cro=["IMG_2994","IMG_3024","IMG_3032","IMG_3034","IMG_3021"]
pre=[]; nb=0; i=0
while nb<nD:
    n_=6 if i%2==0 else 4
    n_=min(n_,nD-nb)
    if nD-nb-n_<3 and nD-nb-n_>0: n_=nD-nb
    pre.append(n_); nb+=n_; i+=1
post_b=[]; nb=nD
while nb<100:
    n_=6 if len(post_b)%2==0 else 4; n_=min(n_,100-nb); post_b.append(n_); nb+=n_
plan=pre+post_b
shots=[]
for i,n_ in enumerate(plan):
    if i==0: shots.append((c0,tA,n_))
    elif i<len(pre): c,s=pick(cab,n_*per+0.4,rr); shots.append((c,s,n_))
    else: c,s=pick(cro,n_*per+0.4,rp); shots.append((c,s,n_))
forced={len(pre)-1:"punch"}
segs=build("r3",shots,lambda i:per,"r3",forced=forced,audio=False)
bnd=lambda b:fb(b)
M["Reel3"]={"total":fb(TB),"audio":"reel3_audio.m4a","segs":segs,"marks":{"line2":fb(6),"line3":fb(nD-14),"drop":fb(nD),"esto":fb(100),"q":fb(104)}}
print("reel3 beats",TB,"total",fb(TB),"shots",len(plan),"pre",len(pre),flush=True)
# ============ STORIES ============
for k in ("story1","story2","story3"):
    segs=[];tot=0
    for i,s in enumerate(old[k]):
        kd=trans_for(i,len(old[k])); d=TR[kd] if kd and i<len(old[k])-1 else 0
        sg={"file":s["file"],"frames":s["frames"]+d,"mute":False}
        if d: sg["tr"]={"kind":kd,"d":d}
        segs.append(sg); tot+=s["frames"]
    M[k.capitalize()]={"total":450,"segs":segs,"marks":{"slab":tot}}
json.dump(M,open("src/manifest3.json","w"),indent=1)
print("OK")
