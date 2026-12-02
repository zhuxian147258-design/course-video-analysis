import os, sys, time
os.environ.setdefault("HF_ENDPOINT", "https://hf-mirror.com")
from huggingface_hub import snapshot_download

repo = sys.argv[1]
t0 = time.time()
print("downloading", repo, flush=True)
p = snapshot_download(repo_id=repo, allow_patterns=["*.bin", "*.json", "*.txt", "*.model"], max_workers=4)
print("OK", p, f"{time.time()-t0:.0f}s", flush=True)
