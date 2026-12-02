import av, os, sys

SRC = r"C:\Users\27096\Documents\xwechat_files\wxid_p70i6vz29l5322_a1f9\temp\RWTemp\2026-11\3aa42c760fc8abe77eb7299cfc0c4b3d"
OUT = r"C:\deep seek\course_work\ppt"
os.makedirs(OUT, exist_ok=True)

jobs = {
    "5b9d68fb": [("weights2", 195), ("matrix2", 285), ("sortfilter2", 645)],
    "1ab0ca80": [("arch2", 285)],
    "a56e9007": [("algoclass2", 105), ("tianchi2", 1005)],
}

for key, items in jobs.items():
    path = None
    for f in os.listdir(SRC):
        if f.startswith(key) and f.endswith(".mp4"):
            path = os.path.join(SRC, f)
    targets = sorted(items, key=lambda x: x[1])
    c = av.open(path)
    vs = c.streams.video[0]
    tb = float(vs.time_base)
    i = 0
    for frame in c.decode(vs):
        t = float(frame.pts * tb) if frame.pts is not None else 0.0
        while i < len(targets) and t >= targets[i][1]:
            frame.to_image().save(os.path.join(OUT, f"{key}_{targets[i][0]}.png"))
            print(key, targets[i][0], round(t, 2), flush=True)
            i += 1
        if i >= len(targets):
            break
    c.close()
