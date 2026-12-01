"""Replay the lock with both endpoint 3-exponents allowed in the plus catalog."""
from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run
from sys import executable

src=Path("sources/2027")
with TemporaryDirectory(prefix="wave213-lock-") as wd:
    for path in (src/n for n in ("five.py","six.py","joint.py","repair.py")):
        data=path.read_text()
        if path.name=="joint.py":
            assert data.count("max(1,ceil(bot-hi,Q))")==data.count("min(N-1,(top-lo)//Q)")==1
            data=data.replace("max(1,ceil(bot-hi,Q))","max(0,ceil(bot-hi,Q))")
            data=data.replace("min(N-1,(top-lo)//Q)","min(N,(top-lo)//Q)")
        if path.name=="repair.py":
            assert data.count("assert len(plus)==435899")==1
            data=data.replace("assert len(plus)==435899",
                              'print("all-phase height-projected plus",len(plus),flush=True)')
        (Path(wd)/path.name).write_text(data)
    run([executable,"-I","-B","repair.py","lock"],cwd=wd,check=True)
