# 与冻结的 verify_nine.py 放在同一目录运行。
from runpy import run_path

s = run_path("verify_nine.py")
R, M, power = s["R"], s["M"], s["power"]
p = 4259
assert power(M, p*p) == (1, 0)

for n in (0, 1):
    k = 4*n
    y, w = power(R + M*k, p*p)
    z = 2*y*w % (p*p)
    residue = (2*(500*z**4 + 180*z*z) + 73) % (p*p)
    assert residue == p*4017
    print(n, 2*n, k, residue)
