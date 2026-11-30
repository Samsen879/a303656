from fractions import Fraction as Q
from runpy import run_path

def odd(p, d, e, match, mismatch_v=0):
    if not match:
        assert mismatch_v < e
        return Q((d+mismatch_v)%2)
    return Q(p if (d+e)%2 else 1, p+1)

# 抽象反控：3 的根总激活，7 的根只在 j=0 mod 3 激活。
terms = []
for r in range(3):
    b3 = odd(3,1,1,r==0)
    b7 = odd(7,1,0,True) if r==0 else Q(0)
    terms.append((1-b3)*(1-b7))
assert sum(terms)/3 == Q(1,32)
assert (1-Q(3,4))*(1-Q(7,24)) == Q(17,96)

# 与 #213 冻结的 verify_nine.py 同目录运行。
s = run_path("verify_nine.py")
R,M,power = s["R"],s["M"],s["power"]

def raw(j,q):
    y,w = power(R+M*(20487+27532*j),q)
    z = 2*y*w % q
    return (500*z**4+180*z*z+10)%q

p,h = 55171,1061
assert raw(351,p*p) == p*54646
assert raw(351+h*17834,p**3) == p*p*39440
assert raw(0,p) == 53402
assert (2*raw(351,4259**2)+53)%4259**2 == 4259*4017
assert odd(p,1,0,True)/h == Q(55171,58537492)
assert odd(p,1,1,True) == Q(1,55172)
print("correlated", Q(1,32), "naive", Q(17,96))
print("native odd", Q(55171,58537492), "frozen digit", Q(1,55172))
