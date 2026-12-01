"""Rebuild the pinned C++ join in a temporary directory."""
from pathlib import Path
from shutil import copy2
from subprocess import run
from sys import argv,executable
from tempfile import TemporaryDirectory
src=Path(__file__).resolve().parent/"sources/2018"
with TemporaryDirectory(prefix="wave212-join-") as wd:
    for name in ("five.py","six.py","joint.py","joint.cpp"):
        copy2(src/name,Path(wd)/name)
    if argv[1]=="focus":
        run(["g++","-O3","-std=c++17","joint.cpp","-o","joint"],cwd=wd,check=True)
    run([executable,"-I","-B","joint.py",argv[1]],cwd=wd,check=True)
