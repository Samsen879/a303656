from fractions import Fraction as Q
import warnings
import sympy as S
from sympy.utilities.exceptions import SymPyDeprecationWarning
warnings.filterwarnings("ignore", category=SymPyDeprecationWarning)

R = 118536220448448324881040462661376648365814827955343742729008547426606854213992029455971221942850
M = 197610034105217857451706326510187516317533805946797985624389579928079576190362591495983225792027600
beta = (9,4)

def mul(a,b,p):
    y,w = a
    u,v = b
    return (y*u+5*w*v)%p,(y*v+w*u)%p

def power(n,p):
    a,b = (1,0),beta
    while n:
        if n&1:
            a = mul(a,b,p)
        b = mul(b,b,p)
        n //= 2
    return a

def literal(q):
    z = power(R,q)[1]*pow(5,-1,q)%q
    return (500*z**4+180*z*z)%q

# All original negative gates and the extra literal shift obstructions.
ps = [4259,167,103,179,7,23,479,419,19,3,31,463,7,887,3,11,67,3,59,7,
      163,431,439,3,19,283,3,907,499,1439,23,1319,3,7,359,3,11,1907,787,7]
dyadic = {24,27,28,30,31,38,39,43,44}
odd = [(2,73),(1,1),(1,8)]+[(1,x) for x in (32,34,36,37,40,41,42)]
odd += [(2,x) for x in range(-31,90,4) if x!=73]
assert len(odd)==len(set(odd))==len(ps)==40
assert 0<R<M and R%4==2 and M%4==0 and beta[0]**2-5*beta[1]**2==1
assert power(R,100)==power(M,100)==(1,0)
assert power(R//2,25)==(24,0) and power(M//2,25)==(1,0)
assert all((x//(x&-x))%4==3 and 4*(x&-x)<=64 for x in dyadic)
for (c,o),p in zip(odd,ps):
    q = p*p
    assert S.isprime(p) and p%4==3 and power(M,q)==(1,0)
    v = (c*literal(q)+o)%q
    assert v and v%p==0
    if (c,o)==(2,73):
        assert p==4259 and v==p*4017
literal_bad = dyadic|{o for c,o in odd if c==1}
for p,L in [(3,[3,6,12,15,21,33]),(7,[13,20]),(11,[11,22])]:
    q = p*p
    assert power(M,q)==(1,0)
    for o in L:
        v = (literal(q)+o)%q
        assert v and v%p==0
        literal_bad.add(o)
assert len(literal_bad)==28

s = S.symbols("s")
N = 4*s*(1+5*s*s)
H = 5*(1-5*s*s)**2

def factors(o):
    F = S.Poly(500*N**4+180*N*N*H*H+o*H**4,s,domain=S.QQ)
    ans = []
    for f,e in F.factor_list()[1]:
        if e%2 and len(f.set_domain(S.QQ_I).factor_list()[1])==1:
            assert f.gcd(S.Poly(H,s,domain=S.QQ)).degree()==0
            ans.append(f.clear_denoms()[1].set_domain(S.ZZ).primitive()[1])
    assert sorted(f.degree() for f in ans)==([8,8] if o==9 else [16])
    return ans

def hit(p):
    start = power(R//2,p)
    a,b = start,power(M//2,p)
    seen = set()
    while True:
        y,w = a
        z = p if (y+1)%p==0 else w*pow(y+1,-1,p)%p  # p denotes infinity
        if z in (0,p):
            seen.update((0,p))
        else:
            d = pow(5*z,-1,p)
            seen.update((z,-z%p,d,-d%p))
        a = mul(a,b,p)
        if a==start:
            return seen

def remnorm(G,b,c,p):
    # g mod X^2+bX+c is u+vX. Return its norm in that quadratic algebra.
    u,v = 0,0
    for g in G:
        u,v = (g-c*v)%p,(u-b*v)%p
    return (u*u-b*u*v+c*v*v)%p

def candidates(fs,p,hs):
    ff = [f.set_modulus(p) for f in fs]
    assert all(f.degree()==g.degree() and g.gcd(g.diff()).degree()==0
               for f,g in zip(fs,ff))
    fac = [g.monic() for f in ff for g,e in f.factor_list()[1]]
    data = [(g.degree(),[int(t)%p for t in g.all_coeffs()]) for g in fac]
    qr = {x*x%p for x in range(p)}
    nu = next(x for x in range(1,p) if x not in qr)
    out = []
    for A in (1,nu):
        scales = [pow(-A,d,p) for d,G in data]
        for b in range(p):
            for c in range(p):
                if not any((A*(x*x+b*x+c) if x<p else A)%p in qr
                           for x in hs):
                    continue
                if all(k*remnorm(G,b,c,p)%p in qr
                       for k,(d,G) in zip(scales,data)):
                    out.append((A,A*b%p,A*c%p))
        for c in range(p):
            if any((A*(x+c) if x<p else 0)%p in qr for x in hs) and all(
                    pow(A,g.degree(),p)*int(g.eval(-c))%p in qr for g in fac):
                out.append((0,A,A*c%p))
        if any((A if x<p else 0) in qr for x in hs) and all(
                pow(-A,g.degree(),p) in qr for g in fac):
            out.append((0,0,A))
    return out

def exceptional_content(fs):
    sets = [set(S.factorint(abs(int(f.LC()*f.discriminant())))) for f in fs]
    out = set()
    for p in set.intersection(*sets):
        simple = set()
        for f in fs:
            for g,e in f.set_modulus(p).factor_list()[1]:
                if e==1:
                    simple.add(tuple(g.monic().all_coeffs()))
        if sum(len(g)-1 for g in simple)<=2:
            out.add(p)
    return sorted(out)

data = [(2,11,2,2),(7,109,110,1),(9,7,12,1),(10,11,2,2),(14,43,4,2),
        (19,83,4,2),(23,7,12,1),(25,19,24,1),(35,11,2,2)]
assert {o for o,_,_,_ in data}==set(range(45))-literal_bad-{0,4,5,16,17,18,26,29}
for o,p,count,e0 in data:
    assert S.isprime(p)
    fs = factors(o)
    L = candidates(fs,p,hit(p))
    assert len(L)==count and all((b*b-4*a*c)%p==0 for a,b,c in L)
    if e0==2:
        assert p%4==3 and all(pow(a or c,(p-1)//2,p)==p-1 for a,b,c in L)
    print(o,p,e0,len(L),exceptional_content(fs))

# D=77^2-56(s-h0)^2, h0 the canonical literal half-parameter.
f, = factors(2)
assert hit(11)=={0,11} and power(R//2,11)==(1,0)
assert f.eval(0)%11!=0 and 56%11==1 and 77%11==0
assert all(x<7 for x in hit(7))
fq = f.set_modulus(7)
assert fq.degree()==16 and fq.gcd(fq.diff()).degree()==0
assert sorted((g.degree(),e) for g,e in fq.factor_list()[1])==[(2,1)]*8
assert 56%7==77%7==0 and 56%49!=0

# Existing positive identities. Polynomial differences have degree <=4.
def norm(x,y):
    return x*x+y*y

def t(z):
    return 500*z**4+180*z*z

for z in range(5):
    x,y = 20*z*z,10*z*z
    pairs = [(x-6*z,y+12*z),(x-4*z+2,y+8*z+1),(x+4,y+1),
             (x+3,y+3),(x+5,y-1),(x+2,y+5)]
    assert [norm(*v)-t(z) for v in pairs]==[0,5,17,18,26,29]
    assert 4*(1+5*z*z)*(4+25*z*z)==t(z)+16
u,w,v = (10,20),(Q(4,5),Q(8,5)),(Q(-4,5),Q(2,5))
def dot(a,b):
    return sum(x*y for x,y in zip(a,b))
assert dot(u,u)==500 and dot(u,v)==dot(w,v)==0
assert 2*dot(u,w)+125*dot(v,v)==180 and dot(w,w)+dot(v,v)==4
for y in range(5):
    a,b = Q(-6*y*y+16*y+15,25),Q(-8*y*y-12*y+20,25)
    assert norm(a,b)==Q((2*y*y-1)**2+24,25)
assert (-6+16+15)%25==(-8-12+20)%25==0
print("literal eight positives, 47 negatives, e73 =",4259*4017)
