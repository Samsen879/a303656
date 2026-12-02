from pathlib import Path
from shutil import copy2
from subprocess import run
from sys import argv,executable
from tempfile import TemporaryDirectory
src=Path(__file__).resolve().parent/"sources/2049"
with TemporaryDirectory(prefix="wave217-release-") as d:
    for path in src.iterdir():
        if path.suffix in (".py",".cpp"):
            copy2(path,d)
    if argv[1]=="all":
        run(["g++","-O3","-std=c++17","release.cpp","-o","release"],cwd=d,check=True)
    run([executable,"-I","-B","release.py",argv[1]],cwd=d,check=True)
