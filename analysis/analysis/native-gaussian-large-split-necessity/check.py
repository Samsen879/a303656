from fractions import Fraction as Fr
from math import gcd, isqrt, prod

b,c,T = 3**46189,3**11305,3**34884
A,B = (b*b-c*c)//2,(b*b+c*c)//2
r,s,h = 104,153,185
C = (20748,45220,13260,184756,15708,20020,12540)
F = (73,1181,29,5501,53,956353,5301533)
I = (7,11,19,23,31,101399)

def mul(x,y):
    return x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]

def add(x,y):
    return x[0]+y[0],x[1]+y[1]

def sub(x,y):
    return x[0]-y[0],x[1]-y[1]

def cj(x):
    return x[0],-x[1]

def norm(x):
    return x[0]**2+x[1]**2

def div(x,y):
    a,b = mul(x,cj(y))
    k = norm(y)
    assert a%k==b%k==0
    return a//k,b//k

def gp(xs):
    g=(1,0)
    for x in xs:
        g=mul(g,x)
    return g

def gauss_gcd(a,b):
    while b!=(0,0):
        x,y=mul(a,cj(b))
        d=norm(b)
        q=(x+d//2)//d,(y+d//2)//d
        a,b=b,sub(a,mul(q,b))
    return a

L1=div((13*(T+1),4*(T-1)),(104,-26))
L2=div((13*(T-1),4*(T+1)),(32,8))
Xi=B//s,-(A//r)
assert A%r==B%s==0 and h*h==r*r+s*s
xi=mul(L1,L2)
assert mul((0,-3**22608),xi)==Xi
N1,N2=norm(L1),norm(L2)
assert gcd(*L1)==gcd(*L2)==gcd(N1,N2)==gcd(*xi)==1

small=((8,-17),(2,33),(34,-49))
L3=L2
for q,p in zip(small,(353,1093,3557)):
    assert norm(q)==p and all(p%d for d in range(2,isqrt(p)+1))
    L3=div(L3,q)
    assert norm(L3)%p
    assert norm(gauss_gcd(xi,(p,0)))==p
    assert norm(gauss_gcd(xi,cj(q)))==1

R=norm(Xi)
Lo,Hi=Fr(b*b,70000),Fr(b*b,14000)
assert h*h*Lo*Lo<R<h*h*Hi*Hi
for G in (Lo,Hi):
    U=(h*h*G+R/G)/2
    assert U*U>2*b**4+25
K=Fr(c*c,12000)
assert K*K<Lo and K*max(N1,N2)<Lo and Fr(N1*N2)/(K*K)>Hi
assert prod(norm(q) for q in small)<K

def inert_ok(U):
    return all((U*U-pow(3,e,p))%p for p in I for e in C)

def accepts(U,p):
    i=F.index(p)+1
    row=[(U*U-pow(3,e,p*p))%(p*p) for e in C]
    return all(row) and all((z%p==0)==bool((i&j).bit_count()%2)
                           for j,z in enumerate(row,1))

blocks=(L1,L3,*small)
pass_inert=[]
for mask in range(32):
    d=gp(q for j,q in enumerate(blocks) if mask>>j&1)
    G=norm(d)
    assert norm(xi)%G==0 and not (Lo<G<Hi)
    U2=h*h*G+R//G
    assert R%G==0 and U2%2==0
    if inert_ok(U2//2):
        pass_inert.append(mask)
assert pass_inert==[3,21]

for mask,low,dy,marks in ((3,4020892747,11,(29,)),
                         (21,2181447195,27,())):
    d=gp(q for j,q in enumerate(blocks) if mask>>j&1)
    g,f=cj(d),div(Xi,d)
    assert gcd(*g)==1
    z=mul((s,0),g)
    w=sub(z,f)
    Z=div(sub(mul((0,r),g),w),(2,0))
    V=(Z,add(Z,w),add(Z,z),sub(add(Z,w),z))
    S=list(map(norm,V))
    assert [k-S[0] for k in S]==[0,A,B,A+B]
    U=b*b+2*S[0]
    assert (U%2**32,U%3,U%64)==(low,2,dy)
    assert U*U>2*b**4+25
    assert 4*norm(mul(V[0],V[3]))==U*U-b**4
    assert 4*norm(mul(V[1],V[2]))==U*U-c**4
    assert tuple(p for p in F if accepts(U,p))==marks
    assert inert_ok(U)
    print(mask,low,dy,marks)
print("PASS")
