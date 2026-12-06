from hashlib import sha256
from math import isqrt
from pathlib import Path
from runpy import run_path
from sys import argv

path = Path(argv[1])
assert sha256(path.read_bytes()).hexdigest() == (
    "5a1e64ef53410a871eaf9620fff63d2d1a570e44048910364d309854cf57fa70")
ns = run_path(str(path))
pell,W,target,E,S = (ns[k] for k in ("pell","W","target","E","S"))

assert 7*30**6*3**5*16*3*110*44 < 5*2**56
assert 10**229 < E < 10**230 and S > 0
assert 2**59*690**3*10**203 < E
assert 2**53*690*(10**105+4)**2 < E
assert 8**8 > 1100*3**8
assert 2**52 < 2*pell(2)[0]-1 < 2*pell(2)[0] < 2**53
assert tuple(r for r in range(44)
             if r%4==1 and pow(r%11,5,11)==1) == (1,5,9,25,37)

for n in (0,1,2):
    x,z = pell(n)
    A = x*x+44
    assert A*A+1100 == 625*W(z)

m,y = 2,1
assert W(0) == (m*m+1)*y*y
assert ((2*m-1)*y)**2+((m+2)*y)**2 == target(0)+25

p,t = 65267,8118
assert p%4==3 and all(p%d for d in range(2,isqrt(p)+1))
x,z = pell(E+S*t,p*p)
assert (x,z) == (3138073819,1457335046)
A,w = (x*x+44)%(p*p),W(z)%(p*p)
assert w == p*55953 and (A*A+1100-625*w)%(p*p)==0
print("frozen negative",t,p,w//p)
print("kernel > 10^203; log(m*m+1) > 10^105 in the squarefree ansatz")
