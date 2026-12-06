from hashlib import sha256
from math import gcd, isqrt, prod
from pathlib import Path
from sys import argv

src = Path(argv[1]).read_bytes()
assert sha256(src).hexdigest() == (
 "55bd0bbf2a13a3d2b9efd4b2ab98aa3e586befbc31dc2d06f91d9609af54b3ae")
prefix, mark, _ = src.decode().partition("\nmods = (32,13,73,53)\n")
assert mark
old = {}
exec(compile(prefix,argv[1],"exec"),old)
for name in "F E I A B C G S L H R V d e packets phi exact row read products".split():
    globals()[name] = old[name]

P,Q = F[-2:]

def arms(f,g):
    assert packets.count((f*g,1)) == 1
    stock = [v for v in packets if v != (f*g,1)]
    return products(stock[:16]),sorted(products(stock[16:]))

X,Y = arms(919,123343105382171675857)
a = exact(G,Q)*P*73*919*X[2729]*Y[56484]
b = exact(A,a)
def hsh(u):
    return sha256(format(u,"x").encode()).hexdigest()
assert hsh(a) == "1d1ff6baa81f587350b4f9854538cd85cf5afeeab13105ad605579b7c40095ae"
m = 69768
assert 2*A == 3**22610*(3**m-1)

def support(n):
    assert m%n==0
    z = phi(n)
    markers = n*2*3*13*73*P*Q
    while (g:=gcd(z,markers))!=1:
        z//=g
    r = m//n
    return z*gcd(r,pow(z,m.bit_length(),r))

def norm_interval(orders):
    cs = [support(n) for n in orders]
    assert all(gcd(x,y)==1 for i,x in enumerate(cs) for y in cs[:i])
    ac = prod(gcd(a,c) for c in cs)
    bc = prod(gcd(b,c) for c in cs)
    top = a*bc
    assert top%(ac*bc)==0
    return -(-top//H),top//L,ac,bc

q = 3302353
assert all(q%r for r in range(2,isqrt(q)+1))
assert pow(3,152,q)==1
assert all(pow(3,152//r,q)!=1 for r in (2,19))
assert b%q==0 and b%(q*q) and a%q and support(152)%q==0
lo,hi,ac,bc = norm_interval((152,306))
assert (lo,hi,ac)==(19,48,919)
assert hsh(bc)=="529a0149191b2ce44ff4a7eef544249b1bc07bd9d1691e530ea5e1a6b57cbd3f"
assert 1<lo<=hi<min(152+1,306+1)

lo,hi,ac,bc = norm_interval((9,54,456))
assert (lo,hi,ac)==(1,2,19927) and (ac*bc)%2
aa,bb = a*bc,exact(b,bc)                 # the unique D=1
assert aa*bb==A and d*e==S and L<=aa<=H and bb%13==8*e%13
x = exact(3*bb+2*e-13*(3*aa+2*d),26)
y = exact(-2*bb+3*e-13*(-2*aa+3*d),26)
U = B+2*(x*x+y*y)
t,v = 2*x+3*aa+2*d,2*y-2*aa+3*d
assert (3*t-2*v,2*t+3*v)==(bb,e)
norms = (x*x+y*y,(x+3*aa)**2+(y-2*aa)**2,
         (x+2*d)**2+(y+3*d)**2,
         (x+3*aa+2*d)**2+(y-2*aa+3*d)**2)
assert tuple(2*n for n in norms)==(U-B,U-C,U+C,U+B)
assert 26*U==169*aa*aa+bb*bb+R and B<U<=V
assert (U%2**32,U%64,U%3)==(1002727851,43,2)
assert all((U*U-pow(3,t,p))%p for p in I for t in E)
assert tuple(p for j,p in enumerate(F,1) if row(U,j,p))==()

def fq(w,p):
    return exact(pow(w,p-1,p*p)-1,p)%p

# Return None for a base whose entire fibre fails.
def lift_exclusions(Gfun,p,h,xi,targets,matched):
    modulus = p*p
    g0 = Gfun(xi)%modulus
    if any((g0%p==v%p)!=flag for v,flag in zip(targets,matched)):
        return None
    slope = exact((Gfun(xi+p)-g0)%modulus,p)
    if not slope:
        return None if any(v%modulus==g0 for v in targets) else set()
    return {
        (fq(xi,p)-exact((v-g0)%modulus,p)*pow(slope*xi,-1,p))
        *pow(h,-1,p)%p
        for v,flag in zip(targets,matched) if flag
    }

X,Y = arms(229,453762754059541)
D = X[23532]*Y[118467]
K = exact(G,Q)*P*73*229
J = exact(A,K)
U,ok,bad = read(K*D)
assert (U%2**32,U%13**4,ok,bad)==(4134023259,5762,(29,53,P),())
assert hsh(U)=="b02e0ad24486c4453c0e523cb87d49fb2244ca4d5286c40a9bf42f286ac8a8cf"

p = P
modulus = p*p
j = F.index(p)+1
def raw(s):
    return (169*K*K*s+J*J*pow(s,-1,modulus)+R)*pow(26,-1,modulus)%modulus
Gfun = lambda s: raw(s)**2%modulus
targets = [pow(3,t,modulus) for t in E]
matched = [bool((i&j).bit_count()%2) for i in range(1,len(E)+1)]
xi = D*D%p
excluded = lift_exclusions(Gfun,p,2,xi,targets,matched)
assert (xi,fq(D,p),U%modulus)==(142067,477122,908818430489)
assert excluded=={114754,128768,576343,596079}
assert fq(D,p) not in excluded and raw(D*D)==U%modulus
Dlocal = 433793507134
assert Dlocal%p==D%p and fq(Dlocal,p)==114754
assert raw(Dlocal*Dlocal)==617323948795
assert not row(raw(Dlocal*Dlocal),j,p)
print("complete order-class bounds and authentic square-level row verified")
