"""Offline rational replay of the packaged clipping decomposition."""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from hashlib import sha256
from itertools import product
import json
from pathlib import Path

root = Path(__file__).resolve().parent
pins = json.loads((root/"SOURCES.json").read_text(encoding="utf-8"))
for entry in pins["files"]:
    digest = sha256((root/entry["file"]).read_bytes()).hexdigest()
    assert digest == entry["sha256"], entry["file"]
assert pins["heads"]["2761"] == "5b10bd057c51dcbfc0fe87fe9ffe247f73ba025c"
assert pins["heads"]["2767"] == "7fd8b698f2bde28bc2878f742ce936a6373f1f6f"
print("input byte hashes", len(pins["files"]))
path = root/"inputs/2761/verify.py"
assert sha256(path.read_bytes()).hexdigest() == (
    "a35960ee3139a8e71b1669f4574eb4214f44e7eb772e95a0130f0332221deb3c")
src = path.read_text(encoding="utf-8")
exec(src[src.index("def mean("):src.index("\nX=F(457")])
n8,n27,n64 = map(norm,(8,27,64))
exec(src[src.index("phase_mark="):src.index("\ndef check(n):")])
n49 = norm(49)
assert all(mean(n49[t::7]) == F(8,7)-(t==0) for t in range(7))

X = F(457,4)
L = [next(i for i in range(20) if (4*b**i)**100>X**99) for b in (3,5)]
p,q = 7,19
M = 64*27*5*17*p*q
J = [3**u+5**v for u,v in product(*map(range,L))]
assert L==[4,3] and J.count(28)==2
assert (X//1,(2*X)//1)==(114,228)
assert ((X-28)//1,(2*X-28)//1)==(86,200)
assert all((2*X-s)//1-(X-s)//1==114 for s in J)
assert all(pow(b,e+144,M)==pow(b,e,M) for b,e in ((3,3),(5,1)))
H = [(pow(3,u,M)+pow(5,v,M))%M
     for u,v in product(range(3,147),range(1,145))]
mu = Counter({s:F(n,len(J)) for s,n in Counter(J).items()})
for s,n in Counter(H).items():
    mu[s] -= F(n,len(H))

phase = [pow(9,u,p*q)+1 for u in range(9)]
assert pow(5,18,p*q)==1
A0 = 1/(1-F(291803558458345998,10**24))
beta = A0*F(271772074279126736580-759407019371064967,10**24)
c = F(p-1,p)*F(q-1,q)
z = max(F(13,100), A0+beta)
assert z == A0+beta
gamma = 1/(c*z)
d = 1-1/gamma
assert F(1,9)<d<F(1,3) and gamma>1
corners = tuple(product(range(p),range(q)))
O,B,f = {},{},{}
for t,u in corners:
    common = mean(F(h%p==t and h%q==u) for h in phase)
    x = mean(F(h%p==t and h%q!=u) for h in phase)
    y = mean(F(h%p!=t and h%q==u) for h in phase)
    cap = max(F(0),d-common)
    O[t,u] = min(d,common)
    B[t,u] = min(cap,x,y,max(F(0),x+y-cap))
    f[t,u] = max(F(0),d-common-x-y)
    assert O[t,u]+B[t,u] == (f[t,u]-max(F(0),d-common-x)
                              -max(F(0),d-common-y)+d)
assert sum(v>0 for v in B.values())==18
assert 26 in J and (O[5,7],B[5,7])==(0,F(1,9))

def center(g,t,u):
    return (g[t,u]-mean(g[t,j] for j in range(q))
            -mean(g[i,u] for i in range(p))+mean(g.values()))

fmean = mean(f.values())
for a,b in corners:
    direct = mean((F(p+1,p)-(a==t))*(F(q+1,q)-(b==u))*f[t,u]
                  for t,u in corners)-fmean
    first = (fmean-mean(f[a,j] for j in range(q)))/p
    first += (fmean-mean(f[i,b] for i in range(p)))/q
    assert direct==first+(center(O,a,b)+center(B,a,b))/(p*q)

# The #2761 estimates for the negative and positive contrast slots.
minus = F(1,p)+F(1,q)
plus = F(1,9)+F(1,p*q)
assert all(-minus <= center(O,*k) <= plus for k in corners)

for n,d0,chi0,o0,b0 in (
    (12,F(2040961,10404000),1,F(11161307527,57498215796000),
     -F(857791019,28749107898000)),
    (116,F(14993,277440),1,F(16111610987,201243755286000),
     F(8056596757,201243755286000)),
    (146,-F(39802159,374544000),0,F(0),F(0)),
):
    assert X < n+216*((X-n)//216+1) <= 2*X
    assert n%3 != 1 and n8[(n-2)%8] > 0
    low = marks(n)
    T = Counter()
    for s,w in mu.items():
        T[s%p,s%q] += w*low(s)
    dZ = sum(T.values())
    chi = int(dZ>=0)
    assert (dZ,chi)==(d0,chi0)
    values = [chi*sum(T[k]*center(g,*k)/(p*q) for k in T) for g in (O,B)]
    assert values == [o0,b0]
    J0 = mean(low(s) for s in J)
    H0 = mean(low(s) for s in H)
    assert J0-H0 == dZ
    assert -chi*(J0*minus+H0*plus)/(p*q) <= values[0]
    assert values[0] <= chi*(J0*plus+H0*minus)/(p*q)
    print("n, switch, common, disjoint", n, chi, *values)

# Recheck the published #2761 reciprocal pair upper sum and prefactor.
Z, W, K = 2**26, F(1,50), F(11,90*2**26)
assert F(1,6)+F(1,2*128)+F(1,3*128**2)+F(9,16) < F(3,4)
pair = F(553,10**11)
edge = F(25,64)*K**2*128**2+W**2/2*(F(2,Z)+F(1,Z**2))
assert pair > edge
assert (pair-edge)**3 > F(3,2)**3*F(3,8)*K**2*(W**2/2)**2
lam = F(320000,31734567)
assert (F(25,7)*pair/lam)**2*F(40,3) < F(72,10**7)**2
print("PASS: 133 corners, both active disjoint signs, inactive switch, both common bounds")
