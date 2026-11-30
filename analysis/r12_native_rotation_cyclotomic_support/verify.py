from itertools import product
from math import prod

E,U,W = 20186395111860173428050,696150,156026934144900
K = E-U*(127*103*131*151+1)//2
L = U//2
P = (3,5,7,13,17)
ds = sorted(prod(p**e for p,e in zip(P,v))
            for v in product(range(3),range(3),range(2),range(2),range(2)))
pairs = ((K//U+1,1),(K//U,(U+W)//U))
assert K%U == W%U == 0 and len(ds) == 72 and ds[-1] == L

def component(a,b,d):
    r = 1
    for v in product((0,1),repeat=5):
        k = prod(p for p,t in zip(P,v) if t)
        if d%k == 0:
            c = 2*(d//k)
            f = (pow(3,a*c,67)+pow(5,b*c,67))%67
            assert f
            r = r*pow(f,1 if sum(v)%2==0 else -1,67)%67
    return r

S = [tuple(d for d in ds if pow(component(a,b,d),33,67)==66)
     for a,b in pairs]
assert S[0] == S[1] and len(S[0]) == 36 and S[0][-1] == L
assert [component(a,b,L) for a,b in pairs] == [46,11]
for d in S[0]:
    for p in (2,)+P:
        if 4*d%p:
            continue
        m = 4*d
        while m%p == 0:
            m //= p
        assert (p-1)%m != 0
print("PASS",len(S[0]),4*L+1)
