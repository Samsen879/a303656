"""Offline rational replay of the joint first-variation payment."""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
from runpy import run_path

ROOT = Path(__file__).resolve().parent
pins = json.loads((ROOT/"SOURCES.json").read_text(encoding="utf-8"))
for source in pins["files"]:
    assert sha256((ROOT/source["file"]).read_bytes()).hexdigest() == source["sha256"]
assert pins["heads"]["2772"] == "45e42e90e8acdc05c073186b7481dfda9a003251"
assert pins["heads"]["2767"] == "7fd8b698f2bde28bc2878f742ce936a6373f1f6f"
print("input byte hashes", len(pins["files"]))

# Only the isolated #2767 arithmetic, with no upstream driver or checkout.
run_path(str(ROOT/"inputs/2767/verify.py"))["directed_order_allocation"]()

# Load only the marked kernel from the included #2761 input.
path = ROOT/"inputs/2761/verify.py"
assert sha256(path.read_bytes()).hexdigest() == (
    "a35960ee3139a8e71b1669f4574eb4214f44e7eb772e95a0130f0332221deb3c")
src = path.read_text(encoding="utf-8")
exec(src[src.index("def mean("):src.index("\nX=F(457")])
n8,n27,n64 = map(norm,(8,27,64))
exec(src[src.index("phase_mark="):src.index("\ndef check(n):")])
n49 = norm(49)
assert all(mean(n49[t::7]) == F(8,7)-(t==0) for t in range(7))


X = F(2**29+1,4)
p,q = 7,19
M = 64*27*5*17*p*q
L = [next(i for i in range(40) if (4*b**i)**100 > X**99) for b in (3,5)]
assert L==[16,11] and (2*X)//1-X//1==2**27!=X
J = [3**i+5**j for i,j in product(*map(range,L))]
assert J.count(28)==2
assert all((2*X-s)//1-(X-s)//1==2**27 for s in J)
assert ((X-28)//1,(2*X-28)//1)==(134217700,268435428)
assert all(pow(b,e+144,M)==pow(b,e,M) for b,e in ((3,3),(5,1)))
H = [(pow(3,i,M)+pow(5,j,M))%M for i,j in product(range(3,147),range(1,145))]
Jc,Hc = Counter(J),Counter(H)
n = 116
assert X<n+216*((X-n)//216+1)<=2*X
assert n%3!=1 and n8[(n-2)%8]>0
low = marks(n)
dZ = sum(F(v,len(J))*low(s) for s,v in Jc.items())-sum(
    F(v,len(H))*low(s) for s,v in Hc.items())
assert dZ == F(10620307,183110400)>0
phase = [pow(9,i,p*q)+1 for i in range(9)]
assert pow(5,18,p*q)==1
A0 = 1/(1-F(291803558458345998,10**24))
beta = A0*F(271772074279126736580-759407019371064967,10**24)
z = max(F(13,100),A0+beta)
gamma = 1/(F(p-1,p)*F(q-1,q)*z)
assert 1<gamma<F(10,7)

chi = int(dZ >= 0)
assert chi == 1

def bin_arrays(prime, other):
    affine, capped, excess = [], [], []
    for t in range(prime):
        a, h, e = [], [], []
        for v in range(other):
            live = [label for label in phase if label%other != v]
            B = F(len(live),len(phase))
            w = F(sum(label%prime==t for label in live),len(phase))
            s = max(F(0),B-1/gamma)
            cap = min(w,s)
            ee = w-chi*cap
            assert gamma*ee == max(0,1-gamma*(B-w))-max(0,1-gamma*B)
            a.append(w)
            h.append(cap)
            e.append(ee)
        affine.append(mean(a))
        capped.append(mean(h))
        excess.append(mean(e))
    prior = [F(sum(h%prime==t for h in phase),len(phase)) for t in range(prime)]
    c_minus = F(other-1,other)
    assert affine == [c_minus*x for x in prior]
    assert all(et == at-chi*ht for et,at,ht in zip(excess,affine,capped))
    rebate = chi*sum(capped)
    assert sum(excess) == c_minus-rebate
    assert rebate >= chi*max(F(0),c_minus-1/gamma)
    assert mean((t-mean(excess))**2 for t in excess) <= max(affine)*sum(excess)/prime
    return affine,capped,excess

affine, first, joint, ratios = [],[],[],[]
for prime, other in ((p,q),(q,p)):
    a,h,e = bin_arrays(prime,other)
    ratio = sum(e)/sum(a)
    assert 0<ratio<1 and all(ei==ratio*ai for ai,ei in zip(a,e))
    ratios.append(ratio)
    T = [sum(F(v,len(J))*low(s) for s,v in Jc.items() if s%prime==t)
         -sum(F(v,len(H))*low(s) for s,v in Hc.items() if s%prime==t)
         for t in range(prime)]
    assert sum(T)==dZ

    # This weighting divides the final pairing by a*gamma.
    def pair(row):
        avg = mean(row)
        return sum(T[t]*(avg-row[t]) for t in range(prime))/prime

    affine.append(pair(a))
    # Frozen #2772 sign is the positive difference of the capped mass.
    first.append(chi*sum(T[t]*(h[t]-mean(h)) for t in range(prime))/prime)
    joint.append(pair(e))
    assert affine[-1]+first[-1] == joint[-1]

assert affine == [-F(3214745,30685640832),F(44771343721,421653582504000)]
assert ratios == [F(286063022375749572780929,499999854098220770827001),F(1,3)]
assert sum(affine) == F(8362242719,5903150155056000)
assert sum(joint) == -F(11438746734387851957945136356620949,
                        466038034144403576899125914921284272000)
assert -sum(joint) > 17*sum(affine) > 0
print("literal lengths, denominator, shift-28 floors", L, (2*X)//1-X//1,
      ((X-28)//1,(2*X-28)//1))
print("switch, affine, joint", dZ, sum(affine), sum(joint))
print("bin ratios", *ratios)
print("PASS: #2772 sign, exact rebate, common norm allowance and active sign reversal")
