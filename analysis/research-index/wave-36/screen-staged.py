"""Run #1092 up through its first actual COORD line, before dense later lifts."""
from pathlib import Path
import sys

ROOT=Path(__file__).resolve().parent
fixed=ROOT/'sources/1092/k53.py'
src=fixed.read_text()
line='            print("COORD",anc,q0,q,w,data(q),data(w),L,L1,flush=True)'
assert src.count(line)==1
args=[str(fixed),*sys.argv[1:]]
sys.argv=args
exec(compile(src.replace(line,line+'\n            raise SystemExit(0)'),str(fixed),'exec'),{})
