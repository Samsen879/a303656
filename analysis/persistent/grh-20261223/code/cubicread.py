"""Here: python3 -I -B -S code/cubicread.py | cmp - code/receipts/cubicread.txt"""
from fractions import Fraction as F
from itertools import combinations
from collections import Counter
from math import isqrt,gcd,prod,lcm
from pathlib import Path
from bisect import bisect_right
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fk
from complement import loglo,loghi,ehi

def constants():
    assert 8*loghi(7)<16
    assert 1024*440<2**20*loglo(2)
    assert ehi(4)*3<220
    assert 6*2**20<2**(36-13)
    assert 6*64<4*16*2**8
    assert F(1218399936,10**18)<F(35,10**6)**2
    assert F(35,10**6)+F(117,2**27)+F(1,2**20)+F(106,10**9)<1
    a=F('0.101410623028')+F('0.000192225784')-F('0.000057489457350')-F('0.000061484')
    a-=F('0.000037002502')+F('0.000018382353')+F(5,4096*255)+F('0.0000544')+F('0.000006')+F('0.000000106')
    a-=F('0.101363197428')
    assert a>F(571,10**15)>F(1,2**800)
    n=0
    for W in list(range(201,1025))+[2048,4096,8192]:
        for j in (1<<(W-1),(1<<W)-1):
            k=isqrt(j//(2**142*W**3))
            H=2**106*k*k*W*W
            h=8*k*W
            assert j.bit_length()==W and k>=max(W,2**17)
            assert H*2**36*W<=j and 6*H<j and h<=8*j
            assert 12*k+1<=j//8 and k*W<=j//16
            assert isqrt(j)>4096*W
            n+=1
    j=1<<200; W=201;k=isqrt(j//(2**142*W**3));H=2**106*k*k*W*W
    print('bounds',n,'first k H h',k,H,8*k*W,'spare x1e18 floor',int(a*10**18))

# z stands for i^(-1) exp(iy), so 2 sin(y)=z+z^(-1).
def mul(x,y):
    r=Counter()
    for a,w in x.items():
        for b,t in y.items():r[a+b]+=t*w
    return {k:v for k,v in r.items() if v}
def add(*pairs):
    z=Counter()
    for p,f in pairs:
        for u,v in p.items():z[u]+=f*v
    return {k:v for k,v in z.items() if v}
def val(P,t):
    return sum((v*t**u for u,v in P.items()),F())
def filters():
    one={0:1}; x={0:1,-1:-1,1:-1}
    T=[one,x]
    for i in range(2,51):T.append(add((mul(T[-1],x),2),(T[-2],-1)))
    n=r=0
    for b in range(2,len(T)):
        q=add((one,b),*((T[i],2*(b-i)) for i in range(1,b)))
        assert max(map(abs,q))<=b-1 and sum(map(abs,q.values()))<=b*b*7**(b-1)
        assert mul(q,{1:1,-1:1})==add((one,1),(T[b],-1))
        for i in range(17):
            u=F(i,16)
            t=1-2*u
            v,w=1,t
            for _ in range(2,b+1):v,w=w,2*t*w-v
            assert (1-w if u else 0)>=0
            if u:assert (1-w)/(2*b*b*u)<=min(F(1),1/(u*b*b))
            n+=1
        if b<=10:
            p=mul(q,q)
            for j in range(1,6):
                t=F(1,j+1)
                p=mul(p,{0:1,-1:-1/(t+1/t),1:-1/(t+1/t)})
                assert val(p,t)==0 and val(p,1/t)==0
                # Constant term at y=0 by reduction mod z^2+1
                assert [sum(v*(-1)**((a-i)//2%2) for a,v in p.items() if (a-i)%2==0) for i in range(2)]==[b**4,0]
                r+=1
    print('Fejer identities',len(T)-2,'points',n,'products',r)

def sieve():
    groups=pairs=tests=0
    for D in (1,7,11,17,21,35):
        ps=[x for x in (7,11,13,17,19) if D%x]
        for k in (2,3,4):
            for z in (19,85,172):
                g={1:F(1)};b={1:F(1)};mu={1:1}
                for p in ps:
                    for v in list(g):
                        g[v*p]=g[v]*F(k,p);b[v*p]=b[v]*F(k,p-k);mu[v*p]=-mu[v]
                G=sum(t for d,t in b.items() if d<=z)
                L={d:sum(mu[a//d]*mu[a]*b[a] for a in g if a<=z and a%d==0)/G/g[d] for d in g if d<=z}
                assert L[1]==max(abs(a) for a in L.values())==1
                assert sum(x*y*g[lcm(d,e)] for d,x in L.items() for e,y in L.items())==1/G
                groups+=1;pairs+=len(L)**2
                if z!=85:continue
                for offsets in combinations(range(6),k):
                    v0=37123//(2*D)
                    cnt=0;bound=F()
                    for v in range(v0,v0+147):
                        w=prod(1+2*D*v+i for i in offsets)
                        passed=all(w%p for p in ps)
                        t=sum(x for d,x in L.items() if w%d==0)**2
                        assert t>=passed
                        cnt+=int(passed);bound+=t
                    assert cnt<=bound<=147/G+z**4
                    tests+=1
    print('Selberg groups',groups,'pairs',pairs,'shift sets',tests)
def primes():
    ps=fk.primes_upto(200200)
    good=[0]*5;bad=[0]*5;allpairs=anchors=0
    for i,p in enumerate(ps):
        if p<10000 or p>=200000 or p%12!=7:continue
        u,v=(pow(t,(p-1)//3,p) for t in [3,5])
        s=0 if u==v==1 else 1 if u==1 else 2 if v==1 else 3 if u==v else 4
        assert s<4 or u*v%p==1
        d=lcm(*fk.periods(p))
        assert (s==0)==(p//2//d%3==0)
        count=bisect_right(ps,p+48)-i
        (bad if count>=6 else good)[s]+=1
        for t in {a for a in (1,3,5,7,11,21,33,55,77,105,d) if p//2%a==0}:
            assert (p-1)%(2*t)==0
            allpairs+=1;anchors+=count>=6
    assert min(good+bad)
    print('H 48 k 6 regular',*good,'cluster',*bad,'AP pairs',allpairs,'exceptional',anchors)
if __name__=='__main__':
    constants()
    filters()
    sieve()
    primes()
