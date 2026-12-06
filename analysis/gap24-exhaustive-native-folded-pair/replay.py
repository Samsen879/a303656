from collections import defaultdict
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path
from types import FunctionType

p = Path("a303656-gap24-log-scale-transfer-audit/verify.py")
assert sha256(p.read_bytes()).hexdigest() == (
    "0ac039a31eeba75141e099d5df3ce0fa4ef9fc815bbe1511c3cae55f4f78064d"
)
src = run_path(str(p))["optional_weight"]
V, X, H = 17, 17**12, 100*17**8
B0, r0 = 289, 83
m0, m1 = 291618792831781, 291821490249733
facts = ((73,541,34217,215801), (5,17,53,401,4397,36713),
         (61,1201,2161,1843273), (13,53,173,2448228481))

def prime(p):
    return p >= 2 and all(p%d for d in range(2,isqrt(p)+1))

primes = tuple(p for p in range(5,V+1,4) if prime(p))
dyad = tuple(p for p in primes if V**4 <= p**5 < 2**5*V**4)
assert primes == (5,13,17) and dyad == (13,17)
assert all(p*p > V for p in primes)
weight = FunctionType(src.__code__,
                      dict(src.__globals__, PRIMES=primes,BINS={0:primes}))

def mul(a,b):
    x,y = a
    z,w = b
    return x*z-y*w,x*w+y*z

def reps(n,fs):
    assert prod(fs) == n and len(set(fs)) == len(fs)
    roots = {(1,0)}
    for p in fs:
        assert p%4 == 1 and prime(p)
        h = next(k for k in range(2,p) if pow(k,(p-1)//2,p) == p-1)
        t = pow(h,(p-1)//4,p)
        a,b = p,min(t,p-t)
        while b*b > p:
            a,b = b,a%b
        y = isqrt(p-b*b)
        assert b*b+y*y == p
        roots = {mul(q,z) for q,z in product(roots,((b,y),(b,-y)))}
    out = {mul(q,u) for q,u in product(roots,((1,0),(0,1),(-1,0),(0,-1)))}
    assert len(out) == 4*2**len(fs)
    return out

def gaussian(m,fs,gs):
    rows = set()
    for (a,b),(c,d) in product(reps(m,fs),reps(m+24,gs)):
        if (a+c)%2 or (b+d)%2:
            continue
        Q,u,z,w = (a+c)//2,(b+d)//2,(b-d)//2,(c-a)//2
        A = Q*Q+u*u
        if (0 < u < Q and (Q%1080,u%1080) == (659,656)
                and gcd(Q,u) == 1 and X < 10**6*A and 1000*A < X):
            assert Q*w-u*z == 6
            rows.add((Q,u,z,w))
    return rows

def top_scan():
    found = [set(),set()]
    for Q in range(659,isqrt((X-1)//1000)+1,1080):
        for u in range(656,Q,1080):
            A = Q*Q+u*u
            if not (X < 10**6*A and 1000*A < X and gcd(Q,u) == 1):
                continue
            for i,m in enumerate((m0,m1)):
                t = A*(m+12-A)-36
                h = isqrt(t)
                if h*h == t:
                    for r in {h,-h}:
                        z,a = divmod(Q*r-6*u,A)
                        w,b = divmod(u*r+6*Q,A)
                        if not (a or b):
                            found[i].add((Q,u,z,w))
    return found

def labels(row,m):
    Q,u,z,w = row
    A = Q*Q+u*u
    assert m%216 == 181 and Q*w-u*z == 6
    x = -3*pow(u,-1,Q)%Q
    y = (3+u*x)//Q
    k = (A-2*(Q*x+u*y))//(2*A)
    s,t = min(((x+i*Q,y+i*u) for i in (k-1,k,k+1)
               if gcd(x+i*Q,y+i*u) == 1), key=lambda v:v[0]**2+v[1]**2)
    D = s*s+t*t
    j,rem = divmod(z-2*s,Q)
    assert rem == 0 and w == 2*t+j*u and j%2 == 0
    assert X <= 10**8*D and D <= X and abs(2*(Q*s+u*t)) < A
    assert A+F(36,A)-12+H < F(X,3)
    n = (Q*s+u*t)*X//(H*D)
    c = {0:1,1:1,3:-3}[m%5]
    return [(q,n,c*weight(Q,u,q)) for q in dyad if m*(m+24)%q == 0]

rows = [gaussian(m0,*facts[:2]),gaussian(m1,*facts[2:])]
assert rows == top_scan()
assert rows == [{(130259,42776,16223890,5327794)},
                {(177779,124856,13978442,9817202)}]
a,b = [labels(next(iter(S)),m) for S,m in zip(rows,(m0,m1))]
assert a == [(17,3031,F(3766,23375))]
assert b == [(13,2659,F(-2548,4675))]
gamma = defaultdict(F)
for (q,n,c),(p,k,d) in product(a,b):
    if p != q and (m0+12)%p and (m1+12)%q:
        gamma[abs(n-k)] += c*d
assert gamma[B0+r0] == F(-9595768,109278125) and gamma[B0-r0] == 0
assert r0**16 > X and r0**72 < X**11

for U,T in ((m1-H+F(1,3),F(2*X,3)), (F(X,3)+F(1,5),m0-F(1,7))):
    assert F(X,3) < U < T < X
    clips = []
    for S,m in zip(rows,(m0,m1)):
        Q,u,_,_ = next(iter(S))
        A = Q*Q+u*u
        clips.append((max(U,m-H,A+F(36,A)-12+H),min(T,m)))
    (a,b),(c,d) = clips
    assert min(b,d)-max(a,c) > F(H,2)
    assert max(abs(b-c),abs(d-a)) < F(3*H,2)
print("PASS exhaustive rows, true labels, folded imbalance and both real cuts")
