"""Here: python3 -I -B -S code/linesieve.py 6 13"""
from pathlib import Path
from fractions import Fraction as F
from math import ceil,isqrt,prod
from functools import lru_cache
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fk
from complement import loglo,loghi,ehi,sqrt_hi
from twosides import weights as oldweights,S as oldS,top
from hatseal import row as hat
P=255255
small=[3,5,7,11,13,17]
Z=10**9
root=Path(__file__).resolve().parent/'receipts'
def data(both=False,match=False):
    rows={}
    file='matchmass.txt' if match else 'bothmass.txt' if both else 'linemass.txt'
    assert not match or both
    for r in (root/file).read_text().splitlines()[1:]:
        m,rho,i,tail,y,a,c,b=map(int,r.split())
        f=prod(l-1 for k,l in enumerate(small) if not m>>k&1)
        assert f==rho and tail<=c<=a<=Z and c*c<=b*Z+2*Z and b<=a+1
        assert (m,y,i) not in rows and bool(a)==(both or not(i==1 and m&2))
        rows[m,y,i]=(F(a,Z),F(c,Z),F(b,Z),f)
    assert len(rows)==64*3*11
    if both:return rows
    for y in range(4,15):
        assert [top(max(rows[m,y,i][0] for i in range(3)).numerator*oldS,
                    max(rows[m,y,i][0] for i in range(3)).denominator)
             for m in range(64)]==oldweights(y)
    return rows
@lru_cache(None)
def sieves(bits):
    assert 5<=bits<=16
    z=1<<bits
    # Squarefree denominators with prime factors at least 19.
    g=[(1,F(1),F(1),F(1))]
    for l in fk.primes_upto(z):
        if l<19:continue
        if 19*l>z:
            g.append((l,F(2,l-3),F(1,l-2),F(1415,1000)))
        else:
            g.extend([(d*l,2*a/(l-3),b/(l-2),c*F(1415,1000)) for d,a,b,c in g if d*l<=z])
    ok=bytearray([1])*(z+1);ok[0]=0
    for p in fk.primes_upto(z):
        t=p if p<19 else p*p
        if t>z:break
        ok[t::t]=bytes(z//t)
    assert sorted(d for d,*_ in g)==[d for d in range(1,z+1) if ok[d]]
    r=[]
    for i in range(4,bits+1):
        block=[v for v in g if v[0]<=2**i]
        a,b,c=([v[k] for v in block] for k in (1,2,3))
        # Replace the main sums by lower values at an integer grid.
        den=10**12
        down=lambda row:F(sum((den*v.numerator)//v.denominator for v in row),den)
        r.append((i,down(a),down(b),sum(c)**2))
    return r
@lru_cache(None)
def delta(bits):
    # Upper product 1 + sum_d g(d)/d with l<=2^bits.
    x=10**15;v=x
    for p in fk.primes_upto(1<<bits):
        if p<19:continue
        e=p-3
        v=top(v*(p*e**3+(e+1)**3-e**3),p*e**3)
    return F(v-x,x)
def upper(a,c,b,rho,y,bits):
    # Returns conditional upper bounds of normalized second moments as
    # area + Fourier deficit * coefficient. Sieve on l>=19.
    t=2*delta(bits)
    d=delta(bits)
    low=F(1,2**(y-1))
    if a==0:return [(F(0),F(0))]
    # The constant part of the off-diagonal is the full second moment;
    # we discard a negative diagonal here, paid separately if helpful.
    h=sqrt_hi(rho)*sqrt_hi(b)
    V=b+F(2,3)*a*t+c*d/3
    C=(c+t/3)*low
    # An extra diagonal is always safe. The actual baseline has no extra
    # diagonal when z=16, hence the option (b,h).
    return [(a*a,F(0)),(b,h)]+[(V/g+C/u,h*v) for i,g,u,v in sieves(bits)[1:]]
def rounded(a,x):
    return top(a.numerator*x,a.denominator)
def masks(y,bits,r,units=2,ceilbits=44):
    A=data(r==4)
    ans=[]
    for m in range(64):
        sels=range(3) if r in (3,4) else (r,)
        M=[upper(*A[m,y,i],y,bits) for i in sels]
        a=max(A[m,y,i][0] for i in sels)
        # 2^(-j/units) upper
        val=[]
        for j in range(ceilbits*units+1):
            q,t=divmod(j,units)
            z=F(1,2**q) if not t else F(707106781187,10**12*2**q)
            assert units in (1,2) and z**units*2**j>=1
            val.append(max(min(u+z*v for u,v in block) for block in M))
        assert all(w>=t for w,t in zip(val,val[1:])) and val[0]<=a*a
        ans.append((a,val))
    return ans
if __name__=='__main__':
    y,bits=map(int,sys.argv[1:])
    A=data()
    print('baseline matches linecount',len(A))
    print('delta 1e-12',rounded(delta(bits),10**12))
    for i,g,u,v in sieves(bits):
        print(i,*(rounded(t,10**6) for t in (g,u,v)))
    for r in [0,1,2,3]:
        for m,(a,v) in enumerate(masks(y,bits,r)):
            if m in (0,1,3,7,15,31,63):print(r,m,'x1e9',rounded(a,Z),*(rounded(sqrt_hi(x),Z) if x else 0 for x in v[::16]))
