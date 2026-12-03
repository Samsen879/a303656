import hashlib,pathlib,runpy,sys
from math import gcd
from itertools import combinations
s=pathlib.Path(sys.argv[1])
assert hashlib.sha256(s.read_bytes()).hexdigest()=="d7a0c4783c59624f41eaf118a20f02a7b39c51389a949a92c0df725ba9f2754c"
r=runpy.run_path(str(s));r["frozen_controls"]()
E,S,pell,prime=(r[k] for k in ("E","S","pell","prime"))
t0=64631324164245514393583497656027420890866667
T0=280022543739129545452861894442299335787885807
A,B=E+S*t0,S*T0
Q=1621*(10079*1439*90227)**2
S0,P0=49284,28164
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def neg(a):return tuple(-x for x in a)
def sub(a,b):return add(a,neg(b))
def mul(x,y):
    a,b=x;c,d=y
    return (a*c-P0*b*d,a*d+b*c+S0*b*d)
def D(n,x):
    if n==0:return (2,0)
    a,b=(2,0),x
    for c in bin(abs(n))[2:]:
        aa=sub(mul(a,a),(2,0)); ab=sub(mul(a,b),x); bb=sub(mul(b,b),(2,0))
        a,b=(aa,ab) if c=="0" else (ab,bb)
    return a
def ev(v,x,p):return (v[0]+v[1]*x)%p
def factor(n):
    out=[];k=2
    while k*k<=n:
        if n%k==0:
            out.append(k)
            while n%k==0:n//=k
        k+=1
    return out+([n] if n>1 else [])
x=(0,1); y=(S0,-1)
for p,a0,b0,basis,n,digit in (
 (25799,103,5596,[(38,45),(-149,163)],12899,25781),
 (20278919,28441,431903,[(-684,-619),(-667,744)],921769,11181302)):
    assert prime(p) and gcd(p,Q*B)==1
    assert abs(basis[0][0]*basis[1][1]-basis[1][0]*basis[0][1])==n
    M=[]
    for a,b in basis:
        R=sub(D(a,x),D(b,y))
        M.extend((R,mul(x,R)))
    g1=gcd(*(k for z in M for k in z))
    g2=gcd(*(a*d-b*c for (a,b),(c,d) in combinations(M,2)))
    assert g2%g1==0 and g2//g1==7040*p
    assert pow(250,(p-1)//2,p)==1 and p%4==3
    z0=pow(250,(p+1)//4,p);assert z0*z0%p==250
    def Y(u):
        z,w=pell(2*(A+B*u),p)
        j=(z+z0*w)%p
        assert (((j+356)*j+49286)*j+356)*j%p==p-1
        return j
    U,V=Y(a0),Y(b0)
    assert (U+pow(U,-1,p)-V-pow(V,-1,p))%p
    xi=U*pow(V,-1,p)%p;eta=U*V%p
    tx=(xi+pow(xi,-1,p))%p;ty=(eta+pow(eta,-1,p))%p
    assert (tx+ty)%p==S0%p and tx*ty%p==P0%p
    assert all(pow(j,n,p)==1 and all(pow(j,n//f,p)!=1 for f in factor(n)) for j in (xi,eta))
    assert all(pow(xi,a,p)==pow(eta,b,p) for a,b in basis)
    assert all(ev(sub(D(a,x),D(b,y)),tx,p)==0 and ev(sub(D(a,x),D(b,y)),ty,p)!=0 for a,b in basis)
    z,w=pell(p-1,p*p)
    assert z==1 and w==p*digit
    print("ray lattice",p,n,g2//g1,digit)
q=12899
assert prime(q)
T=D(15,x)
W=sub(T,(2,0))
N=sub(D((q+1)//2,T),D((q-1)//2,T))
left,right=W,mul(x,W)
den=left[0]*right[1]-left[1]*right[0]
nums=(N[0]*right[1]-N[1]*right[0],left[0]*N[1]-left[1]*N[0])
assert den and all(k%den==0 for k in nums)
fold=tuple(k//den for k in nums)
assert mul(fold,W)==N
assert tuple(z.bit_length() for z in fold)==(1507968,1507969)
assert gcd(*fold)==25799
print("all slopes with both orders divisible by 12899 and dividing 15*12899: coefficient gcd 25799")
