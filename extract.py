import av, glob, os, sys

SRC = r"C:\Users\27096\Documents\xwechat_files\wxid_p70i6vz29l5322_a1f9\temp\RWTemp\2026-11\3aa42c760fc8abe77eb7299cfc0c4b3d"
OUT = r"C:\deep seek\course_work\frames"
os.makedirs(OUT, exist_ok=True)
STEP = 45.0

files = sorted(glob.glob(os.path.join(SRC, "*.mp4")))
for idx, f in enumerate(files, 1):
    name = os.path.splitext(os.path.basename(f))[0][:8]
    outdir = os.path.join(OUT, f"{idx:02d}_{name}")
    if os.path.isdir(outdir) and len(os.listdir(outdir)) > 5:
        print("skip", outdir, flush=True)
        continue
    os.makedirs(outdir, exist_ok=True)
    c = av.open(f)
    vs = c.streams.video[0]
    tb = float(vs.time_base)
    last = -1e9
    n = 0
    for frame in c.decode(vs):
        t = float(frame.pts * tb) if frame.pts is not None else 0.0
        if t - last < STEP:
            continue
        last = t
        img = frame.to_image().resize((640, 363))
        img.save(os.path.join(outdir, f"t{int(t):05d}.jpg"), quality=82)
        n += 1
    c.close()
    print(f"{idx:02d} {name} frames={n}", flush=True)
print("ALL DONE", flush=True)
