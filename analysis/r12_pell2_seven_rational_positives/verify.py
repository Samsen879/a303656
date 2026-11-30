from math import isqrt

D = 2396217167350200
A = {0,1,2,4,5,8,9,10,13,16,17,18,20,25,26,29}
C = {
    0: ((0,-6,20),(0,12,10)), 5: ((2,-4,20),(1,8,10)),
    17: ((4,0,20),(1,0,10)), 18: ((3,0,20),(3,0,10)),
    26: ((5,0,20),(-1,0,10)), 29: ((2,0,20),(5,0,10)),
}
def sq(f,k):
    return sum(f[i]*f[k-i] for i in range(3) if 0 <= k-i < 3)

for a,(f,g) in C.items():
    assert [sq(f,k)+sq(g,k) for k in range(5)] == [a,0,180,0,500]

# +2 coordinates in U, using Z^2 = 4U + 4DU^2.
f = (1,748022920,151550056689912000)
g = (1,-748022560,151550103999024000)
assert [sq(f,k)+sq(g,k) for k in range(5)] == [
    2,720,8000+720*D,16000*D,8000*D*D,
]

cuts = [(1,67,8),(4,83,64),(8,59,14),(9,11,4),(10,79,75),
        (13,19,16),(16,263,21),(20,11,4),(25,71,29)]
assert {a for a,p,s in cuts} == A-(C.keys() | {2})
for a,p,s in cuts:
    assert p%4 == 3 and all(p%i for i in range(2,isqrt(p)+1))
    q = p*p
    inv = pow(1-D*s*s,-1,q)
    y,w = (1+D*s*s)*inv%q, 2*s*inv%q
    assert (y*y-D*w*w)%q == 1
    z = 2*y*w%q
    r = (500*z**4+180*z*z+a)%q
    assert r%p == 0 and r != 0
    print(a,p,s,r)
print("uniform",sorted(C.keys() | {2}))
