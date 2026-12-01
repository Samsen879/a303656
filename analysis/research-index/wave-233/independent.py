"""Independent arithmetic controls for parity, Pell allocation and CRT coverage."""
from ast import Assign, Name, literal_eval, parse
from fractions import Fraction
from math import gcd, isqrt, lcm, prod
from pathlib import Path

from sympy import Poly, factorint, symbols


def constants(path, *names):
    result = {}
    for stmt in parse(Path(path).read_text()).body:
        if isinstance(stmt, Assign) and len(stmt.targets) == 1:
            target = stmt.targets[0]
            if isinstance(target, Name) and target.id in names:
                result[target.id] = literal_eval(stmt.value)
    assert set(result) == set(names)
    return tuple(result[name] for name in names)


def unit(x):
    x = Fraction(x)
    a, b = x.numerator, x.denominator
    v = (abs(a) & -abs(a)).bit_length()-1
    w = (b & -b).bit_length()-1
    return v-w, ((a >> v)*pow(b >> w, -1, 8)) % 8


J, = constants("sources/2069/sources/root/verify.py", "J0")
t = 5**10
def g(x):
    return x**27-x**20+3**540-3**113+7986363
def j(x):
    return sum(a*x**i for i,a in enumerate(J))
k = -g(t)*J[0]//4
assert unit(-k)==(0,5)
x = symbols("x")
factors = Poly(g(x),x,modulus=2).factor_list()[1]
assert sorted((f.degree(),e) for f,e in factors)==[(8,1),(19,1)]
alpha, = [a for a in range(0,128,2) if j(a)%128==0]
assert alpha==108
for s, original, inherited in [(60,(2,5),(2,1)),(112,(-2,1),(-2,5))]:
    assert unit(-s*g(t+s)*j(s))==(6,1)
    assert unit(Fraction(alpha-s,s))==original
    assert unit(k*alpha**2*Fraction(s-alpha,s))==(inherited[0]+4,inherited[1])
for r in range(17):
    q, z = Fraction(17,13), Fraction(12)
    theta = 4*k/z
    over = k*z**(r+1)*q/((-1)**r*theta**(r-1)*q)
    assert unit(over)[0]%2==0 and unit(over)[1]==(5 if r%2 else 1)
print("2069 odd unit and actual J branch controls",unit(-k),alpha,[8,19])

# Factor the ten full Dickson values D_d(s)-2, instead of using the
# published primitive-order trace factors.
s = 158402
D = [2,s]
for _ in range(9):
    D.append(s*D[-1]-D[-2])
candidates = set()
for value in D[1:]:
    factors = factorint(value-2)
    assert prod(int(p)**e for p,e in factors.items())==value-2
    candidates.update(int(p) for p in factors if p%8==1 and pow(11,(int(p)-1)//2,int(p))==1)
E, S, (a,b) = constants("sources/1911/h91_crossphase.py", "E","S","BASE")


def pell(n,m):
    # Track the adjacent trace values and a normalized second coordinate
    # in the double-and-add Lucas recurrences.
    x, y, z = 1, a % m, 0
    for bit in format(n,"b"):
        xx = (2*x*x-1)%m
        xy = (2*x*y-a)%m
        yy = (2*y*y-1)%m
        zz = (2*x*z)%m
        x, y, z = (xx,xy,zz) if bit=="0" else (xy,yy,(b*xx+a*zz)%m)
    assert (x*x-250*z*z)%m==1
    return x,z


seen = {}
for p in sorted(candidates):
    a11 = next(j for j in range(p) if j*j%p==11)
    u = pow(10+3*a11,4,p)
    d = next(j for j in range(1,11) if pow(u,j,p)==1)
    period = next(j for j in range(1,100) if pell(j*S,p)==(1,0))
    reads = [(50*pell(E+j*S,p)[1]**2+9)%p for j in range(period)]
    assert all(reads)
    seen[p] = (d,period)
assert seen=={97:(6,7),449:(7,1),577:(9,17),2953:(9,1),7561:(7,1),
              31601:(5,1),79201:(4,1),140057:(7,1)}
p = 4259
_, z = pell(E,p*p)
assert (2*(5*(100*z**4+36*z*z+5)-25)+73)%(p*p)==4017*p
p = 1439
_, z = pell(E+205*S,p*p)
assert (100*z**4+36*z*z+5)%(p*p)==276*p
print("2070 independently factored short orders and fully scanned phases",seen,
      sum(period for d,period in seen.values()))

# Direct coordinates of the auxiliary determinant certificate, found by
# enumerating norm-D rows and solving the linear determinant equation.
D,H,j = 2995457,14588218,6610475
def witnesses(n):
    for x in range(-isqrt(n),isqrt(n)+1):
        y = isqrt(n-x*x)
        if x*x+y*y==n:
            yield x,y
            yield x,-y
def recover(x,y,u,v):
    return ((11*(x*x-y*y)-(u*u-v*v))//5,(22*x*y-2*u*v)//5)
for x,y in witnesses(D):
    U,V = j*x-y,x+j*y
    if U%D or V%D:
        continue
    u,v = U//D,V//D
    assert u*u+v*v==H and x*v-y*u==1
    if recover(x,y,u,v)==(-2914375,-2234426):
        break
else:
    raise AssertionError("signed representation not found")
x1,y1,u1,v1 = 10*x+3*u,10*y+3*v,33*x+10*u,33*y+10*v
C = 50*606**2+9
assert gcd(D,C)==97 and gcd(x1*x1+y1*y1,C)==1
assert recover(x1,y1,u1,v1)==recover(x,y,u,v)
print("2070 direct norm-row recovery",(x,y,u,v),(x1,y1,u1,v1))

P = (7,19,31,11,71)
H = (23,43,47,59,67,79,83,103,107,127,271)
S = H+(151,163)
a,M = 644012603,216*prod(P)
menu = [(c,8) for c in range(4,25,2)]+[(8,26),(24,26),(210,26)]
shift = [3**c+5**d for c,d in menu]
assert all(gcd(a-s,M)==1 and (a-s)%4==1 for s in shift)
for p in S:
    assert len({s%p for s in shift})==14 and all(p%d for d in range(2,isqrt(p)+1))
moduli = (M,)+tuple(p*p for p in S)
values = (a,)+tuple(s+p for s,p in zip(shift,S))
mod = prod(moduli)
bad = sum(v*(mod//m)*pow(mod//m,-1,m) for v,m in zip(values,moduli))%mod
assert bad%M==a
assert all((bad-s)%(p*p)==p for s,p in zip(shift,S))
assert all((bad-shift[-1])%p for p in S)
def order(b,p):
    return next(d for d in range(1,p) if pow(b,d,p)==1)
L = lcm(630,*(order(3,p) for p in H))
assert L==2219785798230
assert [order(pow(3,L,p),p) for p in S[-2:]]==[5,9]
Q = prod(p**(i%3) for i,p in enumerate(S))
for b,original in ((3,630),(5,90)):
    period = lcm(original,*(order(b,p) for p in S))*Q
    assert all(pow(b,period,p**(1+i%3))==1 for i,p in enumerate(S))
print("2071 simultaneous thirteen-veto CRT representative",bad,"mod",mod)
