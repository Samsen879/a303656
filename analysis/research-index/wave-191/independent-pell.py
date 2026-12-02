import ast
from fractions import Fraction as F
from itertools import permutations
from math import isqrt,prod
from pathlib import Path

root=Path(__file__).resolve().parent
p=ast.parse((root/'sources/1902/h91_crossphase.py').read_text())
names={}
for n in p.body:
    if isinstance(n,ast.Assign) and len(n.targets)==1 and isinstance(n.targets[0],ast.Name):
        k=n.targets[0].id
        if k in ('E','S','BASE'):
            names[k]=ast.literal_eval(n.value)
E,S,BASE=(names[k] for k in ('E','S','BASE'))

def mul(a,b):
    x,y=a
    z,w=b
    return x*z+250*y*w,x*w+y*z
def pell(n,m=None):
    v=(1,0)
    for bit in bin(n)[2:]:
        v=mul(v,v)
        if bit=='1':
            v=mul(v,BASE)
        if m:
            v=tuple(x%m for x in v)
    return v
def W(z): return 100*z**4+36*z*z+5
def sum_pairs(values): return tuple(map(sum,zip(*values)))
def sfpoly(n):
    g=(1,356,49286,356,1)
    f=[1]
    for j in range(1,n):
        v,r=divmod((g[j] if j<5 else 0)-sum(f[i]*f[j-i] for i in range(1,j)),2)
        assert not r
        f.append(v)
    return f

def remainder(shifts):
    k=len(shifts)
    lim=4*k+1
    coeff=[pell(2*sum(shifts))]+[(0,0)]*(lim-1)
    f=sfpoly(lim)
    for d in shifts:
        new=[]
        for j,v in enumerate(f):
            x,y=pell(2*d*j)
            new.append((v*x,-v*y))
        coeff=[sum_pairs(mul(coeff[i],new[j-i]) for i in range(j+1)) for j in range(lim)]
    out=coeff[:]
    for j in range(k):
        a,b=coeff[j]
        x,y=out[2*k-j]
        out[2*k-j]=(x-a,y+b)
    return coeff[k],next((j for j in range(k+1,lim) if out[j]!=(0,0)),None)

assert BASE[0]**2>2**50>223**2
assert 178**2+40**2*11==222**2
assert sum(F(v,1024**j) for j,v in enumerate((0,356,49286,356,1)))<F(1,2)
# 2^82k * (2^50)^(-2k-1) = 2^(-18k-50). The constants
# below check the two geometric sum bounds for every B_*>=1.
assert 18+50>15
assert F(2,32)*(1-F(1,32))**-1==F(2,31)<F(1,2)
assert 2*3<31
assert remainder((0,1,2,3))[1]==5
assert remainder((0,0))==((49286,0),None)
for shifts in ((0,),(0,1),(1,3,4),(0,2,3,7,9),(3,9,12,15,20,21)):
    b,j=remainder(shifts)
    assert len(shifts)<j<=4*len(shifts)
    print('coefficients',shifts,'first remainder',j)
for H in range(16,5000):
    d=isqrt(H)//4
    assert H//2+d<=H
    assert E+S*(H//2)>=8*d*S*(d-1)+2*d+1
ts=[(192+2*i)*94829 for i in range(4)]
xs=[]
for q in (3,313,337,797):
    vs=[W(pell(E+S*t,q)[1])%q for t in ts]
    assert all(vs)
    xs.append(sum((pow(v,(q-1)//2,q)==q-1)<<i for i,v in enumerate(vs)))
assert len({x^y^z^w for x in (0,xs[0]) for y in (0,xs[1]) for z in (0,xs[2]) for w in (0,xs[3])})==16
print('all-k bound arithmetic and four native parity rows',xs)

def prime(p): return p>=2 and all(p%d for d in range(2,isqrt(p)+1))
def sqrtmod(n,p):
    n%=p
    if not n: return 0
    assert pow(n,(p-1)//2,p)==1
    q,s=p-1,0
    while q%2==0: q,s=q//2,s+1
    z=next(z for z in range(2,p) if pow(z,(p-1)//2,p)==p-1)
    x,t,c=pow(n,(q+1)//2,p),pow(n,q,p),pow(z,q,p)
    while t!=1:
        i=next(i for i in range(1,s) if pow(t,1<<i,p)==1)
        v=pow(c,1<<(s-i-1),p)
        x,c,s=x*v%p,v*v%p,i
        t=t*c%p
    assert x*x%p==n
    return min(x,p-x)

def P(x): return (x*x+178*x+1)**2+17600*x*x
assert (P(1),P(-1))==(50000,48576)
assert all(pell(S,p)==(1,0) and W(pell(E,p)[1])%p
           for p in (2,3,5,11,23))
assert all(pell(2*S,p)==(1,0) for p in (37,89))
# Compute the remainder of U^3-2U+356 under U^2=-356U-49284.
A=356**2-49284-2
B=356*49284+356
assert (A,B)==(77450,17545460)
R=B*B-356*A*B+49284*A*A
q=1700375449
assert R==2**8*5**2*11*q and prime(q)
delta=356**2-4*49284
traces=[(-356+d)*pow(2,-1,q)%q for d in (sqrtmod(delta,q),-sqrtmod(delta,q))]
roots=sorted({(t+d)*pow(2,-1,q)%q for t in traces
             for d in (sqrtmod(t*t-4,q),-sqrtmod(t*t-4,q))})
assert len(roots)==4 and all(P(x)%q==0 for x in roots)
geo=[(v,w,z) for v,w,z in permutations(roots,3) if (v*z-w*w)%q==0]
assert geo
sq=sqrtmod(250,q)
T=70848977
tests=[]
for r in (sq,-sq):
    def scalar(v): return (v[0]+r*v[1])%q
    u,v=scalar(pell(2*E,q)),scalar(pell(2*S,q))
    assert T==2473*28649 and prime(2473) and prime(28649)
    assert pow(v,T,q)==1 and all(pow(v,T//d,q)!=1 for d in (2473,28649))
    a=[pow(z*pow(u,-1,q)%q,T,q) for z in roots]
    assert sorted(a)==[504337616]*2+[1196037833]*2
    tests.append(a)
print('scalar exception',q,'roots',roots,'distinct ordered triples',len(geo),'coset tests',tests)

p=6829
d=683
def raw(t,m): return W(pell(E+S*t,m)[1])%m
assert [raw(648+3*j,p) for j in range(3)]==[0,0,1119]
t=648
for s in (1,2,3):
    m=p**(s+1)
    assert pell(S*d,m)[1]%p**s==0 and pell(S*d,m)[1]%m
    u,v=raw(t,m),raw(t+d,m)
    assert u%p**s==0 and v%p**s==0
    der=(v-u)//p**s%p
    assert der and all((raw(t+d*j,m)-u-j*(v-u))%m==0 for j in range(3))
    lift=(-u//p**s)*pow(der,-1,p)%p
    t+=lift*d
    assert raw(t,m)==0 and all(raw(t+d*j,m) for j in (1,2))
    d*=p
    print('literal prime-power lift',s,t)
