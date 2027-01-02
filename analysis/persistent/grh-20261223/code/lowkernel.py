"""Here: python3 -I -B -S code/lowkernel.py"""
from fractions import Fraction as F
from math import ceil,prod,gcd,lcm,isqrt
from itertools import product
from collections import defaultdict
from pathlib import Path
from functools import lru_cache
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import expbounds,logbounds,fac,fk

def constants():
    # Large window case. Use powers to avoid exponentiation by exp(180).
    L=180
    E=expbounds(F(180),520)[0]
    assert logbounds(F(L))[1]<6
    T=F(174)
    assert F(6)*T/expbounds(T/20)[0]+F('2.02')*F('3.2')/F('.9')<8
    assert L**6 < E
    assert (1+F('3.11')/T)*(1+1/T**2)<1+F('3.2')/T
    assert F('1.415')**2>2 and F('1.018')**2>L/T
    assert 2*F('1.415')*(1+F('1.6')/T)*F('1.018')+8/T<F('2.96')
    # Lower bound.
    assert E>L**8 and 1+F('3.11')/L+1<=L
    assert (1-F(8,L))**2*(1+F('3.11')/L)+F(1,L)<1-F(10,L)
    assert prod(1-F(a,L) for a in [8,2,F('4.11')])>1-F(15,L)
    assert (L*L+4)*L<E and 2*L**4<E and 2*L**3<E
    assert 1+F(2,L)<F('1.02')
    print('constants PASS lower,upper coefficients at L=180 x1e5',
          int(2*F('1.414')*(1-F(16,L))*10**5),
          ceil((2*F('1.415')*(1+F('1.6')/T)*F('1.018')+8/T)*10**5))

@lru_cache(None)
def inflation(a):
    return prod(((F(4,3) if p<=31 else F(2)) for p in fac(a)),start=F(1))

def local():
    count=0
    for p in fk.primes_upto(353):
        if p==2:continue
        I=inflation(p)
        for n in [F(1,4),F(1),F(2),F(p-1),F(p,2)]:
            # t=n/sqrt(p), z=t/sqrt(p)
            z=n/p
            if z>=1:continue
            for i in range(12):
                val=sum(I*z**h if not i and h else (z**(h-i) if h>=i else n**(h-i)) for h in range(13))
                assert val<=(1+1/n)**i*(1+z)/(1-z)
                count+=1
    print('local weighted rows',count,'PASS')

def formal():
    # u_p = sqrt(2/p)*v_p. The full product, both truncated quadratic
    # forms and truncated marginal mass have rational entries.
    primes=[37,41,43,47,53,59,61,67]
    base={p:F(3) if p<50 else F(2) for p in primes}
    ns=[prod(p for p,v in zip(primes,s) if v) for s in product([0,1],repeat=len(primes))]
    b={m:prod(base[p] for p in fac(m)) for m in ns}
    full=prod(1+F(2,p)*(base[p]**2+2*base[p]) for p in primes)
    mass=prod(1+F(2,p)*base[p]**2 for p in primes)
    for limit in (10**4,10**7,10**10,10**14):
        part=sum(b[m]**2*inflation(m)/m for m in ns if m<=limit)
        num=edge=0
        for m in ns:
            for n in ns:
                d=lcm(m,n)
                w=b[m]*b[n]*inflation(d)/d
                if n>limit:edge+=w
                if m<=limit and n<=limit:num+=w
        assert all(isinstance(t,(F,int)) for t in (edge,num,part,full,mass))
        assert full-2*edge<=num<=full and 0<part<=mass
        if limit==10**14:assert part==mass and num==full
        print('tensor',limit,'rows',sum(m<=limit for m in ns),'ratio down x1e8',int(num*10**8/part))

def actual():
    # Real (W1) and the grouped diagonal, compared at fixed q and r.
    for j in (8,10,12,14,15):
        raw=defaultdict(list)
        for p in fk.inert_primes(7,2<<j):
            if j!=15 and p<=1<<j:continue
            h,g=fk.periods(p);D=lcm(h,g);q=fk.top_prime(p)
            a=fac(D)[q]
            r=D//q**a
            raw[q].append((r,a,F(D,max(h,g))))
        pairs=0;full=diag=relax=0
        cells=groups=0
        for q,row in raw.items():
            H=defaultdict(F);B=defaultdict(F)
            for r,a,v in row:H[r]+=v/q**a;B[r,a]+=v
            groups+=len(H);cells+=len(B)
            kappa=F(4,3) if q<=31 else F(1)
            u=sum(v*v*inflation(r)/r for r,v in H.items())
            v=sum(F(a*(a+1),q**(2*a)*r)*inflation(r)*x*x for (r,a),x in B.items())
            w=sum(x*y*inflation(lcm(r,s))/lcm(r,s) for r,x in H.items() for s,y in H.items())
            t=sum(x*y*inflation(lcm(r,s))*gcd(r,s)/((r*q**a)*(s*q**b))
                  for r,a,x in row for s,b,y in row)
            assert w==t and u<=w and u<=v
            diag+=kappa*u;full+=kappa*t;relax+=kappa*v;pairs+=len(row)**2
        if j==15:assert groups<cells<sum(map(len,raw.values()))
        print('inert' if j<15 else 'pooled below',j if j<15 else 16,sum(map(len,raw.values())),pairs,cells,groups,
              'diag full relax x1e12 up',*(ceil(x*10**12) for x in (diag,full,relax)))

if __name__=='__main__':
    constants();local();formal();actual()
