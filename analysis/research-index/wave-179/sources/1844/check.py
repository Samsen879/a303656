from hashlib import sha256
from itertools import combinations, product
from math import gcd, isqrt, prod

def leg(x,p):
    a=pow(x%p,(p-1)//2,p)
    assert a in (1,p-1)
    return 1 if a==1 else -1

def reduce(a,r,b):
    while True:
        k=(2*r+a)//(2*a)
        r,b=r-k*a,b-2*k*r+k*k*a
        if a<=b:
            return a,abs(r) if a==b or 2*abs(r)==a else r,b
        a,r,b=b,-r,a

def forms(D):
    for a in range(1,isqrt(4*D//3)+1):
        for r in range((-a)//2+1,a//2+1):
            b,t=divmod(r*r+D,a)
            if t==0 and a<=b and (a!=b or r>=0) and gcd(a,2*r,b)==1:
                yield a,r,b

def bezout(a,b):
    x,y,z,w=1,0,0,1
    while b:
        q,r=divmod(a,b)
        a,b=b,r
        x,z=z,x-q*z
        y,w=w,y-q*w
    return (a,x,y) if a>0 else (-a,-x,-y)

def square(D,F):
    a,r,b=F
    # Columns of the square of the ideal (a, r + sqrt(-D)).
    V=((a*a,0),(a*r,a),(r*r-D,2*r))
    index=gcd(*(x*v-y*u for (x,y),(u,v) in combinations(V,2)))
    t,d=0,0
    for x,y in V:
        d0,j,k=bezout(d,y)
        t,d=j*t+k*x,d0
    assert t%d==0 and index%(d*d)==0
    a=index//(d*d)
    r=t//d%a
    b,z=divmod(r*r+D,a)
    assert z==0
    return reduce(a,r,b)

def lift(C,f,d):
    D=C*f*f
    assert d*(D//d)==D and gcd(d,D//d)==1
    return (2*d,d,(d+D//d)//2)

def norm_symbol(F,p):
    a,r,b=F
    for v in (a,b,a+2*r+b):
        if v%p:
            return leg(v,p)
    raise AssertionError

def column(C,P,e):
    f=prod(p**a for p,a in zip(P,e))
    E=tuple(p**(2*a) for p,a in zip(P,e))
    rows={}
    for bits in product((0,1),repeat=len(P)):
        d=prod(A for b,A in zip(bits,E) if b)
        F=lift(C,f,d)
        row=tuple(norm_symbol(F,p) for p in P)
        assert row==tuple(leg(2,p)*(leg(-1,p) if b else 1)
                          for p,b in zip(P,bits))
        rows[bits]=row
    return rows

C,r=divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
assert r==0 and sha256(str(C).encode()).hexdigest()==(
    "1d7133d0279c32a30104a1fa3bc341bd1ac849c382fde9819570c0aa9845d7d2")
P=(3,5,13,79,179)
assert all(all(p%k for k in range(2,isqrt(p)+1)) and leg(-C,p)==1 for p in P)
assert [((p-1)&-(p-1)) for p in P]==[2,4,4,2,2]
R=column(C,P,(1,)*len(P))
assert R==column(C,P,(2,3,2,4,2))
assert len(R)==32 and len(set(R.values()))==8
assert all(row[1:3]==(-1,-1) for row in R.values())
print("literal: 32 lifts, 8 conductor sign vectors, fixed signs at 5 and 13")

for f,expected,count in ((1,(True,),2),(11,(False,True),4),
                         (37,(False,False),4)):
    D=73*f*f
    table={F:square(D,F) for F in forms(D)}
    sq=set(table.values())
    tors={F for F,S in table.items() if S==(1,0,D)}
    assert len(tors)==count and len(tors & sq)==2
    ds=(1,) if f==1 else (1,f*f)
    actual=tuple(reduce(*lift(73,f,d)) in sq for d in ds)
    assert actual==expected
    print("control C=73, f=",f,"square lifts",actual)
assert 73==3**2+8**2
D=33
assert reduce(*lift(D,1,1)) not in {square(D,F) for F in forms(D)}
assert D%9==6
print("control C=33: downstairs nonsquare; v3=1")
