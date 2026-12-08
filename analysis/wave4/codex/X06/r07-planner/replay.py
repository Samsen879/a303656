"""Replay either pinned bounded control through the existing X06 sandbox."""
from hashlib import file_digest, sha256
from importlib.util import module_from_spec, spec_from_file_location
from itertools import islice
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

root = Path(__file__).resolve().parent
wave = root.parents[2]
source = wave/"codex/X00/periods_10000000.tsv"
checks = ("controls","inventory")
if len(sys.argv)!=2 or sys.argv[1] not in checks:
    raise SystemExit("usage: replay.py {controls|inventory}")
mode = sys.argv[1]
receipt = [json.loads(line) for line in (root/"REPLAY.jsonl").read_text().splitlines()][checks.index(mode)]
inputs = {name:(root/name).read_bytes() for name in ("code/check.py","code/planner.py")}
args = ["code/check.py",mode]
if mode=="inventory":
    with source.open("rb") as stream:
        if file_digest(stream,"sha256").hexdigest()!="7c94c7a797a83574c09f9a090661590589db394baa9396d492583bee33eefc69":
            raise SystemExit("frozen period source hash mismatch")
        stream.seek(0)
        inputs["prefix.tsv"] = b"".join(islice(stream,1633))
    args.append("prefix.tsv")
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
if code!=0 or err or out!=receipt["stdout"]:
    raise SystemExit(f"receipt mismatch, sandbox exit {code}")
