"""Run inspected R01 inputs through the frozen X06 runner and emit receipts."""
import argparse
from datetime import datetime, timezone
import hashlib
import importlib.util
import json
from pathlib import Path
import shlex
import subprocess
import tempfile
import time

HERE = Path(__file__).resolve().parent
WAVE = HERE.parents[2]
RUNNER = WAVE / "codex/X06/round_tools.py"
SPEC = importlib.util.spec_from_file_location("round_tools", RUNNER)
X06 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(X06)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("review", type=Path)
    parser.add_argument("sources", type=Path)
    parser.add_argument("checks", nargs="*")
    args = parser.parse_args()
    review = json.loads(args.review.read_text())
    failed = False
    for entry in review:
        if args.checks and entry["check"] not in args.checks:
            continue
        command = shlex.split(entry["command"])
        if command[:2] != ["python3","-I"] or command[2] not in entry["files"]:
            raise ValueError("unsupported reviewed command")
        started = datetime.now(timezone.utc).isoformat()
        clock = time.monotonic()
        try:
            with tempfile.TemporaryDirectory(prefix="x06-r01-") as directory:
                staging = Path(directory)
                X06.stage_inputs(args.sources.resolve(), staging, entry["files"])
                status, stdout, stderr = X06.run_sandbox(staging, command[2:])
        except (OSError, ValueError, subprocess.SubprocessError) as error:
            status, stdout, stderr = "BLOCKED", "", str(error)
        failed |= status != 0 or bool(stderr)
        print(json.dumps(dict(entry, image=X06.IMAGE, started_utc=started,
                              elapsed_seconds=round(time.monotonic()-clock,3),
                              exit=status, stdout=stdout, stderr=stderr)), flush=True)

    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
