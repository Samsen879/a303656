from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from runpy import run_path
import sys

script="sources/pr-1529/all_project379.py"
sys.argv=[script,"sources/pr-1491/pair379.py","sources/pr-1488/phase379.py","sources/pr-367/replay.py"]
buf=StringIO()
with redirect_stdout(buf):
    state=run_path(script,run_name="__main__")
prefix="hist 265555016f9e1546241563f1307c0c388a9a5d33f17f37914730942151e167f0\n"
assert buf.getvalue()==prefix+Path("sources/pr-1529/replay_log.txt").read_text()
print(buf.getvalue(),end="")
for r,score in enumerate(state["totals"]):
    print("SLICE",r,3220063,score)
