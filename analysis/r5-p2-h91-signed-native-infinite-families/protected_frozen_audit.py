"""Independent 9/47/e73 audit; no imported fixture arithmetic.

Only literals E,S,BASE,negative are parsed from the SHA-pinned input.
Pell modular arithmetic uses full 2x2 matrices, and positive identities
are proved in a polynomial quotient ring, without interpolation samples.
"""
import ast
from hashlib import sha256
from math import isqrt
from pathlib import Path

source = Path(__file__).parent/'sources'/'h91_crossphase.py'
data = source.read_bytes()
assert sha256(data).hexdigest() == '5a1e64ef53410a871eaf9620fff63d2d1a570e44048910364d309854cf57fa70'
names = {'E', 'S', 'BASE', 'negative'}
lit = {}
for item in ast.parse(data).body:
    if isinstance(item, ast.Assign) and isinstance(item.targets[0], ast.Name):
        key = item.targets[0].id
        if key in names:
            lit[key] = ast.literal_eval(item.value)
E, S = lit['E'], lit['S']
A, B = lit['BASE']
assert A*A-250*B*B == 1 and 4*10**229 < E <10**230 and S>0


def mm(a, b, m):
    return tuple(sum(a[2*i+k]*b[2*k+j] for k in range(2)) % m
                 for i in range(2) for j in range(2))


def matrix(n, m):
    a = (1, 0, 0, 1)
    b = (A % m, 250*B % m, B % m, A % m)
    for digit in bin(n)[2:]:
        a = mm(a, a, m)
        if digit == '1':
            a = mm(a, b, m)
    return a


def value(z):
    return 500*z**4+180*z*z


def valuation(x, p):
    v=0
    while x % p == 0:
        x//=p
        v+=1
    return v


covered = set()
for c, d, p, r, period in lit['negative']:
    assert p % 4 == 3 and all(p % q for q in range(2, isqrt(p)+1))
    assert (E//2-r) % period == (S//2) % period == 0
    assert matrix(period, p*p) == (1, 0, 0, 1)
    a = matrix(r, p*p)
    z = 2*a[0]*a[2] % (p*p)
    v = (c*value(z)+d) % (p*p)
    assert v and v % p == 0
    covered.add((c,d))
assert len(covered) == 24

small = (3, 7, 11, 19, 23, 31)
for p in small:
    assert matrix(E//2, p*p) == matrix(S//2, p*p) == (1,0,0,1)
assert E % 4 == S % 4 == 0
assert matrix(E, 4)[2] == matrix(S, 4)[2] == 0
forms = {(1,d) for d in (24,27,28,30,31,32,34,36,37,38,39,40,41,42,43,44)}
forms |= {(2,d) for d in range(-31,90,4)}
assert len(forms)==47 and covered <= forms
two_count=odd_count=0
for c,d in forms-covered:
    k=valuation(d,2)
    if d//2**k % 4 == 3 and k+2<=6:
        two_count+=1
    else:
        assert any(valuation(d,p)%2 and valuation(d,p)<4 for p in small)
        odd_count+=1
assert (two_count,odd_count)==(9,14)
z=matrix(E,4259**2)[2]
assert (2*value(z)+73) % 4259**2 ==4259*4017
assert 0<4017<4259

# Formal ring Z[w,y]/(y²-250w²-1), dict keys (w-degree,y-degree).
def add(*items):
    out={}
    for item in items:
        for k,v in item.items():out[k]=out.get(k,0)+v
    return {k:v for k,v in out.items() if v}


def scale(p,c):return {k:v*c for k,v in p.items() if v*c}


def mul(p,q):
    out={}
    for (a,b),c in p.items():
        for (d,e),f in q.items():
            k=(a+d,b+e)
            if k[1]<2:
                out[k]=out.get(k,0)+c*f
            else:
                assert k[1]==2
                for j,v in [((k[0],0),c*f),((k[0]+2,0),250*c*f)]:
                    out[j]=out.get(j,0)+v
    return {k:v for k,v in out.items() if v}


one={(0,0):1}; w={(1,0):1}; y={(0,1):1}
w2=mul(w,w); w3=mul(w2,w); w4=mul(w2,w2)
z=scale(mul(y,w),2); z2=mul(z,z); z4=mul(z2,z2)
N=add(scale(z4,500),scale(z2,180))
u25=add(scale(w2,-1500),scale(one,9),scale(y,16))
v25=add(scale(w2,2000),scale(one,-12),scale(y,12))
c=add(scale(w2,200),scale(one,2)); d=add(scale(w2,-100),scale(one,3))
raw={
0:(add(scale(z2,20),scale(z,-6)),add(scale(z2,10),scale(z,12))),
5:(add(scale(z2,20),scale(z,-4),scale(one,2)),add(scale(z2,10),scale(z,8),one)),
17:(add(scale(z2,20),scale(one,4)),add(scale(z2,10),one)),
18:(add(scale(z2,20),scale(one,3)),add(scale(z2,10),scale(one,3))),
26:(add(scale(z2,20),scale(one,5)),add(scale(z2,10),scale(one,-1))),
29:(add(scale(z2,20),scale(one,2)),add(scale(z2,10),scale(one,5))),
1:(add(scale(w4,20000),scale(w2,280)),add(scale(w4,10000),scale(w2,-360),scale(one,-1))),
16:(add(scale(mul(w3,y),1400),scale(w2,-40),scale(one,-4)),
    add(scale(mul(w3,y),200),scale(mul(w,y),20),scale(w2,280)))
}
for j,(u,v) in raw.items():
    assert add(mul(u,u),mul(v,v),scale(N,-1),scale(one,-j))=={}
u=add(mul(u25,c),scale(mul(v25,d),-1))
v=add(mul(u25,d),mul(v25,c))
assert add(mul(u,u),mul(v,v),scale(N,-625),scale(one,-625*13))=={}

# Divisions by25 occur only in the last identity; n/2 is even.
assert A%25==24 and E%4==S%4==0
assert matrix(2,25)[0]==1
assert set(raw)|{13} =={0,1,5,13,16,17,18,26,29}
print('PASS 9 formal identities in quotient ring; denominators25 integral')
print('PASS47negative gates:24periodic+9dyadic+14small-prime')
print('PASS exact e73 residue 17108403 modulo 18139081')
print('Edigits',len(str(E)),'Sdigits',len(str(S)),'e73modulus',4259**2)
