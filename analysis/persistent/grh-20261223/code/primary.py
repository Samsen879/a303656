"""Here: python3 -I -B -S code/primary.py"""
from fractions import Fraction as F
from math import comb,prod,gcd,lcm,isqrt
from itertools import product
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rays import fk,fac,invI
from native import fee16
from complement import loglo

def constants():
    assert 3*(F('.76')**4)>1 and 3**5*F('.51')**8>1
    assert 1+2*((1+F('.51'))/((1-F('.51'))*(1-F('.76')))-1)<25
    assert F(5,2)**4>25 and 13<16
    assert F('.35')**8*17**3>1 and 4*(1+F('.70')/F('.825'))<8
    assert F(20480,24000)**2*F(4,3)<1
    assert F(3,8)-F(8,900)-F('.36')>F('.006')
    # exp(.006t)/(24000t) increasing from t=10000
    assert 2**60>24000*10000 and F('.006')*10000>1
    assert F('.36')-F(1,3)-F(1,40)==F(1,600)
    assert 10000>2*600 and 2**2>F(42,16)
    assert 1/(3*loglo(3)**2)+1/(2*loglo(3))<1
    assert F(3,2048)<F('.001465')
    for v in range(8):
        assert 100*3**(2**v-1) >= (2**v*(v+1)*(v+2))**2
    assert 3**2>2*F(5,3)
def rat_hi_sqrt(t):
    return F(isqrt(t.numerator*2**200//t.denominator)+1,1<<100) if t else F()
def low_sqrt(t):
    return F(isqrt(t.numerator*2**200//t.denominator),1<<100)
def low_c(q):
    return prod((1+low_sqrt(F(1,l)))/(1-low_sqrt(F(1,l))) for l in fk.primes_upto(q-1) if l>2)
def c2(m,h):
    z=(h+1).bit_length()-1
    return comb(m+(1<<(z+1))-2,m)*(z+1)*(z+2)
def check():
    n=0
    for p in fk.primes_upto(101)[1:]:
        f=1/invI(p);y=F(1,p);rt=low_sqrt(y)
        for e in range(24):
            # L, after normalization, and Schur weights.
            row=sum(((rat_hi_sqrt(y**abs(e-u))*(f if e==0 and u else 1)) for u in range(24)),F())
            assert row<(1+rt)/(1-rt)
            n+=1
    print("local normalized rows",n)
    cases=0
    for q,N in ((3,0),(5,39),(7,22),(11,9),(13,6),(17,5)):
        ls=list(fk.primes_upto(q-1))[1:]
        m=len(ls)
        R=[1]
        for l in ls:
            R=[x*l**j for x in R for j in range(N+1-sum(fac(x).values()))]
        assert len(R)==comb(m+N,m)
        w={x:rat_hi_sqrt(invI(x)*x/F(c2(m,sum(fac(x).values())))) for x in R}
        # No C(q)^(-1/2) yet. Direct ordered pairs in the original inflation.
        val=F()
        S=1<<88
        for x in R:
            for y in R:
                a=lcm(x,y)
                z=w[x]*w[y]/(a*invI(a))
                val+=F((z.numerator*S+z.denominator-1)//z.denominator,S)
                cases+=1
        assert val<low_c(q)
        for z in range((N+1).bit_length()):
            mass=sum(F(1,c2(m,h)) for x in R if (h:=sum(fac(x).values()))+1>=1<<z and h+1<2<<z)
            assert mass<=F(1,(z+1)*(z+2))
    print("ordered exponent-vector tests",cases)
    n=0
    for p in fk.inert_primes(7,10000):
        h,g=fk.periods(p);D=lcm(h,g);q=fk.top_prime(p)
        a=fac(D)[q];r=D//q**a
        v=a.bit_length()-1
        den=2**v*(v+1)*(v+2)
        assert q**(a-1)*100>=den**2
        assert 3**sum(fac(r).values())<=r
        # Increase both periods by a common odd multiplier and check the universal price.
        L=2*(300001//D)+1;T=D*L
        assert T>300001 and T%2 and lcm(h*L,g*L)==T
        assert fee16(T,D//gcd(h,g),D//max(h,g))**3<=42**3*T
        n+=1
    print("prime tests",n)
if __name__=='__main__':constants();check()
