"""Build the pinned fixed-axis search in a fresh temporary directory."""
from pathlib import Path
from shutil import copy2
from subprocess import run
from sys import argv,executable
from tempfile import TemporaryDirectory

src=Path(__file__).resolve().parent/"sources/2012"
with TemporaryDirectory(prefix="wave211-search-") as wd:
    wd=Path(wd)
    for name in ("batch.cpp","five.py","six.py"):
        copy2(src/name,wd/name)
    run(["g++","-O3","-std=c++17","batch.cpp","-o","batch"],cwd=wd,check=True)
    run([executable,"-I","-B","six.py",*argv[1:]],cwd=wd,check=True)
