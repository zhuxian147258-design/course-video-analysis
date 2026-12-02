import os, sys, time, json, glob
import numpy as np
import av
from funasr import AutoModel
from funasr.utils.postprocess_utils import rich_transcription_postprocess

SRC = r"C:\Users\27096\Documents\xwechat_files\wxid_p70i6vz29l5322_a1f9\temp\RWTemp\2026-11\3aa42c760fc8abe77eb7299cfc0c4b3d"
MODELS = r"C:\deep seek\course_work\models"
OUT = r"C:\deep seek\course_work\txt"
os.makedirs(OUT, exist_ok=True)


def decode(path, start=None, dur=None):
    c = av.open(path)
    s = c.streams.audio[0]
    res = av.AudioResampler(format="flt", layout="mono", rate=16000)
    chunks = []
    if start:
        c.seek(int(start * 1e6), stream=s)
    pos = start or 0.0
    for frame in c.decode(s):
        t = float(frame.pts * s.time_base) if frame.pts is not None else pos
        if start and t < start - 0.2:
            continue
        if dur and t - start > dur:
            break
        for rf in res.resample(frame):
            chunks.append(rf.to_ndarray().reshape(-1))
    for rf in res.resample(None):
        chunks.append(rf.to_ndarray().reshape(-1))
    c.close()
    if not chunks:
        return np.zeros(0, dtype=np.float32)
    return np.concatenate(chunks).astype(np.float32)


def fmt(t):
    h = int(t // 3600); m = int((t % 3600) // 60); s = t % 60
    return f"{h:02d}:{m:02d}:{s:05.2f}"


def main():
    only = sys.argv[1] if len(sys.argv) > 1 else None
    limit = float(sys.argv[2]) if len(sys.argv) > 2 else None
    files = sorted(glob.glob(os.path.join(SRC, "*.mp4")))
    if only:
        files = [f for f in files if only in f]
    model = AutoModel(
        model=os.path.join(MODELS, "SenseVoiceSmall"),
        vad_model=os.path.join(MODELS, "fsmn-vad"),
        punc_model=os.path.join(MODELS, "ct-punc"),
        vad_kwargs={"max_single_segment_time": 30000},
        device="cuda:0",
        disable_update=True,
    )
    for f in files:
        base = os.path.splitext(os.path.basename(f))[0]
        txt_path = os.path.join(OUT, base + ".sv.txt")
        if os.path.exists(txt_path) and os.path.getsize(txt_path) > 1000:
            print("skip", base, flush=True)
            continue
        t0 = time.time()
        print("DECODE", base, flush=True)
        wav = decode(f, 0, limit)
        print(f"  audio {len(wav)/16000:.1f}s decoded in {time.time()-t0:.0f}s", flush=True)
        t1 = time.time()
        res = model.generate(
            input=wav,
            cache={},
            language="zh",
            use_itn=True,
            batch_size_s=300,
            merge_vad=True,
            merge_length_s=15,
        )
        with open(txt_path, "w", encoding="utf-8") as fh:
            fh.write(f"# {base}\n\n")
            for item in res:
                text = rich_transcription_postprocess(item["text"])
                ts = item.get("timestamp") or []
                start = ts[0][0] / 1000 if ts else 0
                fh.write(f"[{fmt(start)}] {text}\n")
                fh.flush()
        print(f"DONE {base} items={len(res)} asr={time.time()-t1:.0f}s total={time.time()-t0:.0f}s", flush=True)


if __name__ == "__main__":
    main()
