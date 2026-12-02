"""Recompute every CRT pre-screen count via the pinned kernel's count-only branch."""
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess

ROOT = Path(__file__).resolve().parent / 'sources/1070'
SOURCE = ROOT / 'third81-full.cpp'
code = SOURCE.read_text()
line = '        auto scan=run<37>(x,lo,hi,"scan",false);'
if code.count(line) != 1:
    raise ValueError('pinned scan call must be unique')
# The original already emits a count row before this line. Return there.
with TemporaryDirectory() as work:
    cpp = Path(work)/'count.cpp'
    exe = Path(work)/'count'
    cpp.write_text(code.replace(line, '        return 0;\n'+line))
    subprocess.run(['g++','-O3','-std=c++17',str(cpp),'-lgmpxx','-lgmp','-o',str(exe)],check=True)
    for root in range(2):
        for j in range(4):
            expected = (ROOT/f'root{root}_shard{j}.out').read_text().splitlines()[0].split()[:7]
            got = subprocess.check_output([exe,str(root),str(j),'4','confirmed-run'],text=True).split()[:7]
            if got != expected:
                raise ValueError((root,j,got,expected))
            print(root,j,*got)
