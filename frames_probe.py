import av, glob, os, sys

SRC = r"C:\Users\27096\Documents\xwechat_files\wxid_p70i6vz29l5322_a1f9\temp\RWTemp\2026-11\3aa42c760fc8abe77eb7299cfc0c4b3d"
OUT = r"C:\deep seek\course_work\probe"
os.makedirs(OUT, exist_ok=True)

files = sorted(glob.glob(os.path.join(SRC, "*.mp4")))
for f in files:
    name = os.path.splitext(os.path.basename(f))[0][:8]
    c = av.open(f)
    vs = c.streams.video[0]
    t = 30
    c.seek(int(t * 1e6), stream=vs)
    got = False
    for frame in c.decode(vs):
        img = frame.to_image()
        img.save(os.path.join(OUT, f"{name}_t30.jpg"), quality=88)
        got = True
        break
    c.close()
    print(name, "ok" if got else "fail")
