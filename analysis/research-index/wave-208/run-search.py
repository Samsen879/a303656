"""Compile and run one pinned search without adding a binary to the bundle."""
from pathlib import Path
from subprocess import run
from sys import argv, executable
from tempfile import TemporaryDirectory

source=Path(__file__).resolve().parent/"sources/1995"
with TemporaryDirectory(prefix="wave208-") as tmp:
    run(["g++","-O3","-std=c++17",str(source/"bucket.cpp"),"-o",str(Path(tmp)/"bucket")],check=True)
    run([executable,"-I","-B",str(source/"replay.py"),"48",argv[1]],cwd=tmp,check=True)
