"""Here: bash code/q31plus.sh 60 63 60 61 29 29 1 | python3 -I -B -S code/q31unique.py | cmp - code/receipts/q31unique.txt"""
from fractions import Fraction as F
from pathlib import Path
from math import gcd, lcm, ceil
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from q31range import fk, S
from q31plus import parse


def run(stream):
    line=next(stream)
    assert line.split()==['plus','60','63','60','61','29','29','76']
    primes=set()
    orders=set()
    big=amount=base=maxgamma=top=0
    for line in stream:
        key,*data=line.split()
        values=tuple(map(int,data))
        if key=='row':
            assert values[:2]==(60,29)
            assert values[7:]==(len(orders),len(primes),big,top,maxgamma,amount,base,sum(primes))
            continue
        assert key=='hit'
        p,D,C,h,g,w=values
        assert p not in primes and D==lcm(h,g) and 2*C*D+1==p and C<D
        assert 1<<60<=D<1<<61 and 1<<60<=C*D<1<<63 and C**3<=D
        factors=fk.factorize(D)
        assert max(factors)==29
        assert pow(9,D,p)==pow(25,D,p)==1
        assert all(gcd(p,pow(9,D//q,p)-1,pow(25,D//q,p)-1)==1 for q in factors)
        assert fk.is_inert(p) and fk.periods(p)==(h,g)
        n=gcd(h,g)
        k=D//n
        v=16*(D//max(h,g))
        if w>16:
            assert 16*k>n and v>=w and (w-1)**3*n<41**3*k
            assert v==w or 41**3*k<=w**3*n
            print("heavy",*values,"n",n,"k",k,"gamma",F(w,16))
            big+=1
        else:
            assert w==16 and (v==16 or 16*k<=n)
        cost=F(5*S,D)*F(4,3)**len(factors)
        amount+=ceil(cost*w/16)
        base+=ceil(cost)
        primes.add(p)
        orders.add(D)
        maxgamma=max(maxgamma,w)
        top=max(C,top)
    assert big==1 and len(primes)==32477
    ref=Path("code/receipts")
    _,rows,_=parse(ref/"q31p55_63_3_31.txt")
    assert rows[60,29][5:]==(len(orders),len(primes),big,top,maxgamma,amount,base,sum(primes))
    print('verified',len(primes),len(orders),amount,base)
    def bill(name):
        row,=[s for s in (ref/name).read_text().splitlines() if s.startswith('all ')]
        return list(map(int,row.split()[1:]))
    x=bill("q31audit.txt")
    y=bill("q31plus_audit.txt")
    assert y[8]==big and y[11]-y[12]==amount-base
    joint=x[11]+y[11]
    print('joint labels heavy units up1e18',x[7]+y[7],x[8]+y[8],joint,ceil(F(joint*10**18,S)))
    print('PASS')


if __name__=='__main__':
    run(sys.stdin)
