"""Independent controls of actual endpoints, local normalization, and Pell characters."""
import ast
from fractions import Fraction
from hashlib import sha256
from math import gcd,isqrt,lcm,prod
from pathlib import Path

root=Path(__file__).resolve().parent

# Gaussian enumeration distinguishes a real finite endpoint from a main term.
squares={i*i for i in range(571)}
two={a+b for a in squares for b in squares if a+b<325000}
for r,z,want in [(71,1,(16,0)),(179,2,(13,-1))]:
    tests=[u for u in range(400,900) if u%3==z and u%7==2]
    hits=[u for u in tests if r+216*u-206 in two]
    assert len(tests)==24 and (len(hits),sum((-1)**u for u in hits))==want
for j in range(1,11):
    H=2**j
    assert pow(5,H,8*H)==1+4*H and pow(5,2*H,8*H)==1
    for r in (71,179):
        for g in (1,81,3969,81*121):
            y=(r-206)%8
            u=((g*y+206-r)//8)*pow(27,-1,H)%H
            v=((g*(y+4*H)+206-r)//8)*pow(27,-1,H)%H
            assert (u-v)%H==H//2
    assert all((k*H)%(2*H)==(H if k%2 else 0) for k in range(2*H))
    assert all(k not in (0,H) for k in range(1,2*H,2))
print("dyadic exact signs and real endpoint controls")


def trial(n):
    if n<2: return False
    if n%2==0: return n==2
    return all(n%d for d in range(3,isqrt(n)+1,2))


Psmall=[p for p in range(3,570,4) if trial(p)]
def inert_square(n):
    f=1
    for p in Psmall:
        if n%p==0:
            k=0
            while n%p==0:
                n//=p
                k+=1
            assert not k%2
            f*=p**(k//2)
    assert n%4!=3
    return f

for r,want in ((71,(48,40,8,37)),(179,(50,43,7,43))):
    tallies=[0]*4
    for u in range(1000,1500):
        v,w=r+216*u-206,r+216*u-74674
        if v in two and w in two:
            f,g=inert_square(v),inert_square(w)
            tallies[0]+=1
            tallies[1]+=max(f,g)<=9
            tallies[2]+=max(f,g)>9
            tallies[3]+=(f,g)==(9,1)
            for z in (v,w):
                assert z>0
    assert tuple(tallies)==want

# Under v_3>=3 the positive-density parity condition has mass 1/4.
# On a double-zero slice, the unit witness in a common mod-81 branch
# covers at least 1/9 of the original mod-27 slice.
assert sum(Fraction(2,3**(e+1)) for e in range(1,24,2))+Fraction(1,4*3**24)==Fraction(1,4)
for h in range(27):
    units={u for u in range(3) if u%3 and (u-h)%3}
    assert len(units)==(2 if h%3==0 else 1)
print("actual square-tail splits and minimum double-zero local mass")


src=ast.parse((root/"sources/1785/verify.py").read_text())
ES={n.targets[0].id:ast.literal_eval(n.value) for n in src.body
    if isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name)
    and n.targets[0].id in {"E","S"}}
E,S=ES["E"],ES["S"]
d=gcd(E,S)
assert d==600836544


def pell(e,q):
    a,b=1,0
    for bit in bin(e)[2:]:
        a,b=(a*a+10*b*b)%q,2*a*b%q
        if bit=="1":
            a,b=(39480499*a+124848300*b)%q,(12484830*a+39480499*b)%q
    return a,b*pow(5,-1,q)%q if gcd(q,5)==1 else b


def original(e,q):
    # Read the sqrt(250) coordinate directly even when 5 is not a unit.
    def mul(x,y):
        a,b=x;c,d=y
        return (a*c+250*b*d)%q,(a*d+b*c)%q
    base=(39480499,2496966)
    a=(1,0)
    for bit in bin(e)[2:]:
        a=mul(a,a)
        if bit=="1":
            a=mul(a,base)
    return a


panel=[p for p in range(2,65001) if trial(p)]
def val(p):
    k,q=0,p
    while original(d,q)[1]==0:
        k+=1
        q*=p
    return k
powers={p:val(p) for p in panel}
B=prod(p**k for p,k in powers.items() if k)
assert (sum(k>0 for k in powers.values()),B.bit_length())==(274,3311)
assert sha256(str(B).encode()).hexdigest()=="6e98d5e30fd6c1d5630bb6c6e6407eee35fb0715ff3755580a15cb3f5c5e381b"
p1,p2,p3=73589,1210397,76934989
assert all(trial(p) and val(p)==1 for p in (p1,p2,p3))
F=B*p1*p2
def C(q):
    z,r=divmod(original(d,F*q)[1],F)
    assert r==0
    return z
def leg(a,p):
    v=pow(a,(p-1)//2,p)
    return -1 if v==p-1 else v
assert powers[5]==0 and C(5)==4
assert gcd(C(p1),p1)==gcd(C(p2),p2)==1
assert (leg(5,p1),leg(5,p2))==(1,-1)
for h,sig in ((12589,(1,-1,1)),(58789,(1,1,1))):
    assert trial(h) and h%440==269
    assert (leg(h,p1),leg(h,p2),leg(C(h),h))==sig


def factor(n):
    f={}
    for p in panel:
        if p*p>n:
            break
        while n%p==0:
            f[p]=f.get(p,0)+1
            n//=p
    if n>1:
        f[n]=f.get(n,0)+1
    return f


def order(p):
    n=p-leg(10,p)
    assert pell(n,p)==(1,0)
    for q in factor(n):
        while n%q==0 and pell(n//q,p)==(1,0):
            n//=q
    return n


real=[p for p in panel if p%4==3]
possible=[p for p in real if p!=11 and leg(-11,p)==1]
L=lcm(*(order(p) for p in possible))
keep=prod(p**k for p,k in factor(L).items() if (S//d)%p==0)
off=L//keep
a=(E%keep)*off*pow(off,-1,keep)%L
g=gcd(S,L)
assert (a-E)%g==0
t=(a-E)//g*pow(S//g,-1,L//g)%(L//g)
e=E+S*t
W=lambda z:100*z**4+36*z*z+5
assert (len(possible),t.bit_length())==(1636,5589)
assert W(original(e,440)[1])%440==269
assert all(W(pell(e,p)[1])%p for p in real)
assert (10*W(pell(e,4259**2)[1])+23)%4259**2==4259*4017
print("three exact characters; actual full inert panel",len(real),"and synchronized phase bits",t.bit_length())

