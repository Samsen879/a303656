from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from runpy import run_path
import sys

run="sources/pr-1513/cohort379.py"
sys.argv=[run,"sources/pr-1491/pair379.py","sources/pr-1488/phase379.py","sources/pr-367/replay.py"]
buf=StringIO()
with redirect_stdout(buf):
    state=run_path(run,run_name="__main__")
assert buf.getvalue()==Path("sources/pr-1513/replay_log.txt").read_text()
lines=[]
for r,row in enumerate(zip(*(state[k] for k in ("old","gain","room","count","new")))):
    lines.append("SLICE "+" ".join(map(str,(r,*row))))
assert len(lines)==216
for line in lines:
    print(line)
