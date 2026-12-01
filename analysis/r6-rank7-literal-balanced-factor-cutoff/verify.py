from hashlib import sha256
from math import isqrt

P = 39929
J = 441*P
A = 3**270
H = 5**100
D = 5**270-H*H-3**113+7986363
N = A*A+D
C, rem = divmod(N,J)
assert rem == 0 and C.bit_length() == 832 and N%2 == 1
lo = isqrt(N-1)+1
count = isqrt(N+H*H)-lo+1
assert lo == A+D//(2*A)+1 and count == 46798517680

def good(p):
    squares = {i*i % p for i in range(p)}
    x,n = lo%p,N%p
    return {i for i in range(p) if ((i+x)**2-n)%p in squares}

W,R = 1,[0]
for p in (256,5,11,13,17,19,23):
    inv = pow(W,-1,p)
    S = good(p)
    R = [r+W*((s-r)*inv%p) for r in R for s in S]
    W *= p
assert W == 1359804160 and len(R) == 1555200
assert sum((count-1-r)//W+1 for r in R) == 53523253

tail = [(p,good(p)) for p in
        (29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109)]
p,S = tail[0]
tail = tail[1:]
survivors = []
for r in R:
    for j in range(r,count,W):
        if j%p not in S:
            continue
        for q,Q in tail:
            if j%q not in Q:
                break
        else:
            d = (lo+j)**2-N
            assert isqrt(d)**2 != d
            survivors.append(j)

assert len(survivors) == 72
assert sha256(','.join(map(str,sorted(survivors))).encode()).hexdigest() == (
    "b3a0e1316c7b7c66719a3caf44d3f1839fdf57b03c6993033d5b059c976443d2"
)
print('PASS every literal near-balanced candidate')
