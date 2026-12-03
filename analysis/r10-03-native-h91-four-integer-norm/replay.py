#!/usr/bin/env python3
"""Independent R10-03 core replay. Standard library only."""
from ast import Assign, Name, Tuple, literal_eval, parse
from fractions import Fraction
from hashlib import sha1, sha256
from math import gcd, isqrt, lcm
from pathlib import Path

root = Path(__file__).resolve().parent / "inputs"
PINS = {
    "h91_first_joint_odd_veto.py": (
        "62db55876adee42d0aeea6c4d6c241c918a733d0",
        "d7a0c4783c59624f41eaf118a20f02a7b39c51389a949a92c0df725ba9f2754c"),
    "h91_even_branch_rational_norm_obstruction.py": (
        "951a22d425493534e33884ab918b00df262d1545",
        "133203fd47861c1ea4b8e73fabd19018374b3acd50e7edcce99cce88ce69ec7a"),
}

def exact_inputs(name, wanted):
    raw = (root / name).read_bytes()
    assert (sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest(),
            sha256(raw).hexdigest()) == PINS[name]
    result = {}
    for node in parse(raw).body:
        if not isinstance(node, Assign) or len(node.targets) != 1:
            continue
        target = node.targets[0]
        fields = target.elts if isinstance(target, Tuple) else (target,)
        if any(not isinstance(field, Name) for field in fields):
            continue
        keys = tuple(field.id for field in fields)
        if all(key in wanted for key in keys):
            value = literal_eval(node.value)
            values = value if isinstance(target, Tuple) else (value,)
            result.update(zip(keys, values))
    assert set(result) == set(wanted)
    return result

frozen = exact_inputs("h91_first_joint_odd_veto.py", ("E","S","GAMMA"))
locked = exact_inputs("h91_even_branch_rational_norm_obstruction.py",
                      ("t0","step","P","Q","r","k"))
E,S,gamma = (frozen[key] for key in ("E","S","GAMMA"))
t0,step = (locked[key] for key in ("t0","step"))
assert (t0,step) == (64631324164245514393583497656027420890866667,
                    280022543739129545452861894442299335787885807)
assert E > 0 and S > 0 and E%2 == S%2 == 0
assert gamma == (39480499,2496966) and gamma[0]**2-250*gamma[1]**2 == 1
P,Q,r,k = (locked[key] for key in ("P","Q","r","k"))
assert (P,Q,r,k) == (10079,1439,90227,1621)
content = P*Q*r
den = k*content**2
assert (content,den) == (1308623625587,2775955681173477377734296349)

def pell(n, mod):
    def mul(a, b):
        return tuple((a[2*i]*b[j]+a[2*i+1]*b[j+2])%mod
                     for i in range(2) for j in range(2))
    x,z = gamma
    g = (x,250*z,z,x)
    result = (1,0,0,1)
    for bit in bin(n)[2:]:
        result = mul(result,result)
        if bit == "1":
            result = mul(result,g)
    return result[0], result[2]

def W(z):
    return 100*z**4+36*z*z+5

def N(z):
    return 5*W(z)-25

def is_prime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))

