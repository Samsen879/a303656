from math import isqrt,prod
from pathlib import Path

I,T=(1,0,0,1),(4,3,5,4)
def check(ok):
    if not ok: raise ArithmeticError("certificate failed")
def prime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
def mpow(j,m):
    def mul(x,y):
        return tuple(sum(x[2*i+t]*y[2*t+k] for t in range(2))%m
                     for i in range(2) for k in range(2))
    a,b=T,I
    while j:
        if j&1: b=mul(b,a)
        a,j=mul(a,a),j//2
    return b
def signed_matrix(q,m):
    return q in (I,(m-1,0,0,m-1))
def phases(s,p,h):
    def mul(x,y):
        a,b=x
        c,d=y
        return ((a*c+15*b*d)%p,(a*d+b*c)%p)
    def key(x):
        return min(x,tuple(-c%p for c in x))
    root_u=(s-4)*pow(70,-1,p)%p
    root_v=(5*root_u-2)*pow(3,-1,p)%p
    u,v=(pow(x,(p+1)//4,p) for x in (root_u,root_v))
    if (u*u%p,v*v%p)!=(root_u,root_v): return set()
    n=isqrt(h)+1
    babies={}
    x=(1,0)
    for i in range(n):
        babies[key(x)]=i
        x=mul(x,(4,1))
    backward=(x[0],-x[1]%p)
    found=set()
    for v in (v,-v):
        x=((5*u-3*v)*pow(2,-1,p)%p,(v-u)*pow(2,-1,p)%p)
        for i in range(n):
            j=babies.get(key(x))
            if j is not None: found.add((i*n+j)%h)
            x=mul(x,backward)
    return found
H,PH=[],{}
for s,count in ((2,145),(6,89),(10,92)):
    rows=[tuple(map(int,l.split())) for l in
          Path(__file__).with_name(f"shift{s}.txt").read_text().splitlines()]
    check(len(rows)==count)
    hs=set()
    for p,h,a,d in rows:
        check(p%4==3 and p>=100000 and 50000<=h<100000 and prime(p) and prime(h))
        check(h not in hs and PH.setdefault(p,h)==h)
        hs.add(h)
        check(0<a<h and 0<d<p and signed_matrix(mpow(h,p),p))
        check(not signed_matrix(tuple(x%p for x in T),p))
        j=a+h*((-a)*pow(h,-1,p)%p)
        m=p*p
        check(j%p==0 and j%h==a and signed_matrix(mpow(p*h,m),m))
        A,B,_,_=mpow(j,m)
        check((70*(A+B)**2+4-s)%m==p*d and a in phases(s,p,h))
    H.append(hs)
cost,weighted=[],[]
for mask in range(1,8):
    sets=[q for i,q in enumerate(H) if mask&(1<<i)]
    pool=sorted(set.union(*sets))
    n=len(pool)-len(sets)+1
    cost.append(n)
    weighted.append(prod(pool[:n]))
check(cost==[145,89,233,92,230,151,289])
W=prod(H[1])
check(W==min(weighted) and W==weighted[1] and W.bit_length()==1440)
B=1359266284787604532251441845607838946870853324580963754839331520196934720192361507861824484014544352303013897277248957684300450029
check((B*W).bit_length()==1868)
print("326 exact local rows, Hall costs",cost,"and threshold bit length", (B*W).bit_length())
