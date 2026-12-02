import glob, os, sys, time, json

from faster_whisper import WhisperModel

SRC = r"C:\Users\27096\Documents\xwechat_files\wxid_p70i6vz29l5322_a1f9\temp\RWTemp\2026-11\3aa42c760fc8abe77eb7299cfc0c4b3d"
OUT = r"C:\deep seek\course_work\txt"
os.makedirs(OUT, exist_ok=True)


def fmt(t):
    h = int(t // 3600)
    m = int((t % 3600) // 60)
    s = t % 60
    return f"{h:02d}:{m:02d}:{s:05.2f}"


def main():
    files = sorted(glob.glob(os.path.join(SRC, "*.mp4")))
    only = sys.argv[1] if len(sys.argv) > 1 else None
    if only:
        files = [f for f in files if only in f]
    model = WhisperModel("medium", device="cuda", compute_type="float16", cpu_threads=8)
    for f in files:
        base = os.path.splitext(os.path.basename(f))[0]
        txt_path = os.path.join(OUT, base + ".txt")
        if os.path.exists(txt_path) and os.path.getsize(txt_path) > 1000:
            print("skip", base, flush=True)
            continue
        t0 = time.time()
        print("START", base, flush=True)
        segments, info = model.transcribe(
            f,
            language="zh",
            beam_size=5,
            vad_filter=True,
            vad_parameters=dict(min_silence_duration_ms=400),
            condition_on_previous_text=False,
            initial_prompt="以下是普通话的课程讲解，涉及专业术语。",
        )
        lines = []
        with open(txt_path, "w", encoding="utf-8") as fh:
            fh.write(f"# {base}\n# duration={info.duration:.1f}s lang={info.language}\n\n")
            for seg in segments:
                line = f"[{fmt(seg.start)}] {seg.text.strip()}"
                fh.write(line + "\n")
                fh.flush()
                lines.append(line)
                if len(lines) % 50 == 0:
                    print(f"  {base} {fmt(seg.start)} ({time.time()-t0:.0f}s)", flush=True)
        print(f"DONE {base} segs={len(lines)} elapsed={time.time()-t0:.0f}s", flush=True)


if __name__ == "__main__":
    main()
