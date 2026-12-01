import sys
from hashlib import sha256
from json import dumps
from pathlib import Path
from subprocess import run
from time import perf_counter

name, cwd, *argv = sys.argv[1:]
target = Path('receipts')
start = perf_counter()
p = run(argv, cwd=cwd, capture_output=True)
record = {"id": name, "argv": argv, "cwd": cwd, "wall_seconds": round(perf_counter()-start, 6), "exit_code": p.returncode}
for stream in ('stdout', 'stderr'):
    output = getattr(p, stream)
    path = target / f"{name}.{stream}"
    path.write_bytes(output)
    record[stream] = {"path": str(path), "sha256": sha256(output).hexdigest()}
(target / f"{name}.json").write_text(dumps(record, indent=2)+'\n')
print(name, p.returncode, record["wall_seconds"], flush=True)
sys.exit(p.returncode)
