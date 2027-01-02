"""Here: python3 -I -B -S code/earlyweights.py >.work/earlyweights.txt"""
from fractions import Fraction as F
from functools import lru_cache
from math import lcm,isqrt
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from primeweights import Q,fetch,fk
Z=fetch()
B=range(1,32)
P=fk.primes_upto(200000)[1:]
def ceil_logint(n):
    assert n>=1
    return (n-1).bit_length()
@lru_cache(None)
def loss(j):
    l=ceil_logint(j);assert j==1<<l
    g=(1<<20)*(l+1)*j*(j+1)
    a=ceil_logint((g+2)//3)
    assert 3<<(a-1)<g<=3<<a
    return a
@lru_cache(None)
def mass(j):
    n=1
    for i,p in enumerate(P,1):
        n*=p
        if n>1<<j:
            assert n//p<=1<<j
            return i
    raise ValueError(j)
@lru_cache(None)
def direct(j,y,kind=0,z=0):
    # y restricts D. z=0 leaves C free.
    e,h=[(F(),0),(F(1,3),2),(F(),3)][kind]
    def choice(r,s):
        t=F(r,32)-e
        v=F(s,32)
        d=loss(j)+h+1+Z[y,r][1]+(18+Z[z,s][0] if z else 11)
        return (t-F(d,j))/(1+t-v),r,s
    return max(choice(r,s) for r in B if F(r,32)>e for s in (B if z else [0]))
@lru_cache(None)
def kummer(j,y):
    def choice(r):
        t=F(r,32)
        d=(2+t)*(1-t)*ceil_logint(y)/3
        return (2+t)/6-(loss(j)+mass(j)+15+Z[y,r][0]+d)/j,r
    return max(map(choice,B))
def hybrid(j,y):
    def choice(r):
        t=F(r,32)
        b=ceil_logint(y)
        m=mass(j//2+b)
        return F('.118')+F('.32')*t-(loss(j)+15+Z[y,r][1]+m+ceil_logint(j)+b*t)/j,r
    return max(map(choice,B))
def down(x):return max(0,int(10000*x[0]))
def test():
    assert 4*len(Z)<=1024 and 2*len(Z)**2<=1<<17
    for j in range(38,2000):
        L=j.bit_length()-1
        z=sum(F(1,r*(r+1)) for r in range(2,L+1))
        assert 3*z+F(1,2)+F(3,L+1)==2
    # Verify the common-divisor step, including at prime powers of C.
    for y in Q[:6]:
        for c in range(3,1601,2):
            a=c;d=[]
            for p in P:
                if p>y or p>a:break
                while a%p==0:a//=p;d.append(p)
            if a>1:continue
            j=6*(c.bit_length()-1)
            for r in (1,13,23,31):
                u=1
                for p in d:
                    if u**96*y**(32-r)>=(1<<(16*j)):break
                    u*=p
                assert 1<=u<=c and c%u==0
                assert u**96*y**(32-r)>=1<<(16*j) and u**96<=(1<<(16*j))*y**(64+r)
                assert u**(3*(64+r)*32)*y**((64+r)*(32-r))>=1<<(16*j*(64+r))
                assert y**((64+r)*(32-r))*(1<<(48*j*32))>=(1<<(16*j*(64+r)))*u**(3*(32-r)*32)
    print('normalization and crossing PASS')
def panels():
    from moments import divisors,fac
    from indexscale import I
    def bound(y,n):
        for p,v in fac(n).items():
            if p>y:n//=p**v
        return n
    populations=cases=0
    for j in (6,8,10,12,14):
        X=1<<j
        labels=[]
        for p in fk.inert_primes(X+1,2*X):
            M=p//2
            h,g=fk.periods(p);d=lcm(h,g)
            labels.append((M,M//d,d))
        populations+=len(labels)
        for y,z in ((7,97),(31,997),(97,7)):
            # Exponent 1/2 rounded out to a rational multiple of 2^-48.
            A=1<<48
            @lru_cache(None)
            def term(k,n):
                w=y if k else z
                b=bound(w,n)
                v=F(isqrt(A*A*b)+1,A*n*2**Z[w,16][k])
                return v*(I(n) if k else 1),b==n
            @lru_cache(None)
            def item(k,n):
                a,b=term(k,n)
                return a if b else F()
            s=[F() for _ in range(6)]
            for M,c,d in labels:
                q=max(fac(d));h=d
                while h%q==0:h//=q
                assert I(h)*(F(4,3) if q<=31 else 1)<=I(d)
                s[0]+=d*item(1,d)
                s[1]+=d*term(1,d)[0]/j**2
                s[4]+=M*item(0,c)*item(1,d)
                for u in divisors(c):
                    s[2]+=item(0,u)*F(min(u**3,isqrt(X)),16)
                    for w in divisors(M//u):
                        cases+=1
                        a=F(min(u**3*w,isqrt(X)),16)*item(1,w)
                        s[3]+=a/(j*u);s[5]+=a*item(0,u)
            assert max(s)<=X
    print('label sample, mixed terms',populations,cases,'PASS')
def report():
    print('down x1e4; nonpositive means unavailable. y',*Q)
    for j in (128,256,512,1024,2048,4096,16384,65536):
        print('J loss m',j,loss(j),mass(j))
        for k,name in enumerate(('Dzero','Dany','Dsmall')):
            print(name,*(down(direct(j,y,k)) for y in Q))
        print('CDzero',*(down(direct(j,y,0,y)) for y in Q))
        print('CDany',*(down(direct(j,y,1,y)) for y in Q))
        print('Czero',*(down(kummer(j,y)) for y in Q))
        print('hybrid',*(down(hybrid(j,y)) for y in Q))
    print('selected parameters: J y, Dzero Dany, CDzero CDany, Czero, hybrid')
    for j,y in ((128,97),(256,97),(512,97),(512,997),(1024,9973),(2048,997),(4096,97),(4096,99991),(16384,9973),(65536,97)):
        data=[direct(j,y),direct(j,y,1),direct(j,y,0,y),direct(j,y,1,y),kummer(j,y),hybrid(j,y)]
        print(j,y,*[(down(c),*c[1:]) for c in data])
if __name__=='__main__':test();panels();report()
