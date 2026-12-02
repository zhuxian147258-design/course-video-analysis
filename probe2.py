import av, os
d = r"C:\Users\27096\Documents\xwechat_files\wxid_p70i6vz29l5322_a1f9\temp\RWTemp\2026-11\3aa42c760fc8abe77eb7299cfc0c4b3d"
names = ["79b94063bb0ebf1d2bf89c82927f7b87.mp4","0c394578fd489c0f8fed439d4423ae1f.mp4","f8c798d39e71b96dbb09e62bff0a6e65.mp4","a19df1a86eafafd142fa177cba127b7f.mp4"]
for n in names:
    p = os.path.join(d, n)
    if not os.path.exists(p):
        print(n, "MISSING"); continue
    c = av.open(p)
    dur = c.duration/av.time_base if c.duration else 0
    v = [s for s in c.streams if s.type=="video"]
    a = [s for s in c.streams if s.type=="audio"]
    print(f"{n[:8]} {dur/60:5.1f}min {v[0].codec_context.width}x{v[0].codec_context.height} audio={'yes' if a else 'no'}")
    c.close()
