from fractions import Fraction as Fr
from math import gcd, isqrt

Q=103*131*151
P=127*Q
G,D=72*P*P,16*Q*Q
C,U,W=20186395111860173428050,696150,156026934144900
K=C-U*((P+1)//2)
N=D*32045
labels=((C,C),(K+U,U),(K,U+W))
assert tuple(N%m for m in (64,27,103,127,131,151))==(16,2,0,73,0,0)
assert K>3*(U+W+1) and G*N<2**512 and C>512
assert C-max(K+U,U+W)>=2

def res(m):
    M=G*m
    H,*h=[(pow(3,a,M)+pow(5,b,M))%M for a,b in labels]
    ds=[(H-z)%M for z in h]
    assert all(z%G==0 for z in ds)
    return tuple((N+z//G)%m for z in ds)

def v(x,p):
    e=0
    while x%p==0:
        x//=p
        e+=1
    return e,x

def valuation(p,i):
    m=p
    while res(m)[i]==0:
        m*=p
    return v(res(m)[i],p)[0]

rows=[]
for p in range(2,10001):
    if any(p%d==0 for d in range(2,isqrt(p)+1)):
        continue
    if 0 in res(p):
        rows.append((p,valuation(p,0),valuation(p,1)))
assert rows==[(2,2,0),(5,1,0),(13,1,1),(29,1,0)]
assert res(64)==(20,9) and res(25)==(5,9)

F=int("1349509535602959244154932072526106525388936370383604208688236766527996132684999569514602969264705377183752194686352454977050727556590638205711170822236388660950217538173124243913030561580840243847560970193173405250555550460961367826260169032399427618807619474649344700436857")
S=13*F
assert pow(3,U,S)==1
a,b=res(S)
assert a==b and gcd(S,a)==13
# Optional exact maximality:
# A=3**U-1
# a,b=res(A)
# assert gcd(A,b-a)==S
a,b=res(9*751)
assert a==b and gcd(a,9*751)==gcd(F,9*751)==1
Z=5*29*9*751*F
rho={}
for p in (103,131,151):
    a,b=res(p)
    rho[p]=b*pow(a,-1,p)%p
assert rho=={103:55,131:92,151:122}

def ok(e):
    j,u=v(e,5)
    return (e%8==1 and j%2==1 and u*u%5==1
            and all(pow(e,(p-1)//2,p)==pow(r-1,(p-1)//2,p)
                    for p,r in rho.items()))

j=next(j for j in range(1,48) if ok(j*Z))
assert j==47
E=j*Z

def ln(x):
    r=Fr(x-1,x+1)
    s=2*sum(r**(2*j+1)/Fr(2*j+1) for j in range(96))
    return s,s+2*r**193/(193*(1-r*r))

l2,h2=ln(2)
def log2(x):
    n=x.bit_length()-1
    l,h=ln(Fr(x,1<<n))
    return n+l/h2,n+h/l2

l5,h5=log2(5)
l3,h3=log2(3)
lE,hE=log2(E)
lg,hg=log2(26*G)
a=(C*l5-(K+U)*h3+lE-1)/2
b=(C*h5-(K+U)*l3+hE-1)/2
d=C*l5+1-hg
e=C*h5+1-lg
assert a//1==b//1 and d//1==e//1
assert (d-b)//1==(e-a)//1
print(rows,E.bit_length(),j)
print(a//1,d//1+1,(d-b)//1)

# Sharp integer control: g=5, b=52, c_min=26.
# (30-7i)/26 maps 8+14i to 13+14i.
assert (8**2+14**2,13**2+14**2)==(260,365)
assert (30*8+7*14,30*14-7*8)==(26*13,26*14)
