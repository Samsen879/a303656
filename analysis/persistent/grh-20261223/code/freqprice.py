"""Here: python3 -I -B -S code/freqprice.py 31 | cmp - code/receipts/freqprice31.txt"""
from pathlib import Path
import sys
from math import gcd,lcm,isqrt
sys.path.insert(0,str(Path(__file__).resolve().parent))
from linechoice import run,items,S,inflate
from quantileprice import pay,check
from functools import partial

def supply(p,q,h,g,C):
    D=lcm(h,g)
    r=D
    while not r%q:r//=q
    # floor of S I(r) lambda/D, not rounded prior to comparison.
    v=S*inflate(r)/(D*gcd(h,g))
    L=isqrt(p*v.numerator**2//v.denominator**2)
    assert L**2<=p*v*v<(L+1)**2
    for u,(key,a) in items(p,q,h,g,C):
        bound=L if u>1 else a[4]
        C["strict possible"]+=bound<min(a[1],a[4])
        yield u,((key,bound),a)
if __name__=='__main__':
    check()
    run(int(sys.argv[1]),partial(pay,limit=True),make=supply)
