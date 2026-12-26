"""Here: python3 -I -B -S code/residue.py"""
from fractions import Fraction as F
from pathlib import Path
from collections import Counter,defaultdict
from functools import lru_cache
from math import gcd,lcm,prod
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rays import price,invI,fac,ds,mu,fk
from centering import shapes
# Rational surrogates here test the finite decomposition, not the GRH counts.
@lru_cache(None)
def tag(D):
    q=max(fac(D))
    r=D//q**fac(D)[q]
    return q,r
def kap(q):return F(4,3) if q<=31 else F(1)
def S(t,D):
    q,r=tag(D)
    return sum((t.get((q,e),F()) for e in ds(r)),F())
def d(D):
    q,r=tag(D)
    return kap(q)/D/invI(r)
def T(a):
    z=Counter()
    for D,v in a.items():
        q,r=tag(D)
        for e in ds(r):z[q,e]+=v/D/invI(r)
    return z
def ip(t,b):
    return sum(kap(q)*v*b[q,e] for (q,e),v in t.items())
def rng(t):
    z=sum(kap(q)*v*v/price(e) for (q,e),v in t.items())
    assert all(0<=v<=5 for v in t.values()) and z<=1
    return z
def trial(p,h,g,c):
    D=lcm(h,g);u,v=c
    zero=pow(3**u*5**v,D,p)==p-1
    counts=[0]*p
    x=[3**u*pow(9,i,p)%p for i in range(h)]
    y=[5**v*pow(25,j,p)%p for j in range(g)]
    for a in x:
        for b in y:counts[(a+b)%p]+=1
    assert counts[0]==zero*gcd(h,g)
    assert len(fk.fibre(p,c,0))==counts[0]
    b=F(max(counts[1:]),gcd(h,g));gamma=F(D,max(h,g))
    assert b<=gamma
    # Toy masks. Nonzero uses exact largest full mass and the single-row bound.
    allowed=[(F(1),F(1))] if zero and D%11 else []
    if p%5!=4:allowed.append((b,gamma))
    return zero,allowed
def main():
    T1={(3,1):F(1,6),(5,3):F(1,4),(7,45):F(2),(5,9):F(1,3),
        (7,1):F(1,7),(7,3):F(1,3),(11,35):F(1,2),(13,5):F(1,5)}
    T2={(5,3**5):F(5),(7,15):F(1),(13,7):F(1,2),(17,1):F(1,4),
        (19,1):F(1,5),(23,1):F(1,5),(37,3):F(1,4)}
    tvec=[T1,T2,{(5,81):F(5)},{(7,9):F(3,2)}]
    print('unit bounds',*(str(rng(t)) for t in tvec))
    atoms=defaultdict(Counter);P=Counter();R=Counter();base=Counter()
    real=[];events=Counter();masked=Counter()
    hidden=Counter()
    for M in range(17,1024,2):
        N=2*M+1
        l=F((N**1024).bit_length()-1,1024)
        # Approximate log2(N) to 10 bits after the point; never use this
        # as a bound in the proof. We only check exact linear identities.
        w={j:1-abs(l-j) for j in range(6,11) if abs(l-j)<1}
        valid=64<N<1024
        if valid:assert sum(w.values())==1
        L=F(33,25)*prod(F(p-1,p-2) for p in fac(M))
        for D in ds(M):
            C=M//D
            native=C<=3 and D>1 and D<101 and max(fac(D))<=7
            for i,a,v in shapes(D):
                h=D//i;g=D//a
                sigma=(gcd(M,3),gcd(M//h,3),gcd(M//g,3))
                z=L*v/M**2
                for j,u in w.items():
                    key=(j,sigma)
                    P[key]+=u*z
                    if valid and D>1:
                        gamma=F(D,max(h,g))
                        if native:hidden[D]+=u*z*gamma/l
                        else:atoms[key][D]+=u*z*gamma/l
                events['shapes']+=1
        if not fk.is_prime(N):continue
        h,g=fk.periods(N);D=lcm(h,g)
        sigma=(gcd(M,3),gcd(M//h,3),gcd(M//g,3))
        for j,u in w.items():R[j,sigma]+=l*u
        if not valid:continue
        events['primes']+=1
        if M//D<=3 and D<101 and max(fac(D))<=7:
            masked[D]+=F(D,max(h,g))
            events['panel']+=1
            continue
        for c in fk.CLASSES:
            active,allowed=trial(N,h,g,c)
            events['active']+=active
            base[D]=F(1+(D%13),250)
            if not allowed:
                events['empty']+=1
                continue
            b,gamma=map(max,zip(*allowed))
            real.append((c,D,b,gamma,allowed,N))
    assert all(P[k]>0 for k in atoms)
    H=Counter()
    for key,rows in atoms.items():
        for D,v in rows.items():H[D]+=R[key]*v/P[key]
    # Signed upper support, class identity, and common set of factors.
    for t in tvec:
        v=sum(R[key]*sum(d(D)*S(t,D)*b for D,b in rows.items())/P[key] for key,rows in atoms.items())
        assert v==ip(t,T(H))
        assert sum(S(t,D)*d(D)*b for D,b in base.items())==ip(t,T(base))
        a=T(masked);href=T(hidden)
        assert ip(t,a)-ip(t,href)<=ip(t,a-href)
        for c in fk.CLASSES:
            A=Counter();charge=F();cap=F()
            for cc,D,b,gamma,allowed,p in real:
                if cc!=c:continue
                s=S(t,D)
                w=min(5*b,gamma*s)
                assert w>=max(min(5*x,y*s) for x,y in allowed)
                events['positive']+=w>0
                events['clipped']+=5*b<gamma*s
                cap+=d(D)*w
                # Two arbitrary terms in the convex combination in (186).
                lam=F(p%11,10)
                A[D]+=lam*gamma;charge+=5*(1-lam)*d(D)*b
            u=T(A)-T(H+base)
            residual=cap-v-ip(t,T(base))
            assert residual<=charge+ip(t,u)
            assert ip(t,u)**2<=sum(kap(q)*price(e)*x*x for (q,e),x in u.items())*rng(t)
            events['identities']+=1
    print('classes',len(P),'nonempty',len(atoms),dict(events))
    assert events['clipped']>0 and events['active']>0 and events['empty']>0
if __name__=='__main__':main()
