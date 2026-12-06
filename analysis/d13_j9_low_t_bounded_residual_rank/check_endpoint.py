from hashlib import sha256
from json import loads
from math import gcd,isqrt,prod
from pathlib import Path
from runpy import run_path
from subprocess import run
from sys import argv

root, binary = Path(argv[1]), Path(argv[2]).resolve()
def read(relative, digest):
    data = (root / relative).read_bytes()
    if sha256(data).hexdigest() != digest:
        raise ValueError(relative)
    return data

cap = read("D13_fixed_U_mixed_q_order_caps.zip",
           "0bee3ac31bb7f3f34269f966343ac4fc77e6232e593df69c0758ec9084ecc957")
hand = loads(read("D13_j9_factor33_final/handoff.json",
                  "06d4d7c12beb249ae64c687eabfaa501b5a55bb66b1fbd0e8a681847c86f3e65"))
script = "d13-qp3-j9-composition-pub/A303656_Wave450.py"
read(script,"9c4a3b70a72ae77666c3de3b0f5779b3b3a9659edc67f1fc170e53d21350089b")
m = run_path(str(root/script))
R = m["read_native"](cap,hand)[2]
assert ((3**69768+1)//2)%prod(R.values()) == 0
prime = 689735055169
order = m["ORD"][29]
assert all(prime%d for d in range(2,isqrt(prime)+1))
assert (prime-1)%order == 0 and gcd(prime,R[29]) == 1

def check(modulus, bound, last, want):
    result = run([str(binary),str(order),str(bound),"128"],
                 input=format(modulus,"x"),capture_output=True,text=True,check=True)
    n,_,r,g = result.stdout.split()
    assert int(n)==last and int(g,16)==gcd(int(r,16),modulus)==want

check(R[29]*prime,prime-1,281754515,1)
check(R[29]*prime,prime,281754516,prime)
check(R[29],prime,281754516,1)
print("Exact prefilter divisibility and the archived owner-29 inclusive endpoint controls passed.")
