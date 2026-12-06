#!/usr/bin/env python3
"""Apply the batch memory cap and schedule smaller windows first."""
from hashlib import sha256
from pathlib import Path
import resource
import sys

PIN = "e69cef247eefd367fb327e779d26c842006a15cb4d0eec731ce43b0d57c70f06"
CAP = 112 * 1024**2
source = Path(__file__).with_name("j11_batch.py").read_bytes()
assert sha256(source).hexdigest() == PIN
setter = resource.setrlimit


def limit(kind, limits):
    if kind == resource.RLIMIT_AS:
        limits = tuple(min(x, CAP) if x >= 0 else CAP for x in limits)
    setter(kind, limits)


limit(resource.RLIMIT_AS, (CAP, CAP))
resource.setrlimit = limit
# Compatible with the prior plans and receipts. The only source substitution
# schedules by the number of clips in the window rather than numerical s.
before = b"for key, clip in sorted(selected):"
after = b"for key, clip in sorted(selected, key=lambda item: (rows[item[0]]['clips'], item)):"
assert source.count(before) == 1
exec(compile(source.replace(before, after), str(Path(__file__).with_name("j11_batch.py")), "exec"))
