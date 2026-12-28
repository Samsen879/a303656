"""Here: python3 -I -B -S code/zerocells.py"""
from collections import Counter,defaultdict
from functools import lru_cache
from fractions import Fraction as F
from math import gcd,lcm,prod,ceil
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fk,fac,divisors
from lowkernel import inflation

def exact():
    L=262;j=1<<L;b=L-9-L.bit_length()
    X=F(1,2**100);w=F(1,2**110) # also covers SMALLQUOTIENT (1049)
    assert b==244 and (L+1)*2**b*512<=j
    H=F(517,200)
    assert 6**200<2**517 and 4**200<3**(517-200)
    assert F(200*(L+1)+11,j)+F(5,2**131)<X/2
    u=(F(1,4)+F(1,512))/b
    assert u+3*X<F('.001033') and H*u+4*X<F('.002670')
    assert (1+H)*u+3*X<F('.003702')
    assert F('.248947')-F('.001033')>F('.001053')+F(2,j)
    # All endpoints in the affine relaxation allowing C/ell >= 1.
    for c in [F('.248947'),F('.25')+w]:
        for alpha in [F(0),F('.001053')]:
            mu=(F(1,2)-c+alpha+F(1,512))/b
            assert F('.5')-2*c+alpha-mu-X>-F('.001033')
            assert 3*c-F('.5')-alpha+mu+2*X<F('.251033')
            assert F('1.5')-3*c+alpha-H*mu-X>F('.747330')
            assert F('.5')+c-alpha+mu+X<F('.751033')
            assert 4*c-1-2*alpha+(1+H)*mu+2*X<F('.003702')
            assert 3*c-F('.5')-alpha+H*mu+2*X<F('.252670')
            assert 1-3*c+alpha-H*mu-2*X>F('.247330')
    print('losses x1e12 up',*(ceil(t*u*10**12) for t in (1,H,1+H)))
    print('integer moment dimension',b,'local margin bits',(2**517-6**200).bit_length())
    for r in range(1,30000,2):
        z=prod(F(1)+sum((F(d)/inflation(d)-F(d//l)/inflation(d//l))/d
                        for d in divisors(l**e) if d>1) for l,e in fac(r).items())
        assert (inflation(r)**2*z)**200<=len(divisors(r))**517
    print('local weights PASS',15000)

@lru_cache(maxsize=None)
def direction(p,e):
    h,g=fk.periods(p)
    D=lcm(h,g)
    assert not D%e
    a=pow(9,D//e,p);b=pow(25,D//e,p)
    U=[pow(a,w,p) for w in range(e)]
    V=[pow(b,w,p) for w in range(e)]
    theta=frozenset((i,k) for i,x in enumerate(U) for k,y in enumerate(V) if x==y)
    assert len(theta)==e
    i,k=next((i,k) for i,k in theta if gcd(i,k,e)==1)
    assert theta=={(i*y%e,k*y%e) for y in range(e)}
    return theta
def projections(limit=500000):
    stats=Counter()
    buckets=defaultdict(list)
    for p in fk.inert_primes(7,limit):
        h,g=fk.periods(p)
        D=lcm(h,g)
        M=(p-1)//2;C=M//D
        if C==1:continue
        stats['labels']+=1
        q=fk.top_prime(p);Q=q**fac(D)[q]
        r=D//Q
        for d in divisors(r):
            if d>31:break
            T=direction(p,d)
            i,k=min((i,k) for i,k in T if gcd(i,k,d)==1)
            assert pow(9,i*(p-1)//d,p)==pow(25,k*(p-1)//d,p)
            stats['directions']+=1
            for t in divisors(C):
                if t>27:break
                assert M%(t*Q*d)==0
                assert pow(9,i*(p-1)//(t*d),p)==pow(25,k*(p-1)//(t*d),p)
                assert pow(9,(p-1)//t,p)==pow(25,(p-1)//t,p)==1
                stats['mixed']+=1
                stats['not coprime']+=gcd(t,Q*d)>1
                if t*d<=73 and t>1:
                    # Count all residues of the subgroup and check the splitting powers.
                    W={(d*a+i*s)%(t*d)+(t*d)*((d*b-k*s)%(t*d))
                       for s in range(d) for a in range(t) for b in range(t)}
                    assert len(W)==t*t*d
                    assert all(pow(9,(x%(t*d))*(p-1)//(t*d),p)*
                        pow(25,(x//(t*d))*(p-1)//(t*d),p)%p==1 for x in W)
                    stats['subgroups']+=1
                    stats['residues']+=len(W)
            buckets[q,d,T].append(p)
            for v in divisors(D//d):
                e=d*v
                if e>51:break
                W=direction(p,e)
                assert {(x%d,y%d) for x,y in W}==T
                if Q%v==0:
                    V=direction(p,v)
                    assert {(x%d,y%d,x%v,y%v) for x,y in W}=={a+b for a in T for b in V}
                    stats['top']+=1
                stats['lifts']+=1
                stats['repeated low prime']+=gcd(v,d)>1
    print('sample',limit,sorted(stats.items()))
    print('shared nontrivial cells',sum(d>1 and len(v)>1 for (q,d,T),v in buckets.items()))
    assert stats['not coprime'] and stats['repeated low prime']
if __name__=='__main__':
    exact()
    projections()
