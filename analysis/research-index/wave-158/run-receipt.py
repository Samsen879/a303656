import sys
from hashlib import sha256
from json import dumps
from pathlib import Path
from subprocess import run
from time import perf_counter

name, *argv = sys.argv[1:]
start = perf_counter()
proc = run(argv, capture_output=True)
record = {"id": name, "argv": argv, "cwd": ".", "wall_seconds": round(perf_counter()-start, 6), "exit_code": proc.returncode}
for stream in ("stdout", "stderr"):
    output = getattr(proc, stream)
    path = Path("receipts") / f"{name}.{stream}"
    path.write_bytes(output)
    record[stream] = {"path": str(path), "sha256": sha256(output).hexdigest()}
(Path("receipts") / f"{name}.json").write_text(dumps(record, indent=2)+"\n")
print(name, proc.returncode, record["wall_seconds"], flush=True)
sys.exit(proc.returncode)
