from ast import Assign, Constant, Dict, List, Name, Tuple, literal_eval, parse
from math import gcd, isqrt
from pathlib import Path

def literals(path, names):
    vals = {}
    for node in parse(Path(path).read_text()).body:
        if isinstance(node, Assign) and len(node.targets) == 1:
            target = node.targets[0]
            if isinstance(target, Name) and target.id in names:
                value = node.value
                if isinstance(value, (Constant, Dict, List, Tuple)):
                    vals[target.id] = literal_eval(value)
                else:
                    assert isinstance(value.func, Name) and value.func.id == "dict"
                    vals[target.id] = dict(literal_eval(value.args[0]))
    assert vals.keys() == names
    return vals

base = literals("sources/pr-1489/verify.py", {"R", "M"})
r, m = base["R"], base["M"]
b = 39480499
c = 2496966
assert b*b-250*c*c == 1 and b > 1000
assert m % 13 == 0 and 2*r % 13 == 4

def mul(a, b, q):
    return tuple(sum(a[2*i+k] * b[2*k+j] for k in range(2)) % q
                 for i in range(2) for j in range(2))

def beta(e, q):
    bmat = (b, 250*c, c, b)
    out = (1, 0, 0, 1)
    for bit in bin(e)[2:]:
        out = mul(out, out, q)
        if bit == "1":
            out = mul(out, bmat, q)
    return out

def w_at(k, q):
    z = beta(2*(r+m*k), q)[2]
    return (100*z**4 + 36*z*z + 5) % q

def trace(k, q):
    mat = beta(4*(r+m*k), q)
    return (mat[0]+mat[3]) % q

def prime(p):
    return p > 1 and all(p % j for j in range(2, isqrt(p)+1))

def order_of(e, p, multiple, prime_divisors):
    ident = (1, 0, 0, 1)
    assert beta(e*multiple, p) == ident
    for factor in prime_divisors:
        assert prime(factor) and multiple % factor == 0
        assert beta(e*(multiple//factor),p) != ident
    assert all(multiple % j or j in prime_divisors
               for j in range(2, multiple+1) if prime(j))
    return multiple

# Q from w=2+1000*z^2 and W, via direct substitution coefficients.
sum_roots, product_roots = -356, 49284
assert (1000**2, 1000*(4-sum_roots), 4-2*sum_roots+product_roots) == (1000000, 360000, 50000)
cross = (1, -product_roots, sum_roots**2-2*product_roots-4)
same = (1, 2*(product_roots+2)-sum_roots**2, (product_roots+2)**2-2*sum_roots**2)
assert cross == (1,-49284,28164) and same == (1,-28164,2428856324)
assert all(0 < z < -y*10**6 and 0 < -y < 10**6 for _,y,z in (cross,same))
print("gap polynomials", cross, same)

for p,k,j,units in [(839,36,55,(397,542)),(25799,3794,11195,(25515,603))]:
    assert prime(p) and p%4 == 3
    u,v=trace(k,p),trace(j,p)
    assert (u*u-sum_roots*u+product_roots)%p == (v*v-sum_roots*v+product_roots)%p == 0
    mat=beta(4*m*(j-k),p)
    q=(mat[0]+mat[3])%p
    a,beta_coef,z = same if u==v else cross
    assert (a*q*q+beta_coef*q+z)%p==0
    assert tuple(w_at(n,p*p)//p for n in (k,j))==units
    assert all(w_at(n,p)==0 for n in (k,j))
    print("gap control",p,k,j,(u,v),q,units)

p=6163
assert prime(p) and p%4==3 and pow(5,(p-1)//2,p)==p-1
assert order_of(4,p,1027,(13,79))==1027
assert order_of(2*m,p,79,(79,))==order_of(4*m,p,79,(79,))
assert gcd(m,1027)==13
assert [k for k in range(79) if w_at(k,p)==0]==[8]
assert 64**2<=p<2*64**2 and 64<79<=128
base_unit=w_at(8,p*p)//p
slope=(w_at(8+79,p*p)//p-base_unit)%p
assert (-base_unit*pow(slope,-1,p))%p==5741
assert w_at(8,p*p)==p*5130
assert 8+79*5741==453547 and w_at(453547,p**3)==p*p*1782
print("6163 singleton",1027,79,8,"affine lift",base_unit,slope,5741,"units",5130,1782)

# N(a+b*sqrt(-11)) and its use over the quadratic extension by sqrt(10).
def gmul(a,b):
    return (a[0]*b[0]-11*a[1]*b[1],a[0]*b[1]+a[1]*b[0])

def norm(a):
    return gmul(a,(a[0],-a[1]))[0]

radicands=((-176,40),(-180,40))
prod_ab=gmul(*radicands)
assert (sum(a[0] for a in radicands),prod_ab) == (-356,(14080,-14240))
signed=[(sgn*a,sgn*b) for a,b in (*radicands,prod_ab) for sgn in (-1,1)]
norms=[norm(g) for g in signed]
assert norms==[48576,48576,50000,50000,2428800000,2428800000]
assert all(isqrt(n)**2!=n for n in norms)
# If -1 is square after adjoining sqrt(10), then -1 or -1/10 is square in Q(sqrt(-11)).
# Their real part forces the root to be pure imaginary, requiring a rational sqrt(1/11) or sqrt(1/110).
assert all(isqrt(n)**2!=n for n in (11,110))
print("all seven nontrivial squareclasses screened; s+2 subnorm",norm((180,-40)))

v=literals("sources/pr-1436/verify.py", {"R","M","K0","A","bans"})
assert (v["R"],v["M"])==(r,m) and len(v["bans"])==22
p=5483
assert prime(p) and p%4==3
assert order_of(2*m,p,2741,(2741,))==2741
assert [k for k in range(2741) if w_at(k,p)==0]==[2,2610]
for u,e,unit in [(274,1,2678),(4895700,2,4491)]:
    k=v["K0"]+v["A"]*u
    assert k%2741==2
    assert all(u%p0!=ban for p0,ban in v["bans"].items())
    assert w_at(k,p**(e+1))==p**e*unit
    assert (10*w_at(k,4259**2)+23)%4259**2==4259*4017
    print("5483 guard",u,e,unit,"preserves 22 bans and e73")
