import subprocess, os, numpy as np, json, sys
import glob
# Carpeta "videos to " del Drive sincronizado (ver CLAUDE.md > Rutas). Se puede forzar con VIDEOS_DIR.
_c=glob.glob(os.path.expanduser("~/Library/CloudStorage/GoogleDrive-*/Mi unidad/videos to "))
SRC=os.environ.get("VIDEOS_DIR", _c[0] if _c else "videos")
def path(n):
    for e in (".mp4",".mov"):
        p=os.path.join(SRC,n+e)
        if os.path.exists(p): return p
SR=22050
def analyze(name):
    raw=subprocess.run(["ffmpeg","-v","error","-i",path(name),"-vn","-ac","1","-ar",str(SR),"-f","s16le","-"],capture_output=True).stdout
    x=np.frombuffer(raw,dtype=np.int16).astype(np.float32)
    hop=441  # 20ms
    n=len(x)//hop
    fr=x[:n*hop].reshape(n,hop)
    # low-band energy via simple FFT of 1024 windows
    env=[]
    for i in range(n):
        seg=x[i*hop:i*hop+1024]
        if len(seg)<1024: seg=np.pad(seg,(0,1024-len(seg)))
        s=np.abs(np.fft.rfft(seg*np.hanning(1024)))
        env.append(s[1:12].sum())  # ~20-250Hz
    env=np.array(env); env=np.log1p(env)
    on=np.maximum(0,np.diff(env,prepend=env[0])); on-=on.mean()
    best=None
    for bpm in np.arange(118,152,0.25):
        per=60/bpm/0.02
        idx=np.arange(0,n,per)
        sc=sum(on[int(round(i))] for i in idx if int(round(i))<n)/len(idx)
        if best is None or sc>best[0]: best=(sc,bpm)
    bpm=best[1]; per=60/bpm/0.02
    ph=max(range(int(per)),key=lambda p:sum(on[int(round(i))] for i in np.arange(p,n,per) if int(round(i))<n))
    return bpm, ph*0.02
if __name__=="__main__":
    out={}
    for n in sys.argv[1:]:
        b,p=analyze(n); out[n]=(b,p); print(n,round(b,2),round(p,3))
    json.dump(out,open("bpm.json","w"))
