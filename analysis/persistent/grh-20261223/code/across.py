"""Here: python3 -I -B -S code/across.py"""
from pathlib import Path
from fractions import Fraction as F
from math import lcm,prod,ceil,comb
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fk,divisors
from cost39 import inflate

def bounds():
    test=(128,4096,4097,65536,2**26,2**26+81,2**26+82,2**27,2**28)
    print('L ceil-log2(L+1), lower bound on j*(x-.2), ceil(4*bound)')
    for L in test:
        k=L.bit_length()
        boost=F(8,5)*(L-3*k-2**26)
        g=max(boost,-2**14*(L+1))
        assert g<=2*(L+1)
        print(L,k,g,ceil(g*4))
    assert (2**26+81)-3*(2**26+81).bit_length()==2**26
    assert (2**26+82)-3*(2**26+82).bit_length()>2**26
    assert -2**26+60*(1<<20)+121<=-4100000
    assert F(2*129,1<<128)<F('.00005')
    assert F('.404')+F('.798')/9+F(6+129,1<<128)<F('.5')
    assert F('.904')/10<F('.096')
    assert 3*(8192+2)+F(3,2)*16384+1<65536
    assert F(2**17+1,1)<F('.096')*2**21
    assert F(2**17+1,1)+F(4,129)<F('.096')*2**21
    assert F('.202')+F(1,1<<128)<3*F('.096')
    assert 5*2**21<2**24
    assert 5**32<2**75
    assert F(40,3)*2*64*4*5**32*2**24*F(1000,693)<2**120
    print('arithmetic PASS')
def groups():
    # Canonical assignment of each large prime to one of the axes.
    small=0;duplicate=0;count=0
    for m in range(1,256,2):
        v=divisors(m)
        for a in v:
            for b in v:
                if lcm(a,b)!=m:continue
                s=a*b
                assert m<=s and all(x in v for x in (a,b))
                small+=1
                for i,j in ((263,1),(263,269),(263,263)):
                    witness={263} if j in (1,263) else {263,269}
                    choices=divisors(i*j)
                    for t in choices:
                        u=a*t;w=b*(i*j//t);n=lcm(u,w)
                        assert n==m*lcm(t,i*j//t) and n//m>=prod(witness)
                        assert n%263==0
                        phi=prod(p**(e-1)*(p-1) for p,e in fk.factorize(n).items())
                        # Fourth powers avoid all fractional exponents.
                        lhs=(inflate(n)**2/phi)**4*m**2/s**3
                        rhs=F(64*len(v)**3,prod(witness))**4/m**5
                        assert lhs<=rhs
                        count+=1;duplicate+=j==i and t==i
    for e in range(256):assert (e+1)**5<=comb(e+31,31)
    print('small pairs, assignments, repeated split',small,count,duplicate,'PASS')

def short():
    # A short interval test on actual primes and on unordered products.
    P=[p for p in fk.primes_upto(1100) if p>31]
    for lo,hi in ((100,200),(521,815),(3000,4000),(10**4,15000),(50000,51000),(120000,121000),(10**6,10**6+2**15)):
        one=two=same=F(0)
        for p in P:
            if lo<=p<=hi:one+=F(1,p)
            if lo<=p*p<=hi:same+=F(1,p)
            for q in P:
                if p<q and lo<=p*q<=hi:two+=F(1,p*q)
        allterms=sum((F(1,lcm(*t)) for i,p in enumerate(P) for t in [(p,1)]+[(p,q) for q in P[i:]]
                         if lo<=t[0]*t[1]<=hi),F(0))
        assert allterms==one+two+same
        print('sample interval',lo,hi,'x1e12 up',*[ceil(10**12*x) for x in (one,two,same)])
if __name__=='__main__':bounds();groups();short()
