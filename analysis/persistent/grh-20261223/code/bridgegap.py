"""Here: python3 -I -B -S code/bridgegap.py | cmp - code/receipts/bridgegap.txt"""
from fractions import Fraction as F
from itertools import product
from math import ceil, gcd, lcm, prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fk,einbounds,logbounds
from bridgeshift import sample,z,inflate

def bits(t):
    a,b=t.as_integer_ratio()
    k=max(0,a.bit_length()-b.bit_length())
    k+=a>b<<k
    assert a<=b<<k and (not k or a>b<<(k-1))
    return k

def overhead(v):
    u=F(1)
    for p in fk.primes_upto(3**v):
        if p<3:continue
        w=F(4,3) if p<=31 else F(2)
        assert w==inflate(p)
        u*=max(F(1),max((b+w)**v/p**b for b in range(1,v+1)))
    return bits(u)

def certify():
    ls,us=logbounds(2)
    d=F(693147,1000000);h=F(693148,1000000)
    assert d<ls<us<h
    table={v:overhead(v)for v in range(1,7)}
    print('ceil lg A_v^v',*table.values())
    print('a b L v n ceilEulerBits H12 H20 H32')
    cuts=[0,8,16]+list(range(32,241,16))+[255]
    allmax=[0]*3
    for a,b in zip(cuts,cuts[1:]):
        L=2*(255-a)
        C,v=min((F(L+y,v),v)for v,y in table.items())
        base=2*(logbounds(h*b,20)[1]+F(3,10))+4
        cand=[]
        for n in range(4,86):
            beta=b*h/n
            if beta>=7:continue
            rest=F(16,5)*(F(1,n)+einbounds(beta,48)[1])
            loge=ceil((base+rest)*1000/d)
            bound=lambda k:L+ceil(n*(C+F(loge,1000)+k))
            cand.append((bound(40),n,loge,bound(24),bound(64)))
        H,n,e,J,K=min(cand)
        print(a,b,L,v,n,e,J,H,K)
        row='|'+'|'.join(map(str,(a,b,v,n,e,J,H,K)))+'|'
        assert Path('BRIDGEGAP.md').read_text().splitlines().count(row)==1
        allmax=[max(x,y)for x,y in zip(allmax,[J,H,K])]
    print('max',*allmax)
    assert allmax==[5824,6594,7799]
    prev=Path('code/receipts/netmiddle.txt').read_text().splitlines()[0]
    assert prev.split()[-1]=='54398815413940'
    cost=F(int(prev.split()[-1]),10**18)+F('.102')/(2**27)
    assert cost<F('.0000544')
    print('incl shift upper x1e18',ceil(cost*10**18))
    for b in range(-15,16):
        f=F(2)**b
        # Test the minimum exactly by the perfect square identity.
        a=F(1,4)
        for j in range(41):
            x=F(j,40)
            y=max(0,x-a)**2+f*a*a-f/(1+f)*x**2
            assert y>=0
            if x>=a:assert y==(x-(1+f)*a)**2/(1+f)

def local():
    cnt=0
    for p in (3,7,31,37,43,67,997):
        w=inflate(p)
        for i,l,t in product(range(9),range(9),range(12)):
            if l<i:continue
            a,b,r=p**i,p**l,p**t
            e=gcd(a,r);f=gcd(b,r);k=gcd(e,f)
            c=lambda n:inflate(n)/n
            x=c(r)*c(a)/(c(e)*c(f))*a/k
            if l==0:y=c(r)
            elif t==0:y=w if i else F(1)
            else:y=F(1,p**max(t-l,0))
            assert x==y
            cnt+=1
    print('local factors',cnt)

def pairs():
    cnt=0
    for q in (17,53,197):
        B=list(sample(q,41,8))
        for x,y,r in product(B,B,range(1,240,2)):
            a=x[4];b=y[4];h=gcd(a,b)
            e=gcd(a,r);f=gcd(b,r);k=gcd(h,r)
            assert z(x,e)*z(y,f)*k<=h*min(z(x,h),z(y,h))
            cnt+=1
    print('axis pairs',cnt)

if __name__=='__main__':
    local()
    certify()
    pairs()
    print('PASS')
