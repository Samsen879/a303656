"""Here: python3 -I -B -S code/q31quota.py | cmp - code/receipts/q31quota.txt"""
from math import isqrt
from fractions import Fraction as F
from itertools import product
from collections import Counter

P=(3,5,7,11,13,17,19,23,29,31)
CUT=255
B=128
S=1<<160
Jset=(60,63,66,68,72,80,96)
Dset=(3,4,5,6,7)
Tset=(25,30,32,34,36,38,40,45,48,50,55,60,72,80,96,128)

def ceildiv(a,b):
    return -(-a//b)


def root(n,d):
    if not n:
        return 0
    if d==2:
        return isqrt(n)
    x=1<<ceildiv(n.bit_length(),d)
    while True:
        z=((d-1)*x+n//x**(d-1))//d
        if z>=x:
            assert x**d<=n<(x+1)**d
            return x
        x=z


def create(limit,ps):
    f=[0]*limit
    f[0]=1
    for p in ps:
        h=[0]*limit
        power=p**B
        j=power
        while j.bit_length()-1<limit:
            s=j.bit_length()-1
            for i in range(limit-s):
                h[i+s]+=f[i]*4
            j*=power
        yield h
        f=[3*w+v for w,v in zip(f,h)]


def independent():
    # Direct exponent vectors, no dynamic programming.
    n=18*B
    counts=0
    for k,row in enumerate(create(n,P[:6])):
        test=Counter()
        for exps in product(*(range(ceildiv(n,(p**B).bit_length()-1)) for p in P[:k+1])):
            if not exps[-1]:
                continue
            D=1
            w=1
            i=0
            for p,e in zip(P,exps):
                h=p**e
                i+=(h**B).bit_length()-1
                w*=4 if e else 3
                D*=h
                if i>=n:
                    break
            if i<n:
                counts+=1
                test[i]+=w
                assert (1<<i)<=D**B<(1<<(i+k+1))
        assert row==[test[i] for i in range(n)]
    print('reverse',6,n,counts)


def endpoints():
    r=[]
    for t in range(B):
        a=1<<(B*CUT+t)
        for _ in range(7):
            a=isqrt(a)
        assert a**B<=1<<(B*CUT+t)<(a+1)**B
        r.append(a)
    for i in range(CUT*B+len(P)):
        b,t=divmod(i,B)
        yield r[t]>>(CUT-b)


def columns():
    limits=list(endpoints())
    n=CUT*B
    # 2^-160 times each output entry bounds twice the quota divided by D.
    for d in Dset:
        lead=[root(limits[i+10],d-1)+1 for i in range(n)]
        for J in Jset:
            M=1<<J
            u=[]
            v=[]
            a=1<<((d-1)*J)
            for i in range(n):
                L=limits[i]
                U=limits[i+10]
                if U**d < a:
                    u.append(0)
                    v.append(0)
                    continue
                u0=lead[i]+2-M//U
                v0=d*(lead[i]-root(max(M-U,0),d))+1
                assert min(u0,v0)>0
                u.append(ceildiv(u0*S,L))
                v.append(ceildiv(v0*S,L))
            yield d,J,u,v
    for t in Tset:
        yield 1,t,[ceildiv(2*S,x) if i+10>=B*t else 0 for i,x in enumerate(limits[:n])],[0]*n

def unit(row,a,w):
    return ceildiv(5*10**18*sum(x*y for x,y in zip(row,a)),2*S*w)


def quota():
    n=CUT*B
    rows=list(create(n,P))
    mass=[sum(v*3**(9-j) for j,v in enumerate(c)) for c in zip(*rows)]
    print('bin',B,n,'count-weight',sum(mass),'den',3**10)
    named={}
    for d,J,a,b in columns():
        total=unit(mass,a,3**10)
        g=unit(mass,b,3**10)
        if J==60 or d==1 and J in (30,40,45,60,96):
            named[d,J,0]=[unit(row,a,3**(j+1)) for j,row in enumerate(rows)]
            print('each',d,J,*named[d,J,0])
            if d>1:
                named[d,J,1]=[unit(row,b,3**(j+1)) for j,row in enumerate(rows)]
                print('gamma',d,J,*named[d,J,1])
        print('total',d,J,total,g)
    for menu in ('3344455555','3444455555','3444566666','4444555666'):
        print('mix',menu,*[sum(named[int(d),60,k][j] for j,d in enumerate(menu)) for k in (0,1)])


def small():
    good=0
    for J,d in product((6,9,12,15),(3,4,5,6,7)):
        for D in range(3,5010,2):
            M=1<<J
            N=root(D,d-1)
            lo=ceildiv(M,D)|1
            if lo>N:
                continue
            good+=1
            assert D**d>=M**(d-1)
            top=F(N+1)
            L=root(max(M-D,0),d)
            u=(top-F(M,D))/2+1
            v=(d*(top-L)+1)/2
            cs=range(lo,N+1,2)
            assert len(cs)<=u
            s=sum(F(root(D*C*10**(6*d),d)+1,C*10**6) for C in cs)
            assert s<=v
    print("small",good)


if __name__=='__main__':
    independent()
    small()
    quota()
    print("PASS")
