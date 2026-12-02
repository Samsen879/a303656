from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from runpy import run_path
import sys

script="sources/pr-1520/active31.py"
sys.argv=[script,"sources/pr-1491/pair379.py","sources/pr-1488/phase379.py","sources/pr-367/replay.py"]
buf=StringIO()
with redirect_stdout(buf):
    state=run_path(script,run_name="__main__")
prefix="hist 265555016f9e1546241563f1307c0c388a9a5d33f17f37914730942151e167f0\n"
assert buf.getvalue()==prefix+Path("sources/pr-1520/replay_log.txt").read_text()
for r,(old,g0,p0,n0,prev,g1,p1,n1,new) in enumerate(
        zip(*(state[k] for k in ("old","g0","p0","n0","prev","g1","p1","n1","new")))):
    print("PRIOR",r,old,g0,p0,n0,prev)
    print("SLICE",r,prev,g1,p1,n1,new,n0+n1)
