"""Here: python3 -I -B -S code/domaincap.py 9 2048 2560"""
from pathlib import Path
from fractions import Fraction as F
from math import ceil
import sys,io,contextlib
sys.path.insert(0,str(Path(__file__).resolve().parent))
from chargeplan import pre,cap,choose
from polarprice import reprice
root=Path(__file__).resolve().parent/'receipts'
def rows(end,stops):
    for J in (288,320):
        with contextlib.redirect_stdout(io.StringIO()):
            g=choose(J)
        print('J',J,'end',end)
        for n in stops:
            t=cap(J,n,end,*g)
            # One independent multiplication for each of the conditional options.
            for name,u in (('res',62000 if J==288 else 1582),
                           ('field',96228 if J==288 else 81842),
                           ('axis',432028 if J==288 else 143042)):
                print(name,n,*(v-u for v in t))
            raw=(root/f'front_{n}_4_{end}.txt').read_text().splitlines()
            assert t[0]==int(raw[1].split()[2]) and all(t[c]<=int(raw[1+c].split()[2]) for c in range(4))
if __name__=='__main__':
    e,*a=map(int,sys.argv[1:])
    rows(e,a)
