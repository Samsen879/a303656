"""Here: python3 -I -B -S code/triadlocal.py"""
import sys,csv
from collections import Counter
from fractions import Fraction as F
from math import prod,gcd
from functools import lru_cache
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from triad import fk,inflation,root
I=lru_cache(None)(inflation)
def test(M,a,b,C,Ia,Ib,Id,tot):
    P=a*b
    assert M%a==M%b==0 and gcd(a,b)==C and M*C%P==0
    t=[a,b,C*C];v=[a*Ia**3,b*Ib**3,C*C]
    T=max(t);V=max(v)
    assert 1<=Ia**3<=a and 1<=Ib**3<=b and V>=T
    total=Id**2*min(F(C*C),F(144*P*P,M))
    def first(x):
        assert x**5<=600**10*T**8 and x**10*M<=600**20*T**19
    first(total)
    if C**50>=M**9:
        first(Id**2*C*C)
        tot['zero']+=1
    z=Id**3*F(P*P,M)
    assert z*z<=V**5
    assert z**60*M**14<=F(101,100)**180*V**171
    tot['different']+=t.index(T)!=v.index(V)
    tot['tested']+=1
    if M.bit_length()>=768 and (C**50>=M**9 or P*P*400>M):
        j=M.bit_length()
        assert T**25>1<<(6*j) and V**25>1<<(6*j)
        for idx in (t.index(T),v.index(V)):
            m=(a,b,C)[idx]
            assert m**25>1<<(3*j) and m**9>=2*M+1
        tot['eligible']+=1
def main():
    c=Counter()
    for k,row in enumerate(csv.reader((root/'sel.csv').open())):
        p,q,h,g=map(int,row)
        M=p//2;a=M//h;b=M//g;x=gcd(a,b)
        if k%181==0:assert fk.periods(p)==(h,g)
        test(M,a,b,x,I(a),I(b),I(M//x),c)
    assert c['tested']==46030 and c['different']>0
    print('labels',sorted(c.items()))
    c=Counter()
    P=fk.primes_upto(173)[1:]
    for i in range(72):
        # Large integer order data with known factorizations, no primality claim.
        L=[k for k in P if (k*163+i*17)%29<20]
        sets=[L[x::4] for x in range(4)]
        y=[prod(p**(3+(p+i*t)%11) for p in v) for t,v in enumerate(sets)]
        def cost(*pos):
            return prod(I(p) for x in pos for p in sets[x])
        a,b,d,n=y
        test(a*b*d*n,a*d,b*d,d,cost(0,2),cost(1,2),cost(0,1,3),c)
    print('large',sorted(c.items()))
    assert c['eligible']>=40
if __name__=='__main__':main()
