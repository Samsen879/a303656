"""Run the self-contained fixed-head scripts and retain portable receipts."""
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import subprocess
import time

here = Path(__file__).resolve().parent
jobs = {
    "837": "sources/837/replay.py", "838": "sources/838/check.py",
    "840": "sources/840/check.py", "841": "sources/841/check.py",
    "842-unique": "sources/842/check_deep_uniqueness.py",
    "842-inverse": "sources/842/check_inverse_residues.py",
    "843": "sources/843/check_small_boxes.py", "844": "sources/844/check.py",
}

def run(item):
    name, script = item
    argv = ["timeout", "45s", "python3", "-I", "-S", "-B", script]
    start = time.monotonic()
    result = subprocess.run(argv, cwd=here, capture_output=True)
    elapsed = round(time.monotonic()-start,3)
    stem = here/"receipts"/name
    stem.with_suffix(".stdout").write_bytes(result.stdout)
    stem.with_suffix(".stderr").write_bytes(result.stderr)
    record = dict(name=name, argv=argv, exit_code=result.returncode, wall_seconds=elapsed)
    stem.with_suffix(".json").write_text(json.dumps(record,indent=2)+"\n")
    print(name, result.returncode, elapsed, flush=True)

if __name__ == "__main__":
    with ThreadPoolExecutor(max_workers=3) as pool:
        list(pool.map(run,jobs.items()))
