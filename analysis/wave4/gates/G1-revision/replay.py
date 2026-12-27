from datetime import datetime, timezone
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
from tempfile import TemporaryDirectory
from time import monotonic
import json, sys

wave = Path(__file__).resolve().parents[2]
spec = spec_from_file_location("runner", wave/"codex/X06/round_tools.py")
runner = module_from_spec(spec)
spec.loader.exec_module(runner)
script = sys.argv[1]
base = Path(__file__).resolve().parent
files = {f"code/{script}": (base/"code"/script).read_bytes()}
for name in sys.argv[2:]:
    files[name] = (wave/"codex/X02"/name).read_bytes()
started = datetime.now(timezone.utc).isoformat()
clock = monotonic()
with TemporaryDirectory() as tmp:
    for name, blob in files.items():
        path = Path(tmp)/name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(blob)
    status, stdout, stderr = runner.run_sandbox(Path(tmp), [f"code/{script}", *sys.argv[2:]])
print(json.dumps(dict(command=f"python3 -I code/{script} "+ " ".join(sys.argv[2:]),
                      files={name:sha256(blob).hexdigest() for name,blob in files.items()},
                      reviewer="X06 (Codex)",image=runner.IMAGE,started_utc=started,
                      elapsed_seconds=round(monotonic()-clock,3),exit=status,stdout=stdout,stderr=stderr)))
raise SystemExit(status if isinstance(status,int) else 1)
