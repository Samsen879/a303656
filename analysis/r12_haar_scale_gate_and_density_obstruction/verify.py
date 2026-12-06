from math import isqrt

p = 42043
assert p % 4 == 3 and all(p % d for d in range(2,isqrt(p)+1))
for a in (9, pow(5,18,p)):
    assert pow(a,7007,p) == 1
    assert all(pow(a,7007//q,p) != 1 for q in (7,11,13))

def read(q,i,j):
    return (pow(3,630*i,q)+pow(5,5+90*j,q)) % q

B11 = [(23,0),(67,0),(199,14)]
B13 = [(79,77),(131,81)]
B7 = [(127,55),(211,124)]

def live(rows,i,j):
    return all(read(q,i,j) != t for q,t in rows)

assert live(B11+B13+B7+[(43,3)],0,0)
counts = (
    sum(live(B11,i,j) for i in range(11) for j in range(11)),
    sum(live(B13,i,j) for i in range(13) for j in range(13)),
    sum(live(B7,0,j) for j in range(7)),
)
assert counts == (98,161,5)
print(counts, 98*161*5, 121*169*7)
