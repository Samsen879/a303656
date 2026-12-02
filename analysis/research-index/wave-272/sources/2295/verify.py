from fractions import Fraction as F
from math import isqrt

X, H, v = 10**8, 215444, 97
assert (H-1)**3 < X**2 <= H**3
pmax=isqrt(2*X+24)
mark=bytearray(b'\1')*(pmax+1)
mark[:2]=b'\0\0'
for d in range(2,isqrt(pmax)+1):
    if mark[d]:
        mark[d*d::d]=bytes((pmax-d*d)//d+1)
primes=[d for d in range(2,pmax+1) if mark[d]]

def parts(n):
    ans={}
    for p in primes:
        if p*p>n: break
        e=0
        while n%p==0:
            n//=p
            e+=1
        if e: ans[p]=e
    if n>1: ans[n]=1
    return ans

def factors(n):
    w,g,j,b=F(1),F(1),F(1),0
    for p,e in parts(n).items():
        if p%4==3 and e%2: w=F(0)
        if p%4!=1: continue
        g*=F(e+1,2)
        w*=e+1
        if p<=v:
            cp=F(p-2,2*p-1)
            j/=2*cp
            w*=cp
        else:
            b+=1
    if w: assert w==2**b*g/j
    return w,g,j,b

def ceil(q):
    return -((-q.numerator)//q.denominator)

for phase,Z,expect in [(73,97406569,182),(181,94989637,179)]:
    W=[]
    for m in range(Z+1+(phase-Z-1)%216,Z+H+1,216):
        a,g,j,b=factors(m)
        c,k,l,d=factors(m+24)
        if a*c:
            assert a*c==2**(b+d)*g*k/(j*l)
            W.append(a*c)
    assert len(W)==expect
    mass=sum(W)
    cauchy=ceil(mass**2/sum(w*w for w in W))
    scale=10**9
    sqrt_upper=lambda w:F(isqrt(w.numerator*scale**2//w.denominator)+1,scale)
    h=ceil(mass**3/sum(w*sqrt_upper(w) for w in W)**2)
    assert (cauchy,h)==({73:(136,146),181:(121,133)}[phase])
    assert 0<cauchy<=h<=expect
    print(phase,Z,len(W),cauchy,h)
for m,phase in ((15625,73),(218125,181)):
    assert m%216==phase and factors(m)[0]*factors(m+24)[0]>0
    assert any(e>1 and p%4==1 for p,e in parts(m).items())
