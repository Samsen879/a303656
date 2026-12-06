from math import isqrt, lcm

P = 39929
J = 441*P
L = lcm(42,P-1)
assert L == 119784 and all(P%d for d in range(2,isqrt(P)+1))

def residue(k,ell,m):
    q = J*m
    a = (pow(3,540+L*k,q)+pow(5,270+L*ell,q)
         -pow(3,113,q)-pow(5,200,q)+7986363) % q
    assert a%J == 0
    return a//J

assert pow(5,L,27) == 10
assert pow(3,L,343) == pow(5,L,343) == 197
assert (residue(0,0,9),residue(0,0,49)) == (2,15)
assert (residue(0,1,9)-2)%9 == 8
assert residue(1,0,9) == 2
assert residue(0,0,343) == 309
assert all((residue(k,l,343)-309)%343 == 156
           for k,l in ((1,0),(0,1)))
assert residue(0,80,343) == 49*5
assert residue(0,206,441) == 399  # 3 mod 9 and 7 mod 49