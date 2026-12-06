"""Offline exact replay for the two leave-two-out controls and frozen ledger."""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from hashlib import sha256
from itertools import product
from math import prod
import json
from pathlib import Path

root = Path(__file__).resolve().parent
pins = json.loads((root/"SOURCES.json").read_text(encoding="utf-8"))
for entry in pins["files"]:
    assert sha256((root/entry["file"]).read_bytes()).hexdigest() == entry["sha256"]
assert pins["heads"]["2772"] == "45e42e90e8acdc05c073186b7481dfda9a003251"
assert pins["heads"]["2775"] == "c8e2b8be60ff08fe00d0a9f79daad0004cae5521"
print("input byte hashes", len(pins["files"]))

path = root/"inputs/2761/verify.py"
assert sha256(path.read_bytes()).hexdigest() == (
    "a35960ee3139a8e71b1669f4574eb4214f44e7eb772e95a0130f0332221deb3c")
src = path.read_text(encoding="utf-8")
exec(src[src.index("def mean("):src.index("\nX=F(457")])
n8,n27,n64 = map(norm,(8,27,64))
exec(src[src.index("phase_mark="):src.index("\ndef check(n):")])

X = F(457,4)
L = [next(i for i in range(20) if (4*b**i)**100>X**99) for b in (3,5)]
assert L==[4,3]
J = [3**i+5**j for i,j in product(*map(range,L))]
assert J.count(28)==2 and 2 in J and 26 in J
assert (X-28)//1==86 and (2*X-28)//1==200
assert all((2*X-s)//1-(X-s)//1==114 for s in J)
q0 = 64*27*5*17
assert all(pow(b,e+144,q0)==pow(b,e,q0) for b,e in ((3,3),(5,1)))
H = [(pow(3,i,q0)+pow(5,j,q0))%q0 for i,j in product(range(3,147),range(1,145))]
low = marks(12)
dZ = mean(low(s) for s in J)-mean(low(s) for s in H)
assert X<228<=2*X and 228%216==12
assert dZ==F(2040961,10404000)>0

P = (7,19,43)
M = prod(P)
def orbit(b):
    vals = [1]
    x = b%M
    while x != 1:
        vals.append(x)
        x = x*b%M
    return vals

u,v = orbit(9),orbit(5**18)
assert (len(u),len(v))==(63,7)
phase = [(a+b)%M for a,b in product(u,v)]
N = len(phase)
assert N==441
A0 = 1/(1-F(291803558458345998,10**24))
beta = A0*F(271772074279126736580-759407019371064967,10**24)
cut = prod(F(p-1,p) for p in P)*max(F(13,100),A0+beta)
assert F(7,10)<cut<1

def control(p,q,r,sigma,prior):
    def group(h):
        return 2*(h%p==sigma%p)+(h%q==sigma%q)
    m = Counter(group(h) for h in phase)
    assert tuple(m[i] for i in range(4))==prior
    counts = Counter((h%r,group(h)) for h in phase)
    weights = [(1+F(1,3)*(F(1,r)-(t==sigma%r)))/r for t in range(r)]
    assert sum(weights)==1 and min(weights)>0
    rows, B = [], []
    for t in range(r):
        A,y,x,k = [F(m[i]-counts[t,i],N) for i in range(4)]
        C = A+x+y
        value = max(F(0),min(x,y,cut-A,C-cut))
        gap = C+k-cut
        cell = max(F(0),min(x+k,y+k,gap,x+y+2*k-gap)-k)
        s = max(F(0),gap)
        v = max(F(0),s-k)
        assert value == cell == min(v,x,y,max(F(0),x+y-v))
        rows.append((A,C,x,y))
        B.append(value)
    # Ordered-label double-survivor kernel, compressed by the common r-read.
    for i,j in product(range(4),repeat=2):
        direct = sum(weights[t]*(m[i]-counts[t,i])*(m[j]-counts[t,j])
                     for t in range(r))
        pair = sum(counts[a,i]*counts[b,j]*(1-weights[a]-weights[b]+(a==b)*weights[a])
                   for a,b in product(range(r),repeat=2))
        assert pair == direct
    measures = [sum(weights[t]*rows[t][i] for t in range(r)) for i in range(4)]
    return rows,B,measures,sum(w*b for w,b in zip(weights,B))

rows,B,mu,avg = control(19,43,7,2,(380,12,46,3))
assert all(A>=cut or C<=cut for A,C,_,_ in rows)
assert [(int(N*A),int(N*C)) for A,C,_,_ in rows]==[
    (380,438),(380,438),(288,294),(233,291),(380,438),(239,291),(380,438)]
assert mu[:2]==[F(16048,21609),F(18586,21609)]
assert mu[0]<cut<mu[1] and min(mu[2:])>0 and avg==0
assert F(294,441)<cut<F(380,441)
print("zero control: 7/7 excluded, means", mu[0], mu[1], "mean B", avg)

rows,B,mu,avg = control(7,19,43,26,(245,49,147,0))
assert all(b==y>0 for b,(_,_,_,y) in zip(B,rows))
assert min(B)==F(47,441) and max(B)==F(1,9) and avg==F(265519,2446227)
assert F(97,100)/9<avg
print("persistent control: 43/43 cross, range", min(B), max(B), "mean B", avg)
charges = 15559390726488+7200000000000+14400000000000
assert charges==37159390726488
deficit = charges-21311483782151
assert deficit==15847906944337
print("undoubled deficit at 1e-18 scale", deficit)
print("PASS: exact leave-two-out cells, ordered-label moments, active switch and both controls")
