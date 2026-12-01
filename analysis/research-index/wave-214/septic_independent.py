"""Independent literal gcd, branch and finite-precision truncation tests."""
from math import gcd
from pathlib import Path
from sympy import Poly, Symbol, discriminant

source = Path("sources/2029/rank7_theta_trace_corestriction.py")
ns = {}
exec(source.read_text().split("assert sha256")[0], ns)
t, G, J = (ns[name] for name in ("t","G","J"))
x = Symbol("x")
Jx = sum(c*(x-t)**i for i,c in enumerate(J))
g = sum(c*x**i for i,c in enumerate(G))
assert t>1 and all(c>0 for c in J) and G[0]>0
assert gcd(G[0],t**7-1)==3
assert g.subs(x,t)>0

for p,want in ((2,[8,19]),(3,[6]),(5,[10,17]),(7,[1,2,3,20])):
    gp,jp=Poly(g,x,modulus=p),Poly(Jx*(x-t),x,modulus=p)
    branches=[f.degree() for f,m in gp.factor_list()[1]
              if m==1 and f.gcd(jp).degree()==0]
    assert sorted(branches)==want
    print("simple branch degrees",p,want)

N=t**27-t**20+G[0]
scale=441*39929
C,rem=divmod(N,scale)
derivative=27*t**26-20*t**19
disc=int(discriminant(g,x))
assert abs(disc)==abs(G[0]**19*(27**27*G[0]**7-7**7*20**20))
assert rem==0 and C%2 and C.bit_length()==832
assert gcd(C,scale*disc*derivative)==1 and 28*t**6*2**682<C

def val(a,p):
    assert a
    k=0
    while a%p==0:
        a//=p
        k+=1
    return k

def eval_g(a):
    return a**27-a**20+G[0]

def lift(seed, modulus_prime, depth, fun):
    root,step=seed,modulus_prime
    for _ in range(1,depth):
        options=[root+j*step for j in range(modulus_prime)
                 if fun(root+j*step)%(step*modulus_prime)==0]
        assert len(options)==1
        root=options[0]
        step*=modulus_prime
    return root

p=7
gam=lift(t%p,p,9,eval_g)
assert val(t-gam,p)==val(N,p)==2 and val(C,p)==0
assert (gam-t)//p**2%p==1
B=(x**4+3*x**3+2*x**2+2*x+1)*(x-t-147)
for R,want in ((1+49*x*x,(2,2,0)),((x-t)**2+49,(4,4,2))):
    P=Poly(B*R,x)
    v=(int(P.eval(t)),int(-P.eval(gam)),int(P.diff().eval(t)))
    got=tuple(val(z,p) for z in v)
    assert got==want
    assert tuple(z//7**k%7 for z,k in zip(v,got))==(2,1,4)
    print("literal derivative valuations",got)

# Construct local polynomial identities with nontrivial W variation and G'(0).
# G=(X+p^e)(X+2), Q=p^k, W=p^((e+k)/2)+X.
count=0
for p in (3,7,11):
    for e in range(1,10):
        for k in range(e+1):
            if (e+k)%2: continue
            count+=1
            r=(e+k)//2
            gp=Poly((x+p**e)*(x+2),x)
            s=p**r
            w=Poly(s+x,x)
            P=gp*p**k-w*w
            assert P.eval(0)==s*s and -P.eval(-p**e)==w.eval(-p**e)**2
            d=int(P.diff().eval(0))
            assert min(e,val(d,p))==k
            if k<e:
                m=p**((e-k)//2)
                assert pow(d//p**k,-1,m)==pow(int(gp.diff().eval(0)),-1,m)
assert count==87
print(count,"truncation identities, including saturated branches")
