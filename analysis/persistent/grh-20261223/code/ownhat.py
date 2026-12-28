"""Here: python3 -I -B -S code/ownhat.py 226 6 0 5 18 1 30 54 76
Emit one or several independently conditioned prices on identical physical support.
"""
from fractions import Fraction as F
from pathlib import Path
from contextlib import redirect_stdout
from io import StringIO
from functools import cache
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from singlehat import data,single,sqrt_hi
from pairguard import counted
from slopegrid import emit_all
from linegrid import emit
def inputs(j,y,c,d,h,match,cuts):
    assert cuts==sorted(set(cuts))
    f=StringIO()
    with redirect_stdout(f):
        emit_all(j,y,c,d,h,match)
    lines=f.getvalue().splitlines()
    T=int(lines[0].split()[-1])
    assert (not cuts) or 0<cuts[0]<=cuts[-1]<=T
    print(lines[0],len(cuts)+1,0,*cuts)
    bank=data(True,bool(match))
    v=next(i for i,line in enumerate(lines) if line=='0')
    assert v>64
    prices=[]
    for m in range(64):
        old=counted(m,y,h,c,2,T,bank)
        one=single(m,y,h,c,2,T,bank)
        rho=sqrt_hi(old[52])
        assert len(old)==len(one)==T+1
        prices.append((old,one,rho))
    for low in [0]+cuts:
        for old,one,rho in prices:
            # Can use only high categories in the new rule.
            val=[min(x,one[low]*b) for x,b in zip(old,one)] if low else old
            assert all(a>=b>0 for a,b in zip(val,val[1:]))
            emit(rho,*[a/rho for a in val])
        for line in lines[65:75]:print(line)
    for line in lines[75:]:print(line)
if __name__=='__main__':
    a=list(map(int,sys.argv[1:]))
    inputs(*a[:6],a[6:])
