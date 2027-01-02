"""Here: python3 -I -B -S code/carrytest.py | cmp - code/receipts/carrylabels.txt
Checks the change from true order to half-period using small test thresholds.
"""
from pathlib import Path
from math import lcm,gcd
from collections import Counter,defaultdict
from random import Random
from fractions import Fraction as F
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rotcheck import fk,fac,sign,invI
def run():
    bins=defaultdict(list)
    cnt=Counter()
    for p in fk.inert_primes(17,1<<20):
        h,g=fk.periods(p)
        D=lcm(h,g);M=p//2;C=M//D
        assert C%2 and C*D==M
        q=max(fac(D))
        if q<=7:continue
        if max(fac(M))!=q:
            cnt['other']+=1
            continue
        r=D//q**fac(D)[q];s=M//q**fac(M)[q]
        assert s%r==0
        assert gcd(2*M+1,15015)==1
        for c0 in (1,2,3):
            v=pow(3**(c0//2)*5**(c0%2),D,p)
            assert v==(p-1 if sign(c0,M) else 1)
            cnt['active']+=sign(c0,M)
        bins[q].append((r,s))
        cnt['all']+=1;cnt['changed']+=int(C!=1)
        cnt['changed3']+=int(C%3==0)
        t=3**fac(D).get(3,0);b3=3**fac(C).get(3,0)
        a,b=(D//t)//(h//gcd(h,t)),(D//t)//(g//gcd(g,t))
        assert gcd(a,b)==1 and a*b==D//gcd(h,g)//gcd(t,D//gcd(h,g))
        v=b3*(F(1,a)+F(1,b))/(2*C)
        assert 0<v<=1 and v==(F(1,a*(C//b3))+F(1,b*(C//b3)))/2
        if C==1 and D//gcd(h,g)<=31:
            m=max(z for z in range(1,32) if z%3 and D%z==0)
            assert F(16,31)<=F(1+m,2*m)<=v
    rng=Random(234)
    for rows in bins.values():
        for _ in range(min(32,len(rows)**2)):
            r,s=rng.choice(rows);t,u=rng.choice(rows)
            old=gcd(r,t)/invI(lcm(r,t));new=gcd(s,u)/invI(lcm(s,u))
            assert old<=new
            if s%3==u%3==0 and r%3 and t%3:
                assert 4*old<=3*new
                cnt['artificial']+=1
            cnt['pairs']+=1
    assert cnt['artificial']>0
    print('thresholds q>7, p<2^20',*sorted(cnt.items()),'PASS')
if __name__=='__main__':run()
