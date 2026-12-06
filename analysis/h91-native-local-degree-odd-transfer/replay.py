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

from math import gcd
N0 = E+S*t0
L = S*step
M = 30360*den
assert pell(L,M) == (1,0)
assert W(pell(N0,M)[1])%M == 11801*den
assert 11801%8==1 and 11801%11==9 and gcd(11801,30360)==1
assert (2*N(pell(N0,4259**2)[1])+73)%4259**2 == 4259*4017
assert pell(L,4259**2) == (1,0)
p=1907
assert is_prime(p) and p%4==3
assert pow(11,(p-1)//2,p)==p-1
assert pell(953*L,p*p)==(1,213*p)
assert pell(N0+7*L,p*p)==(962847,99879)
assert pell(953*p*L,p*p)==(1,0)
def full_v(u,n):
    denmod=den*n
    a=W(pell(N0+u*L,denmod)[1])%denmod
    q,r=divmod(a,den)
    assert r==0
    return q
assert 953*p==1817371 and full_v(7,p*p)==1376*p
# 1907 is prime to Q0; the exact period modulo p² therefore transfers V.
assert gcd(p,den)==1 and full_v(1128359,p**3)==1553*p*p
assert 64**2-11*15**2==1621 and -330**2+11*128**2==44*1621
assert -2*64*330+2*11*15*128==0 and 8105==5*1621
assert 356**2-4*49284 == -70400
def quad(t): return t*t+356*t+49284
assert quad(2)*quad(-2)==400**2*15180 and 15180==4*3795==10*1518
for z in (0,1,2,11,1906): assert quad(2+1000*z*z)==10000*W(z)
leg=lambda n: 1 if pow(n%p,(p-1)//2,p)==1 else -1
assert [leg(n) for n in (10,1518,3795)]==[1,1,1]
# Irreducibility of the defining quartic follows already modulo 19.
q=19
assert all((x**4+356*x**3+49286*x*x+356*x+1)%q for x in range(q))
for a in range(q):
    c=(356-a)%q
    for b in range(1,q):
        d=pow(b,-1,q)
        assert ((a*c+b+d-49286)%q or (a*d+b*c-356)%q)
print("PASS: actual integer clock, local anchors, exact 1907 depths, reciprocal-degree and even-extension controls")
