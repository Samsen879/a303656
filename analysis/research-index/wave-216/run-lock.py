from pathlib import Path
from shutil import copy2
from subprocess import run
from sys import executable
from tempfile import TemporaryDirectory

src=Path(__file__).resolve().parent/"sources/2042"
with TemporaryDirectory(prefix="wave216-lock-") as folder:
    for path in src.iterdir():
        if path.suffix in (".py",".cpp"):
            copy2(path,folder)
    run(["g++","-O3","-std=c++17","batch.cpp","-o","batch"],cwd=folder,check=True)
    run([executable,"-I","-B","six7.py","lock"],cwd=folder,check=True)
