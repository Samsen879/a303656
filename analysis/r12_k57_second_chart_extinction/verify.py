"""Offline proof of the second K5(7) ordinary chart."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
import subprocess
import sys

root=Path(__file__).resolve().parent
parser=ArgumentParser(description=__doc__)
parser.add_argument("--keys",type=Path,help="write all sorted physical keys as JSON")
args=parser.parse_args()
if not __debug__:
    raise SystemExit("Assertions must be enabled.")
for line in (root/"SHA256SUMS").read_text().splitlines():
    expected,name=line.split("  ",1)
    assert sha256((root/name).read_bytes()).hexdigest()==expected,name

base=[sys.executable,"-I","-S","-B","-u"]
first=subprocess.run(base+[str(root/"second16.py")],
                     text=True,stdout=subprocess.PIPE,check=True)
print(first.stdout,end="",flush=True)
second=base+[str(root/"second17.py")]
if args.keys is not None:
    second.append(str(args.keys.resolve()))
subprocess.run(second,input=first.stdout,text=True,check=True)
print("VERIFIED second chart 13310 physical keys, two original controls",flush=True)
