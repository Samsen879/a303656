from bisect import bisect_left
from hashlib import sha256
from math import isqrt, lcm
from pathlib import Path
from runpy import run_path
from sys import argv

path = Path(argv[1])
assert sha256(path.read_bytes()).hexdigest() == (
    "5a1e64ef53410a871eaf9620fff63d2d1a570e44048910364d309854cf57fa70")
ns = run_path(str(path))
pell, mul, W, E, S = (ns[k] for k in ("pell","mul","W","E","S"))

def factor(n):
    return (isqrt(n//800)-5)//6

def successor(t):
    n = E+S*t
    return t+n*factor(n)//S+1

def prime(p):
    return p > 1 and all(p%d for d in range(2,isqrt(p)+1))

panel = []
for p,m,want in ((677,13,(-1,8,0)), (313,157,(1,86,0)),
                 (5483,2741,(-1,1349,2)), (65267,32633,(-1,16343,2))):
    assert prime(p)
    step = pell(S,p)
    state = (1,0)
    for j in range(1,m+1):
        state = mul(state,step,p)
        assert (state==(1,0)) == (j==m)

    start = state = pell(E,p)
    chars = []
    for _ in range(m):
        value = pow(W(state[1])%p,(p-1)//2,p)
        chars.append(-1 if value==p-1 else value)
        state = mul(state,step,p)
    assert state==start and chars[0]
    allowed = [i for i,c in enumerate(chars) if c in (0,chars[0])]
    assert (chars[0],len(allowed),chars.count(0))==want
    panel.append((m,allowed,chars))
    print(p,m,*want)

P = lcm(*(m for m,_,_ in panel))
D = factor(E)+1
assert P==182561435173 and P<=D

def local_next(x,m,allowed):
    q,r = divmod(x,m)
    i = bisect_left(allowed,r)
    return q*m+allowed[i] if i<len(allowed) else (q+1)*m+allowed[0]

def joint_next(x):
    start = x
    while True:
        y = max(local_next(x,m,A) for m,A,_ in panel)
        if y==x:
            return x
        assert y<start+P
        x = y

B = successor(0)
B1 = joint_next(B)
C = successor(B)
C1 = joint_next(successor(B1))
assert B1-B==12 and C1-successor(B1)==9
assert successor(1)>B1 and successor(successor(1))>C1
assert successor(B1+1)>C1
assert len(str(C1-C))==171 and str(C1-C)[:20]=="13367359195396447540"
for t in (B1,C1):
    assert tuple(chars[t%m] for m,_,chars in panel)==(-1,1,-1,-1)

for t,p,want in ((B1,457,(27,275)), (C1,97,(5,85))):
    assert prime(p)
    a,b = (W(pell(E+S*j,p)[1])%p for j in (0,t))
    assert (a,b)==want and a*b%p
    assert pow(a,(p-1)//2,p)!=pow(b,(p-1)//2,p)
    print("separator",p,a,b)

print("period",P)
print("pair delay",B1-B)
print("triple local delay",C1-successor(B1))
print("triple total delay digits",len(str(C1-C)))
