from math import isqrt
from runpy import run_path

A = {0,1,2,4,5,8,9,10,13,16,17,18,20,25,26,29}
def sq(n):
    return n >= 0 and isqrt(n)**2 == n

flat = {a for a in A if sq(5*a-81)}
linear = {a for a in A if a%5==0 and sq(a//5)
          and any(sq(9+b*5*isqrt(a//5)) for b in (-1,1))}
assert flat == {17,18,26,29} and linear == {0,5}

C = {
    0: ((0,-6,20),(0,12,10)), 5: ((2,-4,20),(1,8,10)),
    17:((4,0,20),(1,0,10)),   18:((3,0,20),(3,0,10)),
    26:((5,0,20),(-1,0,10)),  29:((2,0,20),(5,0,10)),
}
for a,coords in C.items():
    out = [0]*5
    for u in coords:
        for i,x in enumerate(u):
            for j,y in enumerate(u):
                out[i+j] += x*y
    assert out == [a,0,180,0,500]

for r in (1,2):
    roots = [x for x in range(30) if x%5 in (r,5-r)]
    assert min(roots[i+5]**2-roots[i]**2 for i in (0,1)) > 145
assert 15**2 > 145 and 5*3**2 > 29

s = run_path("verify_nine.py")
R,M,P = s["R"],s["M"],s["power"]
assert set(s["coordinates"](1,0))-set(C) == {1,13,16}
assert P(R,2)[1] == P(M,2)[1] == 0
assert all(P(R,p*p)==P(M,p*p)==(1,0) for p in (3,7))
p = 4259
y,w = P(R,p*p)
Z = 2*y*w % (p*p)
assert P(M,p*p)==(1,0)
assert (2*(500*Z**4+180*Z*Z)+73)%(p*p) == p*4017
print("quartic", sorted(C), "protected extra", [1,13,16], "e73", p*4017)
