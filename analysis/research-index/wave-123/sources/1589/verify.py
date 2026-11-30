import json
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path

raw = Path(__file__).with_name("slice-totals.json").read_bytes()
assert sha256(raw).hexdigest() == (
    "7e588e3f8970a4279108586fc69b68e03690e377eec666512beba5e809665be8"
)
rows = json.loads(raw)
M = 3220063
assert [r["slice"] for r in rows] == list(range(216))
assert all(r["addresses"] == M for r in rows)
v = [int(r["score"]) for r in rows]
assert sum(v) == 155940044968311763172
den = M * 10**15

rho, eps = F(243,250), F(1,10**18)
B = 217 * (F(11,10)*216)**2
target = F(22689,10**8)
gap = target - F(max(v),den)

def ceil18(x):
    return -(-x.numerator*10**18//x.denominator)

def run(w,n,e_tick,expected):
    rhs = (27*B*(F(45360*(n+6),w)+F(144,2**400)))**8*w**5
    e = F(e_tick,10**18)
    assert (e-eps)**24 < rhs <= e**24
    caps = [F(x,den)+eps+(rho if r%2 else 1)*e
            for r,x in enumerate(v)]
    overall = F(sum(v),216*den)+2*eps+(1+rho)*e/2
    result = tuple(ceil18(x) for x in
                   (max(caps[::2]),max(caps[1::2]),overall))
    assert result == expected
    assert [r for r,x in enumerate(caps) if x==max(caps)] == [71,179]
    assert max(caps) < target and overall < F(22421,10**8)
    return rhs

run(2**400,400,162208335,
    (225002008609137,226887123534181,224202187236599))
rhs = run(3*2**364,366,3107461996,
          (225004953862798,226889986320740,224205091256709))
assert gap**24 < rhs
assert rho*F(3107461996,10**18)+eps < gap
