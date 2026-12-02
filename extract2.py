import av, os, sys

SRC = r"C:\Users\27096\Documents\xwechat_files\wxid_p70i6vz29l5322_a1f9\temp\RWTemp\2026-11\3aa42c760fc8abe77eb7299cfc0c4b3d"
OUT = r"C:\deep seek\course_work\frames"
os.makedirs(OUT, exist_ok=True)
STEP = 45.0

FILES = [
    ("08_79b94063", "79b94063bb0ebf1d2bf89c82927f7b87.mp4"),
    ("09_0c394578", "0c394578fd489c0f8fed439d4423ae1f.mp4"),
    ("10_f8c798d3", "f8c798d39e71b96dbb09e62bff0a6e65.mp4"),
    ("11_a19df1a8", "a19df1a86eafafd142fa177cba127b7f.mp4"),
]

for name, fn in FILES:
    path = os.path.join(SRC, fn)
    outdir = os.path.join(OUT, name)
    if os.path.isdir(outdir) and len(os.listdir(outdir)) > 5:
        print("skip", name, flush=True)
        continue
    os.makedirs(outdir, exist_ok=True)
    c = av.open(path)
    vs = c.streams.video[0]
    tb = float(vs.time_base)
    last, n = -1e9, 0
    for frame in c.decode(vs):
        t = float(frame.pts * tb) if frame.pts is not None else 0.0
        if t - last < STEP:
            continue
        last = t
        frame.to_image().resize((640, 363)).save(os.path.join(outdir, f"t{int(t):05d}.jpg"), quality=82)
        n += 1
    c.close()
    print(name, "frames", n, flush=True)
print("ALL DONE", flush=True)
