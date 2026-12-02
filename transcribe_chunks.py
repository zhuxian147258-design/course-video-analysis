import os, sys, time, glob
import numpy as np
import av
from funasr import AutoModel
from funasr.utils.postprocess_utils import rich_transcription_postprocess

SRC = r"C:\Users\27096\Documents\xwechat_files\wxid_p70i6vz29l5322_a1f9\temp\RWTemp\2026-11\3aa42c760fc8abe77eb7299cfc0c4b3d"
MODELS = r"C:\deep seek\course_work\models"
OUT = r"C:\deep seek\course_work\txt"
os.makedirs(OUT, exist_ok=True)
CHUNK = 120.0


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
    only = sys.argv[1] if len(sys.argv) > 1 else None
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
        out_path = os.path.join(OUT, base + ".chunks.txt")
        wav = decode_all(f)
        total = len(wav) / 16000
        step = int(CHUNK * 16000)
        t0 = time.time()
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
                print(f"  {base} {fmt(i/16000)}/{fmt(total)}", flush=True)
        print(f"DONE {base} chunks={int(total//CHUNK)+1} elapsed={time.time()-t0:.0f}s", flush=True)


if __name__ == "__main__":
    main()
