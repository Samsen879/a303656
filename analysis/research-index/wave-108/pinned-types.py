from contextlib import redirect_stdout
from hashlib import sha256
from io import StringIO
from pathlib import Path
from runpy import run_path
import sys

def replay(name, entry, *inputs):
    path = f"sources/{name}/{entry}"
    sys.argv = [path, *inputs]
    output = StringIO()
    with redirect_stdout(output):
        state = run_path(path, run_name="__main__")
    assert output.getvalue() == Path(f"sources/{name}/replay_log.txt").read_text()
    return state

pinned_selector = "sources/pr-367/replay.py"
phase = replay("pr-1488", "phase379.py", pinned_selector)
pair = replay("pr-1491", "pair379.py", "sources/pr-1488/phase379.py", pinned_selector)
assert sorted(phase["phase_k"]) == pair["types"]
sig = sha256()
for address in pair["types"]:
    baseline = phase["scores"][address]
    assert baseline[2] == pair["old"][address]
    values = (*baseline, pair["new"][address])
    sig.update((" ".join(map(str, (address, *values))) + "\n").encode("ascii"))
print("TYPE_SCORES", len(pair["types"]), sig.hexdigest())
