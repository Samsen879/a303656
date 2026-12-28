"""Here: python3 -I -B -S code/jointres.py
Upper bounds on the joint log-residue weights, and independent price checks.
"""
import sys,csv
from fractions import Fraction as F
from pathlib import Path
from functools import lru_cache
from collections import Counter
from math import gcd,prod,ceil,isqrt
sys.path.insert(0,str(Path(__file__).resolve().parent))
from triad import fk,root,inflation
from capacity import pow2_hi
from complement import loghi,loglo
from moments import expbounds
I=lru_cache(None)(inflation)
def dec(z):
    a,r=divmod(-z,1)
    assert a<0
    return pow2_hi(r.numerator,r.denominator)/2**(-a)
def total(J,s):
    assert s in (0,F(1,128)) and J>=288
    a=F(5,6)-s
    b=F(2,3)-s-a/2
    c=1-6*s-F(1,32)
    assert b==F(1,4)-s/2>0 and c>=F(1,2)
    # Use 20^(a/2) < 4 since a/2<=5/12.
    assert 20**5<4**12
    z=8*(F('.648')/c+F('.00002'))*dec(c*J/6)
    w=16*F('1.296')*(1+1/(2*a))*(1+1/(2*b))**5*dec(a*(J-1)/4)
    return z,w
def kconstants():
    assert all(I(p)**3<=p for p in fk.primes_upto(64)[1:])
    c6=prod(max(1,I(p)**6/p) for p in fk.primes_upto(64)[1:])
    assert c6<2**6 and 2**6*144<5**6 and 5+F(41,16)<8
    assert 2*F(4,3)*F(3,2)<=5 and 4*F(37,36)<=5
    assert 48*loglo(2)>33 and loghi(1280)<F('7.2')
    assert 960<2**48 and 4*48<2**48
    assert 1+F(2,330)+F(1,2)<2
    assert 2*F(1,2**96)+F(4,2**288)+F(8,2**144)<F(1,2)
    assert 12*expbounds(F(1),20)[0]>32 and F('.242')*(5*12+F('4.2'))<16
    assert F(5,1)*2*(1+F(1,2**287))<F('10.01')
    print('inflation sixth power ceiling x1e9',ceil(c6*10**9))
    for J,K,B,A in ((288,F('6.19e-14'),F('2.82e-13'),F('.000620')), (320,F('1.58e-15'),F('9.03e-15'),F('.00001582'))):
        for s,v in [(F(),K),(F(1,128),B)]:
            t,w=total(J,s)
            assert t+w<v
            print('mass',J,s,'x1e20',*(ceil(x*10**20) for x in (t,w,t+w)))
        z=F('10.01')*(10**9*K+9*B)
        assert z<A
        print('cost at mean 1e9',J,'x1e15',ceil(z*10**15))
        # Multiplicities in the finite optimal price must not be used twice.
        for l in (root/f'chargeplan{J}.txt').read_text().splitlines():
            if l.startswith('cap'):
                n=int(l.split()[2]);q=list(map(int,l.split()[5:9]))
                print('finite cap',J,n,'x1e8',*(v-A*10**8 for v in q))
def compare(M,a,b,C,I1,I2,tot):
    assert gcd(a,b)==C and M%a==M%b==0
    m=a*b//C
    k=m//C
    n=M//m
    assert k*n==M//C and M==n*m
    assert I2**3<=n and I2**6<=64*n
    # Two pieces respectively C min(1,12 sqrt(m/n)) and Z=C(k/n)^(1/3).
    # Compare with C*5*m^(1/6) and C*k^(1/3).
    assert I2**6*min(F(1),F(144*m,n))**3<=5**6*m
    assert I2**3*F(k,n)<=k
    if M<400*(a*b)**2 and m>=2**48:
        assert 2*M+1<=m**10
        tot['window']+=1
    if C**6>M:
        assert n*k<=C**5
        tot['zero']+=1
    assert I1>=1
    tot['tested']+=1
def test():
    tot=Counter()
    with (root/'sel.csv').open() as f:
        for j,row in enumerate(csv.reader(f)):
            p,q,h,g=map(int,row)
            M=p//2
            a,b=M//h,M//g
            C=gcd(a,b);k=a*b//(C*C)
            n=gcd(h,g)
            assert I(n*k)<=I(k)*I(n)
            if j%149==0:
                assert fk.periods(p)==(h,g)
                # Use the multiplicative identity, enumerate the divisors separately.
                from moments import fac
                v=[(1,F(1))]
                for l in fac(n*k):
                    v.extend([(s*l,w*(I(l)-1)) for s,w in v])
                assert all(M%(C*s)==0 for s,w in v)
                assert sum(w for s,w in v)==I(n*k)
                tot['expand']+=1
            compare(M,a,b,C,I(k),I(n),tot)
    assert tot['tested']==46030
    print('inert small-top tests',sorted(tot.items()))
    cnt=Counter()
    P=fk.primes_upto(193)[1:]
    for j in range(120):
        w=[p for p in P if (p+17*j)%13<10]
        sets=[w[i::4] for i in range(4)]
        v=[prod(p**(4+(j*i+3*p)%7) for p in x) for i,x in enumerate(sets)]
        a,b,C,n=v
        compare(a*b*C*n,a*C,b*C,C,prod(I(p) for p in sets[0]+sets[1]),prod(I(p) for p in sets[3]),cnt)
    print('synthetic big tests',sorted(cnt.items()))
    assert cnt['window']>=80 and cnt['zero']>=70
if __name__=='__main__':
    kconstants()
    test()
