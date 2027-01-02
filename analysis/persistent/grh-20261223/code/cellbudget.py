"""Here: python3 -I -B -S code/cellbudget.py 16 64 | cmp - code/receipts/cellprice_16_64.txt"""
from fractions import Fraction as F
from math import ceil,isqrt
from pathlib import Path
from functools import lru_cache
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from sharedpart import up,fk
R=Path('code/receipts')
H=96
S=1<<80
def read(last,b):
    h,*a,t=(R/f'cellbudget_{last}_{b}.txt').read_text().splitlines()
    assert h==f'common {last} {b} {H} 80' and len(a)==last-1 and t.startswith('tail ')
    z={};w=list(map(int,t.split()[1:]))
    ps=fk.primes_upto((1<<last)-1)[1:]
    for j,s in enumerate(a,1):
        key,y,r,*c=s.split()
        assert key=='q' and int(y)==j and int(r)==sum(1<<j<=p<2<<j for p in ps)
        z[j]=list(map(int,c))
    assert all(len(row)==H+1 and min(row)>=0 and max(row)<1<<116 for row in [w,*z.values()])
    return z,w
def step(w,a,s,y):
    z=[0]*(H+1)
    for i,v in enumerate(w):
        t=min(H,i+a)
        z[t]+=up(v*s+(z[i] if i!=H else 0)*y,S)
    z[H]=up(z[H]*S,S-y)
    return [u+v for u,v in zip(w,z)]
def full(l,b):
    z,w=read(l,b)
    assert l>=16
    for j in range(l,255):
        h=1<<(j//4)
        s=up(2*S*(100*h+162),j*100*h)
        y=up(s+up(S,1<<j),2)
        assert 0<y<=s<S
        w=step(w,j+1,s,y)
        z[j]=[up(v*(722*h+1530),j*1000*h*(1<<j)) for v in w]
    return z
@lru_cache(None)
def inv2(d,r):
    assert d>=0 and 1<=r<=32
    if not d:return S
    t=S**r
    a=0;b=S
    while b>a+1:
        m=(a+b)//2
        if (m**r<<d)>=t:b=m
        else:a=m
    assert (a**r<<d)<t<=(b**r<<d)
    return b

def cap(j,i,d=6):
    """Return both pieces in the form (a/b)*2^(-e/8)."""
    assert 1<=j<255 and i>=0 and d>=4
    return (j+1,d,max(0,64-3*j-i)),(73,72,6*max(0,38-j-i))
def lower(t):
    a,b,e=t
    x=(a<<64)**8;y=b**8<<e
    u=isqrt(isqrt(isqrt(x//y)))
    assert u**8*y<=x<(u+1)**8*y
    return u
def upper2(t):
    a,b,e=t
    return F(a*a*inv2(e,4),b*b*S)
def price(z,d=6):
    q=[];basic=[]
    for j,v in z.items():
        value=base=F()
        for i,w in enumerate(v):
            a,b=cap(j,i,d);x,y=upper2(a),min(1,upper2(b))
            l=max(lower(a),min(1<<64,lower(b)))
            assert l*l<=max(x,y)*(1<<128)
            assert x**4*(1<<a[2])>=F(a[0],a[1])**8
            assert y==1 or y**4*(1<<b[2])>=F(b[0],b[1])**8
            base+=w*x;value+=w*max(x,y)
        q.append(value/S);basic.append(base/S)
    assert list(z)==list(range(1,255))
    return q,basic
def grid():
    for j in range(1,10):
        for i in range(42):
            a,b=cap(j,i)
            y=max(lower(a),min(1<<64,lower(b)))
            print(j,i,y>>64,y%2**64)
def show(l,b):
    print('bounds',l,b,'unit 1e-15, j lo hi inclusive, total and first branch')
    z=full(l,b)
    q,v=price(z,6)
    M=10**15
    for a,h in ((1,4),(5,6),(7,9),(10,11),(12,13),(14,15),(16,19),(20,31),(32,63),(64,254),(1,254)):
        print(a,h,ceil(M*sum(q[a-1:h])),ceil(M*sum(v[a-1:h])))
    if b==64:
        Q=F(2711200935855,M);rem=F(5888,10**6)
        w=sum(read(l,b)[1]);assert w<30*S
        tail=F(30*256**2,255*(1<<255))*F(6,5)**240/F(3,10)
        assert tail<F(1,10**45) and sum(q)+tail<Q
        assert sum(q)<=Q and Q+rem<=F(86,10**4)
        fail=F(3176615,10**15)/(rem-F(4552321,10**9))**2+F(1,1<<145)
        print('tail x1e45',ceil(tail*10**45),'all-window check',int((Q+F(618,100000))*10**15),943**2*10**7)
        assert Q+F(618,100000)<F(943,10000)**2
        print('A, residual, summed',ceil(Q*M),int(rem*M),ceil((Q+rem)*M))
        print('model failure x1e12',ceil(fail*10**12))
if __name__=='__main__':
    if sys.argv[1]=='grid':grid()
    else:show(*map(int,sys.argv[1:]))
