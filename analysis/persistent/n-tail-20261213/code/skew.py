#!/usr/bin/env python3
"""Here: python3 -I -B code/skew.py"""
from collections import Counter,defaultdict
from fractions import Fraction as F
from math import gcd,isqrt,lcm,prod,log,ceil
from itertools import product
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import Cell,fk,fac,divisors,subset_products
from rank_angles import dirs

def norm(v):return max(map(abs,v))
def det(v,w):return v[0]*w[1]-v[1]*w[0]
def dot(v,w):return v[0]*w[0]+v[1]*w[1]
def basis(u,v,d):
    # Kernel of u*a + v*b modulo d.
    e=gcd(v,d);t=d//e
    a=(e,(-u*pow(v//e,-1,t))%t)
    b=(0,t)
    while True:
        if dot(a,a)>dot(b,b):a,b=b,a
        if 2*abs(dot(a,b))<=dot(a,a):break
        m=(2*dot(a,b)+dot(a,a))//(2*dot(a,a))
        b=b[0]-m*a[0],b[1]-m*a[1]
    assert abs(det(a,b))==d and all(dot((u,v),w)%d==0 for w in (a,b))
    if norm(a)>norm(b):a,b=b,a
    assert d<=2*norm(a)*norm(b)<=4*d
    return a,b

def descend(u,v,d):
    return next((a,b) for a,b in directions[d] if (a*v-b*u)%d==0)

directions={}
def images(limit):
    pairs=0;extended=0;allp=0
    grouped=defaultdict(dict)
    for D in range(1,limit+1,2):
        directions[D]=dirs(D)
        for d in divisors(D):
            e=D//d
            seen=set();cnt=Counter()
            for u,v in directions[D]:
                t=descend(u,v,d)
                a,b=basis(*t,d)
                x,y=dot((u,v),a),dot((u,v),b)
                assert gcd(x,y,D)==d
                new=descend(x//d,y//d,e)
                assert (t,new) not in seen
                seen.add((t,new));cnt[t]+=1;pairs+=1
            assert len(cnt)==len(directions[d]) and len(set(cnt.values()))==1
            assert len(seen)==len(directions[D])
            assert all(z*len(directions[d])==len(directions[D]) for z in cnt.values())
    for p in fk.inert_primes(7,60000):
        x=Cell(*fk.periods(p))
        D=x.D
        if D>limit:continue
        allp+=1
        u,v=next((a,b) for a,b in directions[D] if pow(9,b,p)==pow(25,a,p))
        for d in divisors(D):
            t=descend(u,v,d)
            a,b=basis(*t,d)
            e=D//d
            H=dot((u,v),a)//d
            G=dot((u,v),b)//d
            l=descend(H,G,e)
            X=pow(9,a[0],p)*pow(25,a[1],p)%p
            Y=pow(9,b[0],p)*pow(25,b[1],p)%p
            assert pow(X,l[1],p)==pow(Y,l[0],p)
            assert lcm(fk.order(X,p),fk.order(Y,p))==e
            grouped[t,d,e].setdefault(l,[]).append(p)
            extended+=1
    blocks=0
    for (t,d,e),z in grouped.items():
        a,b=basis(*t,d)
        for primes in z.values():
            for w in (a,b):
                r=F(9)**w[0]*F(25)**w[1]
                assert (r.numerator**e-r.denominator**e)%prod(primes)==0
        assert sum(log(prod(zs),3)**2 for zs in z.values())<5000*d*e
        if len(z)>1:blocks+=1
    print('formal',pairs,'actual',allp,'images',extended,'groups',len(grouped),'multiple',blocks)

def settings():
    count=0
    for N,E in product((1,3,253,10**9,2**160-1),(1,2,20,10**6)):
        l=(16*N-1).bit_length()
        d=(1<<20)*N*E*E*l*l
        for r in (1,isqrt(d),isqrt(d//max(1,N)),isqrt(d//2)+1):
            s=max(r,(d+r-1)//r)
            if r*s>2*d:continue
            if s>=r*N:
                assert 25*r*r*N<=50*d
                continue
            A=isqrt(64*N*s//r);B=isqrt(64*N*r//s)
            V=(A+1)*(B+1)
            assert 64*N<V<=81*N and A<=8*N and A>=B>=8
            assert 2*s>144*A*E*l
            assert (10*E*l)**2<N*r*s
            assert (10*(r*A+s*B)+A+2*B+10*E*l)**2<16*N*5000*d
            count+=1
    assert 2**20>2*576**2 and 185**2*2<16*5000
    print('directional thresholds',count)

def reduction():
    trials=0
    for e in range(1,106,2):
        assert len(dirs(e))==sum(e//t for t,m in subset_products(e))
        for d in [1,3,15,5**12,2**64+1]:
            s=prod(F(p+1,p) for p in fac(e) if d%p)
            assert (e*s).denominator==1
        z=sum(t*len(dirs(t)) for t in range(1,e+1,2))
        assert z<=2*e**3
        trials+=1
    print('index sums',trials)

def examples():
    for p,d,u,short in ((720004399,120000733,40516690,True),(720010987,120001831,99328358,False)):
        assert fac(p)=={p:1} and fac(d)=={d:1}
        assert fk.periods(p)==(3*d,3*d) and pow(9,3*u,p)==pow(25,3,p)
        v,w=basis(1,u,d)
        r,s=map(norm,(v,w))
        assert (s>=3*r)==short and d>=2**20*3*6**2
        q=[]
        for a,b in v,w:
            T=F(9)**a*F(25)**b
            q.append(T)
            assert (T.numerator**3-T.denominator**3)%p==0
            assert 2**(2*norm((a,b)))<=max(T.numerator,T.denominator)<=3**(5*norm((a,b)))
        A=isqrt(192*s//r);B=isqrt(192*r//s)
        if not short:
            assert A>=12 and 2*s>144*A*6
            C=(q[0].numerator**3-q[0].denominator**3)**4
            assert C and C%p**4==0
        print(p,v,w,A,B,short)

def packet():
    for m in (2,3,4,10,64,100):
        h=128*m*m
        assert 2**(h//(2*m))>2**23*h**3
    for s in (1,2,3,6):
        K=2048*s
        assert 3**(14*K//16)>2**(128*4**2)
        assert 3*4<=14
        assert 3**(3*K//16*4)<=3**(14*K//16)
    # Simultaneously selected witnesses in one block, including factors outside S.
    S=(3,5,7);K=2048*len(S)
    groups=defaultdict(list)
    for a,b in product((1810,1830,1860,2000),(2973,2981,3001)):
        t=3**a*5**b
        code=[]
        for e in (3**a,5**b,1):
            i=0
            while 3**((i+1)*K//(16*len(S)))<=e:i+=1
            code.append(i)
        for h in (1,11,3**337,5**70*13):
            D=t*h
            assert 3**K<=D<3**(2*K) and h**16<=D
            groups[tuple(code)].append((t,D))
    for l in groups.values():
        d=gcd(*(t for t,D in l))
        assert d>=3**(14*K//16)
        for t,D in l:assert (D//d)**4<=d and t%d==0
    print("full near-angle witnesses",sum(map(len,groups.values())),len(groups))
    print("packet thresholds checked")

if __name__=='__main__':
    assert __debug__
    settings();reduction();images(151);examples();packet()