# The rational Pell parametrization makes each coordinate numerator
# of degree <=8 over (1-250t^2)^4, so the residual degree is <=16.
assert pell(E//2,25)[0] == pell(S//2,25)[0] == 1
for t in range(17):
    d0 = 1-250*t*t
    w, y = Fraction(2*t,d0), Fraction(1+250*t*t,d0)
    z = 2*w*y
    p = -60*w*w+(9+16*y)/25
    q = 80*w*w+(-12+12*y)/25
    c, d = 200*w*w+2, -100*w*w+3
    a = 20*z*z
    b = 10*z*z
    points = {
        0:(a-6*z,b+12*z),
        1:(20000*w**4+280*w*w,10000*w**4-360*w*w-1),
        5:(a-4*z+2,b+8*z+1),
        13:(p*c-q*d,p*d+q*c),
        16:(1400*w**3*y-40*w*w-4,200*w**3*y+20*w*y+280*w*w),
        17:(a+4,b+1), 18:(a+3,b+3), 26:(a+5,b-1), 29:(a+2,b+5),
    }
    assert tuple(points) == (0,1,5,13,16,17,18,26,29)
    assert all(x*x+y*y == N(z)+e for e,(x,y) in points.items())

offsets = (24,27,28,30,31,32,34,36,37,38,39,40,41,42,43,44)
gates = {(1,x) for x in offsets} | {(2,x) for x in range(-31,90,4)}
assert len(gates) == 47
rows = (
    (1,32,2467),(1,34,563),(1,36,443),(1,37,2143),(1,40,463),(1,41,283),
    (2,1,487),(2,5,307),(2,9,163),(2,13,331),(2,17,479),(2,25,151),
    (2,29,643),(2,37,227),(2,41,467),(2,45,787),(2,49,1051),(2,53,751),
    (2,61,431),(2,65,359),(2,73,4259),(2,81,347),(2,85,211),(2,89,587),
)
for mult,off,p in rows:
    assert is_prime(p) and p%4==3 and pell(S,p*p)==(1,0)
    v = (mult*N(pell(E,p*p)[1])+off)%(p*p)
    assert v and v%p==0
    if (mult,off)==(2,73):
        assert v==17108403==4259*4017
    gates.remove((mult,off))

small = (3,7,11,19,23,31)
for p in small:
    assert is_prime(p) and p%4==3
    assert pell(E//2,p*p)==pell(S//2,p*p)==(1,0)
assert pell(E,4)[1]==pell(S,4)[1]==0
assert len(gates)==23
for _,off in gates:
    lowbit = off&-off
    assert (4*lowbit<=64 and (off//lowbit)%4==3) or any(
        off%p==0 and off%(p*p)!=0 or off%(p**3)==0 and off%(p**4)!=0
        for p in small)
print("Original nine integral positive identities, 47 negative gates, literal e=73 PASS")

n0,period = E+S*t0,S*step
for p,e,unit in ((P,2,6247),(Q,2,1006),(r,2,79139),(k,1,1224)):
    mod = p**(e+1)
    assert is_prime(p) and pell(period,mod)==(1,0)
    assert W(pell(n0,mod)[1])%mod==p**e*unit
guard = lcm(88,3,5,23)
assert pell(period,guard)==(1,0)
z = pell(n0,guard)[1]
v = W(z)*pow(den,-1,guard)%guard
assert z%88==0 and v%88==9 and v%3==2 and gcd(v,2*3*5*11*23)==1
print("All locked denominator depths and V unit/nonsquare guards PASS")

U,J = -60855291401149,77280790002678
M = U*U+11*J*J
assert M == 25*den == 69398892029336934443357408725
assert pell(period,M)==(1,0)
z = pell(n0,M)[1]
assert z==12054921341872177657120911808
A0 = (50*z*z+9)%M
assert A0==52540162914255201796306935034
B0,brem = divmod(U*A0+22*J,M)
C0,crem = divmod(2*U-J*A0,M)
assert brem==crem==0 and (B0,C0)==(-46072016871094,-58507350451166)
assert (U*A0-22*J)%M==69398892029333534088597290893
assert (2*U+J*A0)%M==69398892029336691022191804129
assert U<0<J and U%2==1 and J%2==0 and M%2==1
assert (A0*A0+44)==M*(B0*B0+11*C0*C0)
assert W(0)%11==5
print("Fixed Delta, all-u divisibility, and conjugate-orientation adverse PASS")

def add(x,y):
    return x[0]+y[0],x[1]+y[1]

def mul(x,y):
    return x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]

def conj(x):
    return x[0],-x[1]

def norm(x):
    return x[0]**2+x[1]**2

def divrem(x,y):
    den = norm(y)
    q = tuple((2*c+den)//(2*den) for c in mul(x,conj(y)))
    r = add(x,tuple(-c for c in mul(q,y)))
    assert 2*norm(r)<=den
    return q,r

def div(x,y):
    q,r = divrem(x,y)
    assert r==(0,0)
    return q

def ggcd(x,y):
    while y!=(0,0):
        x,y=y,divrem(x,y)[1]
    return x

def hermitian(R,S,m,s):
    assert R>0 and S>0 and S%2==1 and R*S==m*m+s*s
    assert gcd(R,S,m)==1
    q = ggcd((R,0),(m,-s))
    p = div((m,s),conj(q))
    assert norm(q)==R and norm(p)==S and mul(p,conj(q))==(m,s)
    return p,q

# Ramified 2, inert 3, two split orientations, and a common split prime.
for row in ((2,1,1,1),(18,1,3,3),(50,1,5,5),(10,5,1,7)):
    hermitian(*row)
# R even and S odd alone do not replace primitivity.
assert 6*3==3*3+3*3 and norm(ggcd((6,0),(3,-3)))==18!=6

def lift(B,C,r,s):
    V=B*B+11*C*C
    assert r>0 and r*r-11*s*s==V and C!=0 and B%11
    epsilon, = (e for e in (1,-1) if (r-e*B)%11==0)
    R = 2*((r-epsilon*B)//11)
    m = epsilon*C-R//2
    S = epsilon*(B-C)+3*R
    p,q = hermitian(R,S,m,s)
    a,c = p
    b,d = q
    assert norm(p)-3*norm(q)==epsilon*(B-C)
    assert 2*(a*b+c*d)+norm(q)==epsilon*2*C
    assert norm(p)+a*b+c*d+3*norm(q)==r and b*c-a*d==s
    T = a*a-c*c+a*b-c*d+3*b*b-3*d*d
    U = 2*a*c+a*d+b*c+6*b*d
    assert (T,U)==add(add(mul(p,p),mul(p,q)),tuple(3*x for x in mul(q,q)))
    assert T*T+U*U==V
    X,Y = mul((19*content,88*content),(T,U))
    assert X*X+Y*Y==5*den*V
    x,y = div((X,Y),(19*content,88*content))
    x,y = Fraction(x),Fraction(y)
    rr,ss = (B*x-V)/(x-B),-C*y/(x-B)
    assert rr*rr-11*ss*ss==V
    return epsilon

# Synthetic controls only, with the same unit/nonsquare profile.
B,C,V = 135,16,21041
assert B*B+11*C*C==V and V%88==9 and V%3==2
assert gcd(V,2*3*5*11*23)==1 and gcd(B,C)==1
assert lift(B,C,146,5)==lift(B,C,146,-5)==1
assert lift(B,C,1625,488)==-1
rr,ss = Fraction(7522,25),Fraction(1987,25)
assert rr*rr-11*ss*ss==V
# Exact real quadratic clearing control: alpha/g over d/g,
# with g=6+sqrt(11), and then divide by conjugate(d/g).
def realmul(a,b):
    return a[0]*b[0]+11*a[1]*b[1],a[0]*b[1]+a[1]*b[0]
g = (6,1)
assert realmul(g,(6,-1))==(25,0)
assert realmul(realmul((146,5),g),g)==(7522,1987)
print("Four-integer reconstruction in both signs, Gaussian adverse, and rational clearing controls PASS")
print("ORIGINAL_TENTH_NORM=UNKNOWN")
