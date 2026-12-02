"""Run the original #1035 verifier with its minimal pinned stack layout."""
from pathlib import Path
from shutil import copy2, copytree
from tempfile import TemporaryDirectory
import subprocess
import sys

ROOT=Path(__file__).resolve().parent

with TemporaryDirectory(prefix='native-raw-') as work:
    stack=Path(work)
    copy2(ROOT/'sources/701/rankzero_sixth.py',stack)
    copytree(ROOT/'sources/205',stack/'base205')
    subprocess.run([sys.executable,'-I','-S','-B',str(ROOT/'sources/1035/raw_k94_p15.py'),
                    str(stack)],cwd=ROOT/'sources/1021',check=True)
