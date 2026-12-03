#!/usr/bin/env python3
from ast import Assign, Name, literal_eval, parse
from hashlib import sha256
from math import gcd, isqrt, lcm, prod
from pathlib import Path
from runpy import run_path

root = Path(__file__).resolve().parent
def pin(name, digest):
    path = root / name
    assert sha256(path.read_bytes()).hexdigest() == digest
    return path

src = run_path(str(pin("h91_first_joint_odd_veto.py",
    "d7a0c4783c59624f41eaf118a20f02a7b39c51389a949a92c0df725ba9f2754c")))
origin = pin("h91_crossphase.py",
    "5a1e64ef53410a871eaf9620fff63d2d1a570e44048910364d309854cf57fa70")
old = {x.targets[0].id: literal_eval(x.value) for x in parse(origin.read_bytes()).body
       if isinstance(x,Assign) and isinstance(x.targets[0],Name)
       and x.targets[0].id in {"E","S","BASE"}}
E,S,pell,W = (src[k] for k in ("E","S","pell","W"))
assert (E,S,src["GAMMA"]) == (old["E"],old["S"],old["BASE"])
src["frozen_controls"]()

t0 = 64631324164245514393583497656027420890866667
T0 = 280022543739129545452861894442299335787885807
Q = 1621*(10079*1439*90227)**2
A,B = E+S*t0,S*T0
g = gcd(A,B)
a,b = A//g,B//g
assert g == 600836544 == 2**6*3**2*7*11*19*23*31
assert gcd(a,b)==1 and b%2==1 and b%225==b%29==0
for p,e,v in ((10079,2,6247),(1439,2,1006),(90227,2,79139),(1621,1,1224)):
    m=p**(e+1)
    assert pell(B,m)==(1,0) and W(pell(A,m)[1])%m==p**e*v
assert pell(B,88)==(1,0) and W(pell(A,88)[1])*pow(Q,-1,88)%88==9

# All listed factors are checked by trial division or an exact order test.
nr = 92632277360338163107329757415672274896573
np = 143148005035091698541974677138829
n1 = 181808667789478831
n2 = 701705907034763228146934691857
q29 = 55636840131017859959776540739198467327049644272487588613
cert = {
    953601422056099:(256189,85889),
    531247007097761249:(10672047413,),
    n1:(895757,6827), n2:(n1,), np:(n2,), q29:(nr,),
}

def pairpow(base, k, m, D):
    def mul(x,y):
        a,b=x
        c,d=y
        return (a*c+D*b*d)%m,(a*d+b*c)%m
    z=(1,0)
    while k:
        if k&1: z=mul(z,base)
        k>>=1
        base=mul(base,base)
    return z

def prime(n):
    if n == nr:
        # Norm-one torus certificate in (Z/n)[sqrt(2)].
        assert prime(np) and (np-1)**2>n and (n+1)%np==0 and n%2
        assert pairpow((-3,-2),n+1,n,2)==(1,0)
        x,y=pairpow((-3,-2),(n+1)//np,n,2)
        assert gcd((x-1)**2-2*y*y,n)==1
        return True
    if n in cert:
        qs=cert[n]
        f=prod(qs)
        assert len(set(qs))==len(qs) and (n-1)%f==0 and f*f>n
        assert all(prime(q) for q in qs) and pow(2,n-1,n)==1
        assert all(gcd(pow(2,(n-1)//q,n)-1,n)==1 for q in qs)
        return True
    assert n<10**11
    return n>1 and all(n%d for d in range(2,isqrt(n)+1))

factors = {
    3:(113,433), 5:(5,5,96455561), 9:(2341,51133009229),
    15:(179,719,2671,2971,5818081),
    25:(5,5,33851,197167001,953601422056099,531247007097761249),
    29:(8898478957,q29),
}
# Coefficients in Z[Y]/(Y^2+356Y+49284), constant first.
D = [(2,0),(0,1)]
for _ in range(1,14):
    x,y=D[-1]
    c,d=D[-2]
    D.append((-49284*y-c,x-356*y-d))
for m,fs in factors.items():
    assert all(prime(p) for p in fs)
    x=1+sum(z[0] for z in D[1:(m+1)//2])
    y=sum(z[1] for z in D[1:(m+1)//2])
    norm=x*x-356*x*y+49284*y*y
    assert norm==prod(prod(fs1) for d,fs1 in factors.items() if m%d==0)

def chi(p):
    v=pow(250,(p-1)//2,p)
    assert v in (1,p-1)
    return 1 if v==1 else -1

assert all(p%4==1 for m in (3,5,9,29) for p in factors[m])
assert all((p-chi(p))%27 for p in factors[15] if p%4==3)
assert all((p-chi(p))%125 for p in factors[25] if p%4==3)
assert pairpow((3,1),10,10**10,10)==(39480499,12484830)

# Previously certified physical primes. No new orbit rows are searched.
controls=((151,5,1,78),(163,9,1,53),(751,25,1,225),(811,29,1,140),
          (25799,1,12899,5),(51599,1,25799,5))
L=lcm(*(f for _,_,f,_ in controls))
u=-a*pow(b,-1,L)%L
assert (u,L)==(131842838,332781301)
for p,m,f,v in controls:
    d=m*f
    assert prime(p) and p%4==3 and gcd(p,Q)==1
    assert pell(g*d,p)==(1,0)
    for q in (5,3,29,12899,25799):
        if d%q==0:
            assert prime(q) and pell(g*(d//q),p)!=(1,0)
    assert gcd(b,f)==1 and all(m%q!=0 or b%q==0 for q in (3,5,29))
    assert pell(B*L,p)==(1,0) and W(pell(A+B*u,p)[1])%p==v

bad=263049410
for p,unit in ((25799,3379),(51599,698)):
    assert W(pell(A+B*bad,p*p)[1])%(p*p)==p*unit

print("Projected tame orders 1,3,5,9,15,25,29 cannot support a full finite cover")
print("Actual survivor class",u,L,"and matched clock odd-depth control",bad)
