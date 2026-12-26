"""Run here: python3 -I -B -S code/uniform.py"""
from collections import Counter
from fractions import Fraction as F
from math import gcd, isqrt, lcm
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fk,divisors

# Search c on a 10^-7 grid, certify all real T on [z/G,(z+1)/G].
G=1000
S=10**7
def choose(z):
    # Start close to the asymptotic I.
    i0=47*z//(100*G)
    for delta in range(z//G+2):
        for I in (i0+delta,i0-delta):
            if not 1<=I<=z//G:continue
            # Largest m for degree/independence (binary search integer c).
            low=0
            high=208*S//100+1
            while high>low+1:
                a=(low+high)//2
                diff=z*S-I*a*G
                if (diff>=0 and diff**2*z>=I*I*G**3*S**2 and
                    a*z*z+S*G*G*(I-1)<=208*S//100*z*z):low=a
                else:high=a
            # Require m^2+(2I-1)m < I*(low/S)^2*(z/G).
            U=(I*low*low*z-1)//(S*S*G)
            m=(isqrt((2*I-1)**2+4*U)-(2*I-1))//2
            if m<1:continue
            a=isqrt((2*m*I+m*(m-1))*S**2*G//(I*z))+1
            if a*(z+1)**2+S*G**2*(I-1)<=m*S*G*(G+208*z//100):
                return I,m,a
    raise AssertionError(z)

def cover():
    c=F("2.08")
    assert c**3<9 and c**2>=F(4326,1000)
    assert F('.46')*(2-F('.97'))>F('.97')**2/2
    assert F('.47')*F('2.1')<1 and 2+F('.47')/100<c
    assert F('.97')*c-2==F('.0176')
    assert F('.0176')*100-F('1.58')>F(1,100)
    intervals=0
    for z in range(4326,100*G):
        I,m,a=choose(z)
        assert 0<I*G<=z and 0<m*G*G<=2*z*z
        assert I*a*a*z>(2*m*I+m*(m-1))*G*S*S
        assert z*S>I*a*G and (z*S-I*a*G)**2*z>=I*I*G**3*S**2
        assert 100*(a*z*z+S*G*G*(I-1))<=208*S*z*z
        assert 100*(a*(z+1)**2+S*G**2*(I-1))<=m*S*G*(100*G+208*z)
        intervals+=1
    print('covering intervals',intervals)
    b=F('.854');y=F('.9242');j=F('.245')
    assert (b-F(1,2))**2>(2+F(1,300001))/16
    assert (b-F(1,2000))**3>c**3/16 and b<y*y
    assert 4+4*j/3<F('4.327') and j+1/j<F('4.327')
    assert max(F('4.327')*y/4,b+F(1,16),F('.327')*y/4+8*b/9)<1
    print('constants verified')

def cosets():
    counts=Counter()
    def check(p,a,b):
        assert a>=b and (p-1)%a==(p-1)%b==0
        hits=Counter((pow(x,a,p),pow(1-x,b,p)) for x in range(2,p))
        L=a*b
        E=Q=0
        counts["cases"]+=1
        for s,m in enumerate(sorted(hits.values(),reverse=True),1):
            E+=m;Q+=m*m
            assert (25*(E-s))**3<=52**3*L*s*s or p*(E-s)<=4*L*s
            assert (3*Q-4*E)**2<=144*L*E or p*(3*Q-4*E)<=16*L*E or 3*Q<=4*E
            counts["prefix"]+=1
            if (p**3*25**3>52**3*s*L*L and L*25**6>s*52**6 and
                b**3*s*25**3>52**3*L):
                counts["polynomial"]+=1
    for p in range(3,301,2):
        if not fk.is_prime(p):continue
        for a in divisors(p-1):
            for b in divisors(p-1):
                if a>=b:check(p,a,b)
    for p,a,b in ((65537,8192,4096),(196831,7290,3645),(65537,256,256)):
        check(p,a,b)
    assert counts["polynomial"]>0
    print("cosets",sorted(counts.items()))

def projection():
    out=Counter()
    def check(p,i,j,large):
        h,g=fk.periods(p);n=gcd(h,g);D=lcm(h,g);k=D//n;C=(p//2)//D
        q=fk.top_prime(p);r=D
        while r%q==0:r//=q
        pts={}
        if large:
            assert D>300001 and 16*k*k<=D
            out["large"]+=1
            if C>1:out["large-C>1"]+=1
            xs={};a=3**i
            for u in range(h):
                xs[a]=u
                a=a*9%p
            assert len(xs)==h
            ys=5**j
            for v in range(g):
                if (1-ys)%p in xs:pts.setdefault(1,[]).append((xs[(1-ys)%p],v))
                ys=ys*25%p
            assert pts
        else:
            for u in range(h):
                for v in range(g):
                    z=(pow(3,2*u+i,p)+pow(5,2*v+j,p))%p
                    if z:pts.setdefault(z,[]).append((u,v))
        for z,hits in pts.items():
            E=len(hits);b=F(E,n);sq=F(k*k,D)
            if large:assert b<F('.854')
            for d in divisors(r):
                v=gcd(n,d);l=gcd(h,d);t=gcd(g,d)
                W=F(v*sum(h1**2 for h1 in Counter((a%l,c%t) for a,c in hits).values()),n*n)
                assert W<=b*v/n+F(k,d)
                L=W-4*b*v/(3*n)
                assert L<=8*b/(3*C*d) or L*L<=16*sq*b*v/d
                if W>max(b*b,b+sq):
                    assert W**2<=F('4.327')**2*sq*b or W<=8*b/(9*C) or (
                        W-8*b/(9*C))**2<=F('.327')**2*sq*b
                if large:assert W<1
                out["projections"]+=1
    for p in fk.inert_primes(11,140):
        for i,j in fk.CLASSES:check(p,i,j,False)
    for p in (600071,601267,601591,602831,605347,607063,607619,608371,1801363,1806247,1807387):
        assert fk.is_prime(p) and p%4==3
        check(p,1,0,True)
    print("projection",sorted(out.items()))

if __name__=='__main__':cover();cosets();projection()
