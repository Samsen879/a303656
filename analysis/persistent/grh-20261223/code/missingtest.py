"""Here: python3 -I -B -S code/missingtest.py"""
from fractions import Fraction as F
from math import gcd,lcm,prod
from collections import Counter
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fk
def test():
    z=F('.5142');a=F('.515');m=F('.718')
    assert z*z<F('.265') and F(1,2)+F('1.416')/100<=z
    assert z*z+F('2.0025')/10000<a*a
    assert z*z/3+3*F('2.0025')/10000<a*a
    assert z/8+m/100<a*a and m/4+z*z/5<a*a and z<m*m
    assert a*(1+13*F('.693148'))/8192<F('.000632')
    # Exactly count projections on real inert primes below the analytic range.
    seen=Counter()
    ndiv=total=0
    for p in fk.inert_primes(20000,250000):
        h,g=fk.periods(p)
        M=(p-1)//2
        D=lcm(h,g);C=M//D;n=gcd(h,g)
        q=fk.top_prime(p)
        assert q==max(fk.factorize(D))
        assert (n%q==0) or (M//h)%q==0 or (M//g)%q==0
        total+=1
        ndiv+=int(n%q!=0)
        if (100*M//h*(M//g))**2>M or 8*C>q or n%q or seen['p']>=8:continue
        seen['p']+=1
        r=D
        while r%q==0:r//=q
        for c in ((0,0),(1,0),(0,1),(1,1)):
            for w in (1,3,p-2):
                L=fk.fibre(p,c,w)
                seen['points']+=len(L)
                for d in range(1,r+1):
                    if r%d:continue
                    x=gcd(h,d);y=gcd(g,d);v=gcd(n,d)
                    assert x*y==d*v
                    t=Counter((i%x,j%y) for i,j in L)
                    s=F(sum(u*u for u in t.values())*v,n*n)
                    assert C*C*s<=a*a
                    seen['d']+=1
    assert seen['p']==8 and ndiv>0
    print('inert',total,'missing top',ndiv,'small sample',seen['p'],'points',seen['points'],'projections',seen['d'],'PASS')
if __name__=='__main__':test()
