"""Here: python3 -I -B -S code/charged.py 288 40 6
Directed integer prices of zero targets in a set of C intervals with a common top bound.
"""
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
from math import prod,ceil,isqrt
from hashlib import sha256
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from edgeweight import S,top,tables,last,fk
from transferbit import V0,V1
from capacity import pow2_hi
G=120
out=10**28
def constants():
    # Whole sum of g(d)*d/phi(d), large-prime part and inclusion-exclusion error.
    alpha=prod(1-(1-F(p,3*(p-1)))/p for p in fk.primes_upto(31)[1:])
    assert alpha*F(31,30)/2+F(5,3)**10*F('1.36')*(1+18*V1)/2**37<F('.269')
    assert F('3.11')*F('.269')<F('.837')
    assert 36*V0>=4
    print('charged constants PASS')
class Edge:
    def __init__(self,both=False):
        self.T=tables()
        self.both=both
    @lru_cache(180000)
    def coef(self,h,t,u,K):
        # Paired results when 3|C and 3 does not divide C. Both scaled by S.
        assert u>=36 and 0<=t<=u and K>=1 and h>46
        z=min((u-t)*693148+7000000,u*693148+(4200000 if 693147*u>=32000000 else 7000000))
        x=top(242*z*S,10**9)
        w=top(x,6)
        if h<=512:
            T=self.T[h][0]
            x=min(x,T[min(t,last)])
            w=min(w,top(T[min(max(0,t-2),last)],6))
        e=top((848 if self.both else 837)*S,1000*K)
        # For narrow smooth tails the positive weighted sum of the suffix is cheaper.
        if h<=512 and e>3*x//K:
            v=x
            for d in range(t,u):
                v=top(v+T[min(d,last)],2)
            e=min(e,top((315 if self.both else 311)*v,100*K))
        p=top(19*x,20)+e
        if K>=60:p=min(p,x)
        r=min(p,top(19*(x+w),40)+e)
        return p,r

    def one(self,H0,H1,u,B,K):
        # Endpoints H0,H1 are multiples of 1/G bit, stored as numerators.
        assert 36<=u and H0>2*u*G and H1>=H0 and K>=1
        assert B==0 or 18<=B<=64
        h=B*8 if B else u*8
        get=self.coef
        x,y=get(h,0,u,K)
        k=max(0,u-B) if B else 0
        p,r=get(h,k,u,K)
        den=H0-(1+2*k+20)*G
        if B and k>=14 and den>0:
            # (1214) truncated powers and excess of small factors.
            d=top(109*self.T[h][0][0]*G*K*B+600*S*H1,100*K*B)
            x=min(x,p+top((u+20)*p*G+d,den))
            y=min(y,r+top((u+20)*r*G+d,den))
        x=2*x+2*p
        y=2*y+2*r
        i=2
        while True:
            b=top(8*(H1-2*u*G),G*(i-1))
            if b<=46:break
            b=min(h,b)
            p,r=get(b,max(0,u-top(b,8)),u,K)
            x+=p<<i
            y+=r<<i
            i+=1
        return x,y

    def bounds(self,j,l,h,B):
        H0=G*j-h
        H1=G*j-l
        e=exp2(j)-3*h
        k,r=divmod(e,G)
        s3=3**200*S
        s1=s3
        for d in (0,1,2,3,4,6,8):
            if k-d<36:break
            z=divisor(r,d)
            x,y=self.one(H0,H1,k-d,B,z)
            s3=min(s3,x);s1=min(s1,y)
        assert s1<=s3<3**200*S
        return s3,s1

@lru_cache(None)
def exp2(j):
    # floor on the G-grid of j/2-log2(V1*j).
    a=(693148*j)**G
    b=1000000**G
    z=(top(a,b)-1).bit_length()
    assert b*(1<<(z-1))<a<=b*(1<<z)
    return j*G//2-z
@lru_cache(None)
def divisor(r,d):
    return floorroot((1<<(d*G+r)),G)
def floorroot(val,m):
    lo=0
    hi=1<<top(val.bit_length(),m)
    while hi-lo>1:
        a=(hi+lo)//2
        if a**m>val:hi=a
        else:lo=a
    return lo

# Totient mass per strip. Exact low entries with positive ceilings.
cut=17
@lru_cache(1)
def prefix():
    n=1<<cut
    p=list(range(n+1))
    for r in range(3,n,2):
        if p[r]==r:
            for k in range(r,n+1,2*r):p[k]-=p[k]//r
    a=[0];b=[0]
    for c in range(1,n+1):
        d=top(S,c*p[c]) if c%2 else 0
        a.append(a[-1]+d);b.append(b[-1]+(0 if c%3 else d))
    return a,b
@lru_cache(10000)
def inv(t):
    return top(S<<G,1<<G) if t==0 else powinv(t)
def powinv(t):
    w,r=divmod(-t,G)
    return ceil(pow2_hi(r,G)*S/(1<<(-w)))
@lru_cache(10000)
def endpoint(t):
    return floorroot(1<<t,G)
@lru_cache(50000)
def mass(l,h):
    assert 0<l<h
    if h<=cut*G:
        a,b=prefix()
        m,n=endpoint(l),endpoint(h)
        return a[n]-a[m],b[n]-b[m]
    if l<cut*G:
        a,b=mass(l,cut*G)
        c,d=mass(cut*G,h)
        return a+c,b+d
    # inv(h) uses two upper roundings, remove both before subtracting.
    x=inv(l)
    d=x-max(0,inv(h)-(S>>80)-1)
    rem=top(x*x*1296*(2*G*10**6+h*693148),2*G*10**9*S)
    return top(648*d,1000)+rem,top(1944*d,7000)+rem
def cell(T,j,l,h,B):
    a,b=mass(l,h)
    if not a:return 0
    p,r=T.bounds(j,l,h,B)
    v=top((a*r+b*(p-r))*1845500*out,j*693147*S*S)
    if T.both and j<288:
        assert 2*r>=p
        return v+top(v*515*inv(l),1000*S)
    return v
def run(J,m,y,both=False,*,source=None):
    assert (224<=J<288 if both else 288<=J<=352) and G%m==0
    T=Edge(both) if source is None else source
    get=(lambda j,l,h,b:cell(T,j,l,h,b)) if source is None else T.row
    print('parameters',J,m,y,'grid',G,'scale',out)
    # k/4 is the left endpoint at j=J. Tail k>=56 gets no top restriction.
    bands=(18,22,24,26,28,30,32,34,36,38,40,42,44,46,48,50,52,54,56,58,60,62,64,0)
    print('bands',*bands)
    q=[]
    for k in range(4*y,56):
        a=[0]*len(bands)
        for j in range(J,768):
            l=k*G//4+(j-J)*(G//m)
            h=l+G//4
            for i,b in enumerate(bands):
                a[i]+=get(j,l,h,b)
        q.append(a)
        print('row',k,*a,flush=True)
    tail=0
    for j in range(J,768):
        t=14*G+(j-J)*(G//m)
        stop=j*(G//6)-(1815 if both else 1920)
        assert t<stop
        inc=G//2
        z=0
        while t<stop:
            h=min(stop,t+inc)
            z+=get(j,t,h,0)
            t=h
        tail+=z
        if (j-J)%32==0:print('tail j',j,z)
    print('tail total',tail,'sha256',sha256(repr(q).encode()).hexdigest())
if __name__=='__main__':
    constants()
    run(*map(int,sys.argv[1:]))
