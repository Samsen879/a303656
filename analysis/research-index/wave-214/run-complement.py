from pathlib import Path
from sys import executable
from subprocess import run

src=Path(__file__).resolve().parent/"sources/2036"
run([executable,"-I","-B","q7.py","controls"],cwd=src,check=True)
