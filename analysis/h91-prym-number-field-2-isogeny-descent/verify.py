from fractions import Fraction as F
from itertools import product
from math import prod

one = (1,0)
def add(x,y): return x[0]+y[0],x[1]+y[1]
def sc(n,x): return n*x[0],n*x[1]
def mul(x,y):
    a,b=x; c,d=y
    return a*c-3*b*d,a*d+b*c+b*d
def conj(x): return x[0]+x[1],-x[1]
def norm(x): return x[0]**2+x[0]*x[1]+3*x[1]**2
def div(x,y):
    a,b=mul(x,conj(y)); n=norm(y)
    return F(a,n),F(b,n)
def quo(x,y):
    a,b=mul(x,conj(y)); n=norm(y)
    return None if a%n or b%n else (a//n,b//n)
def peel(x,y):
    e=0
    while (z:=quo(x,y)) is not None:
        x=z; e+=1
    return e,x
def power(x,n):
    z=one
    for _ in range(n):
        z=mul(z,x)
    return z
def red(x,m): return x[0]%m,x[1]%m

gens=((2,0),(0,1),(1,1),(2,-1),(-1,2),(5,-1))
places=((2,None,gens[0]),(3,0,gens[1]),(3,1,(1,-1)),
        (5,4,gens[2]),(5,2,gens[3]),(11,6,gens[4]),
        (23,5,gens[5]),(23,19,(4,1)))
units8=[x for x in product(range(8),repeat=2) if x[0]%2 or x[1]%2]
sq8={red(power(x,2),8) for x in units8}
fourth8={red(power(x,4),8) for x in units8}

def odd(x,y,p,w,P):
    a,U=peel(x,P); b,V=peel(y,P)
    u=(U[0]+w*U[1])%p; v=(V[0]+w*V[1])%p
    assert u and v
    def sq(t): return pow(t,(p-1)//2,p)==1
    if (a%2==0 and sq(u)) or (b%2==0 and sq(v)): return True
    if (a-b)%4: return False
    for t in range(1,p):
        z=(u+v*pow(t,4,p))%p
        if z==0 or (max(a,b)%2==0 and sq(z)): return True
    return False

def dyadic(x,y):
    a,U=peel(x,(2,0)); b,V=peel(y,(2,0))
    assert (a+b)%2
    for a,U,b,V in ((a,U,b,V),(b,V,a,U)):
        if a%2: continue
        if red(U,8) in sq8: return True
        if (b-a-1)%4==0 and any(
            red(add(U,sc(2,mul(V,t))),8) in sq8 for t in fourth8
        ):
            return True
    return False

expected={
    (1,0):(16,8,8,4,2,2,2,2), (1,1):(64,32,32,16,8,4,4,4),
    (10,0):(64,32,32,16,8,8,8,8), (10,1):(16,8,8,4,4,4,4,4),
}
dual_classes={one,(-2,4),(9,-11),(114,14)}
original10={one,(3,4),(-14,6),(-114,-14),(-5,1),(0,-1),(52,-38),(18,8)}
for d,dual in expected:
    b=sc(d*d*(-4 if dual else 1),(12360,-80))
    v=[peel(b,P)[0] for _,_,P in places]
    assert v==[3+2*(d==10)+2*dual,1,0,1+2*(d==10),
               4+2*(d==10),1,1,0]
    assert norm(b)==prod(norm(P)**e for (_,_,P),e in zip(places,v))
    rows={}
    for bits in product(range(2),repeat=7):
        x=(1-2*bits[0],0)
        for use,P in zip(bits[1:],gens):
            if use: x=mul(x,P)
        y=quo(b,x)
        assert y is not None
        rows[x]=y
    assert len(rows)==128
    sizes=[]
    for p,w,P in places:
        rows={x:y for x,y in rows.items()
              if (dyadic(x,y) if p==2 else odd(x,y,p,w,P))}
        sizes.append(len(rows))
    assert tuple(sizes)==expected[d,dual]
    assert set(rows)==(dual_classes if dual else {one,(-114,-14)}
                      if d==1 else original10)

D=(-2,4)
for d,U,V,Z in ((1,(4,-8),(2,-1),(-4,124)),(10,(16,-8),one,(-8,224))):
    b=sc(d*d,(12360,-80)); bp=sc(-4,b)
    assert mul(Z,Z)==add(mul(D,power(U,4)),mul(quo(bp,D),power(V,4)))
    x=div(mul(D,power(U,2)),power(V,2))
    y=div(mul(D,mul(U,Z)),power(V,3))
    assert mul(y,y)==mul(x,add(mul(x,x),bp))
    xp=div(add(x,div(bp,x)),(4,0))
    yp=div(mul(y,add(one,sc(-1,div(bp,mul(x,x))))),(8,0))
    assert mul(yp,yp)==mul(xp,add(mul(xp,xp),b))
    assert div(yp,sc(2*d,xp))[1]!=0

print("All local classes and both nontorsion point certificates verified")
