from itertools import product
from math import isqrt

R = 65396421571633785192988665795799908976761183832315208965600461190487137424689259487378897397395758565835217697830340
M = 773907807641020057780009262531832291005138444959113164889440712048735469690575180412179232966502654800735695276005814074240

def mul(a,b,d):
    x,y = a
    u,v = b
    return x*u+d*y*v,x*v+y*u

def norm(a):
    return sum(x*x for x in a)

def pell(n,q):
    a,g = (1,0),(9801,1820)
    while n:
        if n&1:
            a = tuple(c%q for c in mul(a,g,29))
        g = tuple(c%q for c in mul(g,g,29))
        n //= 2
    return a

def encode(Y,W,coords,s,n):
    width = (W+s-1)//s
    assert (n+1)**2 > s**(2*len(coords))
    inv = pow(Y,-1,W)
    seen = {}
    for d in product(range(n+1),repeat=2):
        rr = tuple(c*inv%W for z in coords for c in mul(d,z,-1))
        box = tuple(c//width for c in rr)
        if box not in seen:
            seen[box] = d,rr
            continue
        old,ss = seen[box]
        den = tuple(x-y for x,y in zip(d,old))
        out = []
        for i,z in enumerate(coords):
            a = tuple(rr[j]-ss[j] for j in (2*i,2*i+1))
            tail = [x-Y*y for x,y in zip(mul(den,z,-1),a)]
            assert all(x%W==0 for x in tail)
            out.append((a,tuple(x//W for x in tail)))
        assert den != (0,0) and max(map(abs,den))<=n
        return den,out
    raise AssertionError("pigeonhole failure")

Y,W = 9801,1820
f,g = (17199,1520),(17678,34323)
forms = ((1,61),(13,73))
t = 40500*W**4+1620*W**2
assert Y*Y-29*W*W == 1
assert [norm(f),norm(g)] == [c*Y*Y+e*W*W for c,e in forms]
assert mul(f,g,-1) == (251872962,617191837)
assert norm(mul(f,g,-1)) == t+13
assert t+36 == 430672944**2+508808970**2

n = 1+isqrt(W-1)
for z,(c,e) in zip((f,g),forms):
    d,[(a,b)] = encode(Y,W,(z,),n,n)
    h = max(map(norm,(a,b,d)))
    assert c*h>=W or e*h>=Y
    print("separate", d,a,b,h)

s = 1
while s**3<W:
    s += 1
d,pairs = encode(Y,W,(f,g),s,s*s)
for (a,b),(c,e),z in zip(pairs,forms,(f,g)):
    assert tuple(Y*x+W*y for x,y in zip(a,b)) == mul(d,z,-1)
    lo,A = divmod(norm(a)-c*norm(d),W)
    hi,B = divmod(norm(b)-e*norm(d),Y)
    assert A==B==0 and (lo or hi)
    S = -lo*Y-hi*W
    J = 2*(a[0]*b[1]-a[1]*b[0])
    assert S == 2*sum(x*y for x,y in zip(a,b))
    assert J*J == 4*norm(a)*norm(b)-S*S
print("shared",d,pairs)

q = 4259**2
assert pell(M,q)==(1,0)
w = pell(R,q)[1]
assert (2*(40500*w**4+1620*w*w)+73)%q==4259*4017
