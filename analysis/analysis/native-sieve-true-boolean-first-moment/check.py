from fractions import Fraction as F
from math import isqrt

bad3 = (3,6,12,15,21,24)
D = [d for d in range(18) if (17-pow(5,d,27))%27 not in bad3]
assert len(D)==12 and [d for d in D if pow(5,d,27)==17]==[3]
a = (11*F(4,3)+F(1,3))/18
w = F(1,3)*F(7,8)*F(23,24)
assert (a,w,a/w)==(F(5,6),F(161,576),F(480,161))

Q = {pow(3,2*j,11) for j in range(5)}
assert Q == {pow(5,j,11) for j in range(5)}
N = [sum((x+y)%11==t for x in Q for y in Q) for t in range(11)]
assert sum(F(12,11)-F(k,25) for k in N)/11 == 1
assert sum(F(11*k,300) for k in N)/11 == F(1,12)
print(N)

Y = 65537
def powers(b):
    x = 1
    while x <= Y:
        yield x
        x *= b

tags = [a+b for a in powers(3) for b in powers(5) if a+b<=Y]
norm = {x*x+y*y for x in range(isqrt(Y)+1)
        for y in range(x,isqrt(Y)+1) if x*x+y*y<=Y}

def even(m,p):
    e = 0
    while m%p == 0:
        m //= p
        e += 1
    return e%2 == 0

for r in (71,179):
    out = [[0,0,0] for _ in range(11)]
    for n in range(r+216*((Y-2*r)//432+1),Y+1,216):
        for s in tags:
            m = n-s
            if m <= 0:
                continue
            weight = min(Y,2*(Y-s))
            gate = (m%8 in (1,5) and m%27 not in bad3
                    and even(m,7) and even(m,23))
            b = m in norm
            assert not b or gate
            if gate:
                row = out[n%11]
                row[0] += weight
                row[1] += weight*b
                row[2] += weight*(not even(m,11))
                assert not b or even(m,11)
    assert out[0][2] == 0 and all(out[t][2]>0 for t in (1,2))
    print(r,len(tags),out[:3])
