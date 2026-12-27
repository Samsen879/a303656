#!/usr/bin/env python3
"""Here: python3 -I -B code/stress_witness.py code/receipts/coarse20.txt code/receipts/high299.csv"""
from collections import Counter
from fractions import Fraction as F
from math import ceil,gcd,isqrt,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import Cell,fac,fee,fk,inflation,multiplier
from staircap import steps
from stress_sum import U,parse,reserve,show_results
from ordinary_check import show

def certify(source,lo=2*10**10,hi=10**11):
    rows=Path(source).read_text().splitlines()
    assert rows[0]=='p,h,g'
    primes=set()
    total=0
    data=[]
    for row in rows[1:]:
        p,h,g=map(int,row.split(','))
        assert lo<p<=hi and p%4==3 and p not in primes
        primes.add(p)
        x=Cell(h,g)
        assert x.D>x.H and x.ell<=2000 and (p-1)%(2*x.D)==0
        for a,t in [(9,h),(25,g)]:
            assert t>0 and prod(q**v for q,v in fac(t).items())==t
            assert pow(a,t,p)==1
            for q in fac(t):
                assert 2<=q<=2000 and all(q%j for j in range(2,isqrt(q)+1))
                assert gcd(p,pow(a,t//q,p)-1)==1
        assert x.D*x.D>p
        assert fk.periods(p)==(h,g)
        total+=int(U*multiplier(x.ell)*inflation(x.r)*x.r*F(x.D//x.H-1,x.D)**2)
        data.append(x)
    print("supplement",len(data),"min and max p",min(primes),max(primes),"max D",max(x.D for x in data))
    print("supplement floor",total,int(F(total*10**15,U)))
    print("actual (9) and capped upper for the supplement x10^15")
    z=sum(ceil(10**19*fee(x,y)) for x in data for y in data if x.ell==y.ell)
    K=steps([(x,1) for x in data])
    print((z+9999)//10000,ceil(K*10**15))
    assert z<=ceil(K*10**19)
    return F(total,U)


if __name__=="__main__":
    assert __debug__
    reserve()
    low=show_results([sys.argv[1]])
    extra=certify(sys.argv[2])
    assert (low+extra)*U>(F(97,1000)**2)*U
    print("certified witness",int((low+extra)*U),int(10**15*(low+extra)))

    if len(sys.argv)>3:
        more=show_results([sys.argv[1],sys.argv[3]])
        assert more>F(1032367,10**8)
        start=sum(row[2] for f in (sys.argv[1],sys.argv[3]) for row in parse(Path(f).read_text())[2].values())
        extra=certify(sys.argv[4],10**11,4*10**11)
        diag=F(start,U)+extra
        assert diag>F(97,1000)**2
        print("diagonal-only witness",start,int(extra*U),int(diag*U),int(diag*10**15))
