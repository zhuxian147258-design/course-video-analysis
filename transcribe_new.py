import os, sys, time
import numpy as np
import av
from funasr import AutoModel
from funasr.utils.postprocess_utils import rich_transcription_postprocess

SRC = r"C:\Users\27096\Documents\xwechat_files\wxid_p70i6vz29l5322_a1f9\temp\RWTemp\2026-11\3aa42c760fc8abe77eb7299cfc0c4b3d"
MODELS = r"C:\deep seek\course_work\models"
OUT = r"C:\deep seek\course_work\txt"
os.makedirs(OUT, exist_ok=True)
CHUNK = 120.0

FILES = [
    "79b94063bb0ebf1d2bf89c82927f7b87.mp4",
    "0c394578fd489c0f8fed439d4423ae1f.mp4",
    "f8c798d39e71b96dbb09e62bff0a6e65.mp4",
    "a19df1a86eafafd142fa177cba127b7f.mp4",
]


def decode_all(path):
    c = av.open(path)
    s = c.streams.audio[0]
    res = av.AudioResampler(format="flt", layout="mono", rate=16000)
    chunks = []
    for frame in c.decode(s):
        for rf in res.resample(frame):
            chunks.append(rf.to_ndarray().reshape(-1))
    for rf in res.resample(None):
        chunks.append(rf.to_ndarray().reshape(-1))
    c.close()
    return np.concatenate(chunks).astype(np.float32) if chunks else np.zeros(0, np.float32)


def fmt(t):
    h = int(t // 3600); m = int((t % 3600) // 60); s = t % 60
    return f"{h:02d}:{m:02d}:{s:05.2f}"


def main():
    model = AutoModel(
        model=os.path.join(MODELS, "SenseVoiceSmall"),
        vad_model=os.path.join(MODELS, "fsmn-vad"),
        punc_model=os.path.join(MODELS, "ct-punc"),
        vad_kwargs={"max_single_segment_time": 30000},
        device="cuda:0",
        disable_update=True,
    )
    for fn in FILES:
        path = os.path.join(SRC, fn)
        base = os.path.splitext(fn)[0]
        out_path = os.path.join(OUT, base + ".chunks.txt")
        if os.path.exists(out_path) and os.path.getsize(out_path) > 2000:
            print("skip", base, flush=True)
            continue
        t0 = time.time()
        wav = decode_all(path)
        total = len(wav) / 16000
        step = int(CHUNK * 16000)
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(f"# {base} dur={total:.0f}s\n\n")
            for i in range(0, len(wav), step):
                seg = wav[i:i + step]
                if len(seg) < 16000:
                    continue
                res = model.generate(input=seg, cache={}, language="zh", use_itn=True, batch_size_s=CHUNK)
                text = "".join(rich_transcription_postprocess(r["text"]) for r in res).strip()
                if text:
                    fh.write(f"[{fmt(i/16000)}] {text}\n")
                    fh.flush()
        print(f"DONE {base} audio={total:.0f}s elapsed={time.time()-t0:.0f}s", flush=True)


if __name__ == "__main__":
    main()
