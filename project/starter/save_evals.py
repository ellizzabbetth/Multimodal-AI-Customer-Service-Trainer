import os
import subprocess
from pathlib import Path

MEDIA = ["text", "image", "audio", "video"]
OUT_DIR = Path("evidence")
OUT_DIR.mkdir(exist_ok=True)

env = {**os.environ, "PYTHONIOENCODING": "utf-8", "COLUMNS": "200"}

for media in MEDIA:
    print(f"Running {media} evals...")
    result = subprocess.run(
        ["uv", "run", f"evals/{media}/test_cases.py"],
        env=env,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    out_file = OUT_DIR / f"eval_{media}_output.txt"
    out_file.write_text(result.stdout, encoding="utf-8")
    print(f"  -> {out_file} (exit code {result.returncode})")