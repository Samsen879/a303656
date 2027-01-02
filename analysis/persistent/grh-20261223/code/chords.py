"""Here: python3 -I -B -S code/chords.py | cmp - code/receipts/chords.txt"""
from fractions import Fraction as F
from itertools import product
from collections import Counter,defaultdict
from math import gcd,lcm,isqrt,prod,ceil
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from selector import params,fk
from siftdir import primes

def vf(s):
    return (s-1)*(s-2)*(s*s-6*s+10)

def sf(s):
    if s==1:return 0
    return 6*vf(s)+18*vf(s)//(s-1)+12*(3*s*s-15*s+20)

def proper(s):
    return [u for u in range(3,s,2) if s%u==0]

def primitive(f,limit):
    z={}
    for s in range(3,limit+1,2):
        z[s]=f(s)-sum(z[d] for d in proper(s))
    return z

def phi(s):
    return sum(gcd(a,s)==1 for a in range(s))

def directly(s):
    # Count ordered configurations of exact order s and sum all squared
    # determinants by Ramanujan sums, without floating-point roots.
    ram=[sum((-1)**len(sub)*(s//prod(sub)) for flags in
          product((0,1),repeat=len(ps)) for sub in
          [[p for a,p in zip(flags,ps) if a]] if j%(s//prod(sub))==0)
          for ps in [[p for p in primes(s) if s%p==0]] for j in range(s)]
    pairs=Counter()
    taken=0
    for a,b,c,d in product(range(1,s),repeat=4):
        if min(a!=b,a!=c,b!=d,c!=d,(a+d-b-c)%s!=0) and gcd(a,b,c,d,s)==1:
            co=(a+d,b,c,b+c,a,d)
            taken+=1
            for i,r in enumerate(co):
                for j,w in enumerate(co):
                    pairs[(r-w)%s]+=1 if (i<3)==(j<3) else -1
    return taken,F(sum(ram[h]*n for h,n in pairs.items()),phi(s))

def inputs():
    limit=51
    V=primitive(vf,limit)
    P=primitive(sf,limit)
    assert 6**46*46<1<<127
    for s in range(3,22,2):
        assert directly(s)==(V[s],P[s])
    order={}
    norms=defaultdict(Counter)
    for row in Path("code/receipts/chordnorm.txt").read_text().splitlines():
        what,*t=row.split()
        s,*rest=map(int,t)
        if what=='order':
            assert s not in order
            order[s]=rest
        else:
            assert what=='norm'
            val,num=rest
            assert num>0 and val>0 and not norms[s][val] and gcd(s,val)==1
            norms[s][val]=num
    assert order.keys()==norms.keys()==V.keys()
    for s in V:
        d,n,n1,m,b,k=order[s]
        assert d==phi(s) and n*d==V[s] and n==sum(norms[s].values())
        assert n1+norms[s][1]==n and m>=b==max(norms[s]) and k==len(norms[s])
        assert all(v<1<<62 for v in norms[s])
        assert 0<P[s]<=6*s**4
    print('norms',limit,'orders',len(V),'tuples',sum(V.values()),
          'orbits',sum(v[1] for v in order.values()),'values',sum(map(len,norms.values())))
    return norms

def exceptions(norms):
    # Filter divisors by a necessary smooth-order condition only.
    N=1
    for a in primes(51):
        d=1
        while d*a<=1<<62:d*=a
        N*=d
    tested=large=residual=0
    candidates=set()
    for s in norms:
        for v in norms[s]:
            if v<=10**7:continue
            assert s>=23
            large+=1
            g=gcd(v,pow(9,N,v)-1,pow(25,N,v)-1)
            if g<=10**7:continue
            for a in range(2,5000):
                while g%a==0:g//=a
            residual+=g>10**7
            assert g<5*10**11
            q=max(a for a in primes(s) if s%a==0)
            for j in range(1,g//10**7+1):
                tested+=1
                p,rem=divmod(g,j)
                if rem or p<=10**7 or p%4!=3 or (p-1)%s or pow(2,p-1,p)!=1:continue
                m=(p-1)//2;d=1
                for a in primes(q):
                    while m%a==0:m//=a;d*=a
                if pow(9,d,p)==pow(25,d,p)==1:candidates.add((s,p))
    print('smooth',N.bit_length(),'large',large,'residual',residual,
          'cofactors',tested,'candidates',len(candidates))
    assert len(candidates)==9
    for s,p in sorted(candidates):
        assert all(p%a for a in range(2,isqrt(p)+1)) and fk.is_prime(p) and fk.is_inert(p)
        _,q,h,g,n,D,u,v,r=params(p);Q=D//r
        if s%Q:
            print('excluded',s,p,Q)
            continue
        assert s==q==Q==h//u==g//v
        roots=[pow(9,u*k,p) for k in range(1,q)]
        assert len(set(roots))==q-1 and 1 not in roots
        cells=Counter()
        value={}
        for a,b in product(roots,repeat=2):
            if a==b:continue
            x=(1-b)*pow(a-b,-1,p)%p
            key=pow(x,q,p),pow(1-x,q,p)
            value[key]=x
            cells[key]+=1
        counts=Counter()
        best=[1]*4
        for key,b in cells.items():
            k=(1+isqrt(1+4*b))//2
            assert k*(k-1)==b
            counts[k]+=1
            x=value[key]
            for c in range(4):
                if pow(x*5**(c%2)*pow((1-x)*3**(c//2),-1,p),D,p)==1:
                    best[c]=max(best[c],k)
        assert sum(cells.values())==(q-1)*(q-2)
        assert max(counts)==max(best)<=4
        print('exception',q,p,h,g,counts[2],counts[3],counts[4],*best)

def small(norms):
    # Independent enumeration over all normalized cosets versus integer
    # product divisibility and pair-ratio counts.
    ct=Counter()
    for p in primes(5000):
        if p%4!=3 or p<=5:continue
        old={}
        for s in norms:
            if (p-1)%s:continue
            ct['groups']+=1
            cells=Counter((pow(x,s,p),pow(1-x,s,p)) for x in range(2,p))
            assert sum(n*(n-1) for n in cells.values())==(s-1)*(s-2)
            total=sum(n*(n-1)*(n-2) for n in cells.values())
            old[s]=total-sum(old[d] for d in proper(s))
            assert 0<=old[s]<=total
            ct['primitive']+=old[s]
            if old[s]:
                ct['positive']+=1
                v=0
                for a,k in norms[s].items():
                    while a%p==0:a//=p;v+=k
                assert v>=old[s]
            if p<500 and s<=19:
                u=[x for x in range(2,p) if pow(x,s,p)==1]
                hit=Counter()
                for a,b in product(u,repeat=2):
                    if a!=b:
                        x=(1-b)*pow(a-b,-1,p)%p
                        hit[pow(x,s,p),pow(1-x,s,p)]+=1
                assert hit==Counter({k:n*(n-1) for k,n in cells.items() if n>1})
                ct['ratios']+=1
    print('cosets',dict(sorted(ct.items())))

def up_int(a,b):return (a+b-1)//b

def prices():
    T=10**18
    # log(2) via 2*atanh(1/3). Also exp(2*.896)>6.
    a=sum(F(2,(2*h+1)*3**(2*h+1)) for h in range(20))
    b=a+F(1,3**40)
    m=F(896,1000)
    from math import factorial
    assert sum((2*m)**i/factorial(i) for i in range(14))>6
    for e,U in [(6,F(1585,1000)),(8,F(76))]:
        c=prod(max(F(1),(F(4,3) if p<=31 else F(2))**e/p) for p in primes(2**e))
        assert c<U**e
    u=1+255*b/2
    pair=F(5,2)*(u**3+F(9,2)*u*u+F(27,2)*u+F(81,4))
    assert pair<1878000 and 1878000<2**21
    tri=F(380,6)*m*(F(13,80)+F(33,20)/(255*a))
    assert tri<10 and 10**4*4**4<3**4*2**15
    print('scaled tail upper e18',ceil(pair*T),ceil(tri*T),
          'ratio to 2^-60 <',F(1,16)+F(3,4))
    M=2**40
    H=F(508,5)
    assert H**6>=M
    for v in [31,51,97,241,503,1024,4001,9973]:
        for mode in range(2):
            if mode:
                grid=[(p**e,p) for p in primes(v) for e in range(1,10) if 51<p**e<=v]
                assert v<3**9
                mass=0
                for s,p in grid:
                    lo=isqrt(isqrt(s*10**30)) # only a starting upper bound
                    hi=lo+1;lo=1
                    while hi-lo>1:
                        t=(lo+hi)//2
                        if t**6<=s*10**30:lo=t
                        else:hi=t
                    assert lo**6<=s*10**30<(lo+1)**6
                    mass+=up_int(s**4*10**5*(4 if p<=31 else 1),lo*(3 if p<=31 else 1))
            else:
                grid=list(range(3,v+1,2))
                mass=sum(s**4 for s in grid)
            rate=F(5,6)*m*F(1585,1000)*H/(M*M*41*a)
            print('bridge',v,mode,len(grid),mass,*(ceil(rate*mass*k*T) for k in [1,256,4096,16384]))

if __name__=='__main__':
    norms=inputs()
    exceptions(norms)
    small(norms)
    prices()
    print('PASS')
