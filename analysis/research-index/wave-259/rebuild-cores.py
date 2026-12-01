"""Rebuild the C++ core enumerator and compare every bucket."""
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory

root=Path(__file__).resolve().parent
with TemporaryDirectory(prefix='a303656-wave259-') as work:
    exe=Path(work)/'core-check'
    run(['g++','-std=c++20','-O3',str(root/'core-audit.cpp'),'-o',str(exe)],check=True)
    result=run([str(exe)],capture_output=True,check=True)
assert result.stdout==(root/'core-buckets.txt').read_bytes()
print('Thirty independently compiled core buckets match.')
