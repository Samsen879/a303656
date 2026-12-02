"""Reconstruct the boundary chain by direct matrix powers and endpoint scans."""
from math import isqrt, lcm
from pathlib import Path

values = dict(line.split(" = ") for line in Path("sources/2026/protected.py").read_text().splitlines()
              if line.startswith(("E = ", "S = ")))
E, S = (int(values[k]) for k in "ES")

def next_index(i):
    n = E + S*i
    return i + 1 + n*((isqrt(n//800)-5)//6)//S

def mul(A, B, p):
    return tuple(sum(A[2*i+k]*B[2*k+j] for k in range(2)) % p
                 for i in range(2) for j in range(2))

def power(n, p):
    I = (1,0,0,1)
    A = (39480499, 250*2496966, 2496966, 39480499)
    for b in bin(n)[2:]:
        I = mul(I,I,p)
        if b == "1":
            I = mul(I,A,p)
    return I

def value(a,p):
    z = a[2]
    return (100*z**4+36*z*z+5)%p

def sign(a,p):
    return 0 if not a else (1 if pow(a,(p-1)//2,p)==1 else -1)

def readings(p,*indices):
    assert p>1 and all(p%x for x in range(2,isqrt(p)+1))
    res = tuple(value(power(E+S*i,p),p) for i in indices)
    assert len({sign(x,p) for x in res}) == 2 and all(res)
    return res

B, C = next_index(0), next_index(next_index(0))
assert 0<B<C<next_index(C)
assert next_index(B-1)<C<next_index(B+1)
assert next_index(1)>B and next_index(next_index(1))>C
assert readings(677,0,B)==(231,246)
print("capacity boundary", [1], [B+1,1], "edges", B+2,1)
panel = {}
for p,m,witness in ((677,13,(-1,8,0)),(313,157,(1,86,0)),
                    (5483,2741,(-1,1349,2)),(65267,32633,(-1,16343,2))):
    current, step = power(E,p), power(S,p)
    initial = current
    chars = []
    for i in range(1,m+1):
        chars.append(sign(value(current,p),p))
        current = mul(current,step,p)
        assert (current==initial)==(i==m)
    assert (chars[0],sum(x in (0,chars[0]) for x in chars),chars.count(0))==witness
    panel[p] = chars

def accepts(i):
    return all(chars[i%len(chars)] in (0,chars[0]) for chars in panel.values())

P = lcm(*(len(x) for x in panel.values()))
assert P==182561435173 and P <= (isqrt(E//800)-5)//6+1
assert next_index(1)> B+P
assert all(not accepts(i) for i in range(B,B+12)) and accepts(B+12)
B1=B+12
start=next_index(B1)
assert all(not accepts(i) for i in range(start,start+9)) and accepts(start+9)
C1=start+9
assert next_index(next_index(1))>C1 and next_index(B1+1)>C1
assert readings(457,0,B1)==(27,275) and readings(97,0,C1)==(5,85)
assert (len(str(C1-C)),str(C1-C)[:20])==(171,"13367359195396447540")
print("period",P,"local delays",12,9,"separator pairs", (27,275),(5,85))
