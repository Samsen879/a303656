"""Replay a pinned correlation fixture through the documented X06 runner."""
from hashlib import file_digest, sha256
from importlib.util import module_from_spec, spec_from_file_location
from itertools import islice
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

root = Path(__file__).resolve().parent
wave = root.parents[2]
modes = ("mini","band37","band43","band59","synthetic")
if len(sys.argv)!=2 or sys.argv[1] not in modes:
    raise SystemExit("usage: replay.py {mini|band37|band43|band59|synthetic}")
mode = sys.argv[1]
receipt = [json.loads(line) for line in (root/"REPLAY.jsonl").read_text().splitlines()][modes.index(mode)]
inputs = {name:(root/name).read_bytes() for name in ("code/check.py","code/kernel.py")}
args = ["code/check.py",mode]
if mode!="synthetic":
    source = wave/"codex/X00/periods_10000000.tsv"
    primes = {b"43",b"127",b"223",b"2887",b"431",b"1291",b"1063",b"3187"}
    with source.open("rb") as stream:
        if file_digest(stream,"sha256").hexdigest()!="7c94c7a797a83574c09f9a090661590589db394baa9396d492583bee33eefc69":
            raise SystemExit("frozen period source hash mismatch")
        stream.seek(0)
        inputs["rows.tsv"] = b"".join(line for line in islice(stream,1633) if line.split(b"\t",1)[0] in primes)
    args.append("rows.tsv")
if (receipt["files"]!={name:sha256(data).hexdigest() for name,data in inputs.items()}
        or receipt["command"]!="python3 -I "+" ".join(args)):
    raise SystemExit("replay inputs differ from recorded pins")
spec = spec_from_file_location("round_tools",wave/"codex/X06/round_tools.py")
runner = module_from_spec(spec)
spec.loader.exec_module(runner)
if runner.IMAGE!=receipt["image"]:
    raise SystemExit("sandbox image pin differs")
with TemporaryDirectory() as directory:
    staging = Path(directory)
    for name,data in inputs.items():
        path = staging/name
        path.parent.mkdir(parents=True,exist_ok=True)
        path.write_bytes(data)
    code,out,err = runner.run_sandbox(staging,args)
print(out,end="")
print(err,end="",file=sys.stderr)

def stable(text):
    return [line for line in text.splitlines() if not line.startswith("CPU seconds")]

if code!=0 or err or stable(out)!=stable(receipt["stdout"]):
    raise SystemExit(f"receipt mismatch, sandbox exit {code}")
