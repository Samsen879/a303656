"""Here: python3 -I -B -S code/spread.py | cmp - code/receipts/spread.txt"""
from pathlib import Path
from math import prod,ceil,gcd,lcm
from fractions import Fraction as F
from functools import lru_cache
from collections import Counter,defaultdict
from itertools import product
import sys,contextlib,io
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rays import fk,ds,fac,Tag,rays,phi,dot,invI
from center_tables import tables,sqrt_hi
from sift_mean import read

def chi1(p):
    return (p*invI(p)-1)/(p-1)

@lru_cache(None)
def chi(e):return prod(chi1(p) for p in fac(e))
@lru_cache(None)
def psi(e):return prod((p+1)*p**(k-1) for p,k in fac(e).items())
def h(e):return phi(e)*F(invI(e)**2,chi(e))
def rho(e):return F(prod(F((p-1)**2,(p+1)*(p-F(1,invI(p))))/invI(p) for p in fac(e)),e**2)

def random_modulus(d):
    out={1:F(1)}
    for p,k in fac(d).items():
        w=chi1(p)
        out={**{i:x*(1-w) for i,x in out.items()},**{i*p**k:x*w for i,x in out.items()}}
    return out

def check():
    supports=0
    for d in range(1,4097,2):
        freq=random_modulus(d)
        assert sum(freq.values())==1 and sum(x*w for x,w in freq.items())<=d*invI(d)
        for e in ds(d):
            assert sum(w for x,w in freq.items() if x%e==0)==chi(e)
            supports+=1
    for e in range(1,1000,2):
        assert rho(e)==h(e)/psi(e)/e**2/invI(e)**2
        assert rho(e)<=F(len(ds(e)),e*e)
    print('random full prime powers and divisor frequencies',supports,'PASS')
    c=Counter()
    for parity in fk.CLASSES:
        i,j=parity;groups=defaultdict(list)
        for p in fk.inert_primes(7,600):
            l,r=fk.periods(p);D=lcm(l,r);q=fk.top_prime(p)
            w=D
            while w%q==0:w//=q
            if w>30:continue
            X=[pow(3,2*a+i,p) for a in range(D)]
            Y=[pow(5,2*b+j,p) for b in range(D)]
            pts={z:[] for z in (0,1,(X[-1]+Y[0])%p)}
            for a,x in enumerate(X):
                for b,y in enumerate(Y):
                    z=(x+y)%p
                    if z in pts:pts[z].append((a,b))
            for z,L in pts.items():
                if not L:continue
                tag=Tag(p,parity,z,L)
                for e in ds(tag.r):assert psi(e)==len(rays(e))
                groups[q].append(tag)
                c['labels']+=1
        def energy(u,e):
            return sum(u.norm[e,a,b] for a,b in rays(e))
        for block in groups.values():
            for u,t in product(block,repeat=2):
                d=gcd(u.r,t.r)
                if d==1:continue
                if not u.z and not t.z:
                    raw=sum(u.inner(t,e,a,b) for e in ds(d)[1:] for a,b in rays(e))
                    bound=sum(h(e) for e in ds(d)[1:] if u.zero[e]==t.zero[e])
                    assert raw*invI(d)<=bound*u.D*t.D
                    c['zero pair']+=1
                elif u.z and t.z:
                    freq=random_modulus(d)
                    def power(u,m):
                        return (m*m*dot(u.grid[m],u.grid[m])-sum(u.grid[1].values())**2)
                    def dual(u):
                        V=max(F(power(u,m),m) for m in ds(d))
                        left=sum(chi(e)*energy(u,e) for e in ds(d)[1:])
                        middle=sum(w*power(u,m) for m,w in freq.items())
                        assert left==middle and middle<=V*d*invI(d)
                        return V
                    a,b=dual(u),dual(t)
                    z=sum(u.inner(t,e,x,y) for e in ds(d)[1:] for x,y in rays(e))
                    assert z*z<=d*d*a*b
                    c['nonzero pair']+=1
                elif not u.z:
                    for e in ds(d)[1:]:
                        a,b=u.zero[e]
                        z=u.inner(t,e,a,b)
                        assert (invI(d)*z)**2<=h(e)*chi(e)*u.D**2*t.norm[e,a,b]
                        c['mixed directions']+=1
            for e in {e for t in block for e in ds(t.r)[1:]}:
                m=Counter()
                for t in block:
                    if not t.z and t.r%e==0:
                        m[t.zero[e]]+=F(1,t.D)/invI(t.r)
                avg=sum(m.values(),F())/psi(e)
                assert sum((m[v]-avg)**2 for v in rays(e))==sum(w*w for w in m.values())-avg**2*psi(e)
                c['centered']+=1
    print('true labels and comparisons',sorted(c.items()),'PASS')

def mass():
    # dyadic e grouping, direct rational sums rounded upward to 10^-22
    n=16
    t=Counter()
    for e in range(11,1<<n,2):
        t[e.bit_length()]+=ceil(rho(e)*10**22)
    z=[F(t[b],10**22) for b in range(n+1)]
    # sum_{e<2^b} tau(e) <= 2^b (1+.347b) on odd integers
    for b in range(n+1,81):z.append(4*(1+F('.347')*b)/2**b)
    z[80]+=4*(1+F('.347')*82)/2**80
    return z

def main():
    check()
    with contextlib.redirect_stdout(io.StringIO()):
        a=tables();g=read()
    z=mass()
    print('mass e>=11 upper x1e12, direct and tail',
           ceil(sum(z[:17])*10**12),ceil(sum(z[17:])*10**12))
    for j in (37,38,40,42,45,50,55,60):
        w=g[j][0]
        zero=sum(rho(e)*g[j-e.bit_length()][e//2] for e in (3,5,7,9))
        zero+=sum(x*a[max(j-b,0)][0] for b,x in enumerate(z))
        print('j, G, orientation mean square up x1e15, combined norm up x1e12',
              j,ceil(w*10**15),ceil(zero*10**15),ceil(sqrt_hi(w+zero)*10**12))
        for K in (1,15,31,63,127,255,1023):
            ratio=2+F(1,2**j)
            b=F(1,2)+K*sqrt_hi(ratio/2**j)
            assert b<1
            s=sqrt_hi(b*K);t=sqrt_hi(sqrt_hi(ratio*K**3))
            B=a[j][1]*s*s+2*a[j][2]*s*t+a[j][3]*t*t
            f=[ceil(sqrt_hi(w+(sqrt_hi(zero+F(i,1000)**2)+sqrt_hi(B))**2)*10**12)
               for i in (0,10,20,50,100)]
            print('K, B x1e15, norm x1e12 for spread 0,10,20,50,100 /1000',K,ceil(B*10**15),*f)
            if j==38 and K==31:
                assert w<F('.000947') and zero<F('.001025') and f[2]<60000000000
    print('outward bounds PASS')
if __name__=='__main__':main()
