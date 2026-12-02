import av, os

SRC = r"C:\Users\27096\Documents\xwechat_files\wxid_p70i6vz29l5322_a1f9\temp\RWTemp\2026-11\3aa42c760fc8abe77eb7299cfc0c4b3d"
OUT = r"C:\deep seek\course_work\ppt"
os.makedirs(OUT, exist_ok=True)

jobs = {
    "1ab0ca80": [("arch", 270), ("codestruct", 675)],
    "5b9d68fb": [("weights", 180), ("matrix", 270), ("sortfilter", 630)],
    "a56e9007": [("algoclass", 90), ("usercf", 270), ("itemcf", 810), ("tianchi", 990)],
}

for key, items in jobs.items():
    path = None
    for f in os.listdir(SRC):
        if f.startswith(key) and f.endswith(".mp4"):
            path = os.path.join(SRC, f)
    if not path:
        print("missing", key)
        continue
    c = av.open(path)
    vs = c.streams.video[0]
    for label, t in items:
        c.seek(int(t * 1e6), stream=vs)
        for frame in c.decode(vs):
            frame.to_image().save(os.path.join(OUT, f"{key}_{label}.png"))
            break
        print(key, label, t)
    c.close()
