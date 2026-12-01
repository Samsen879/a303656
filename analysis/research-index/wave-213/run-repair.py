from pathlib import Path
from shutil import copy2
from subprocess import run
from sys import argv,executable
from tempfile import TemporaryDirectory
src=Path(__file__).resolve().parent/"sources/2027"
with TemporaryDirectory(prefix="wave213-repair-") as wd:
    for name in ("five.py","six.py","joint.py","repair.py"):
        copy2(src/name,Path(wd)/name)
    run([executable,"-I","-B","repair.py",argv[1]],cwd=wd,check=True)
