from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
import json

w, U, C = 3*2**364, 2**448, 2**1279
parts = [F(18480,C), F(160000*U*1920,C),
         F(25000*w*U,C), F(50000*677,U)]
assert sum(parts) < F(1,2**421)
assert 100 + 10*2**257 - 2**1275 < -421
assert 7 + 2**734 - 2**1279 < -421
assert 6 + 3*2**733 - 2**1280 < -421
assert sum(parts) + F(3,2**421) < F(1,2**400)

raw = Path(__file__).with_name("slice-totals.json").read_bytes()
assert sha256(raw).hexdigest() == (
    "7e588e3f8970a4279108586fc69b68e03690e377eec666512beba5e809665be8"
)
v = [int(r["score"]) for r in json.loads(raw)]
assert len(v)==216 and sum(v)==155940044968311763172

B = 217*(F(11,10)*216)**2
rho, eps = F(243,250), F(1,10**18)
e = F(3107461996,10**18)
assert (27*B*(F(45360*372,w)+F(144,2**400)))**8*w**5 < e**24

den = 3220063*10**15
caps = [F(a,den)+eps+(rho*e if r%2 else e) for r,a in enumerate(v)]
full = F(sum(v),216*den)+2*eps+(1+rho)*e/2
ceil18 = lambda z: -(-z.numerator*10**18//z.denominator)
assert tuple(map(ceil18,(max(caps[::2]),max(caps[1::2]),full))) == (
    225004953862798,226889986320740,224205091256709)
