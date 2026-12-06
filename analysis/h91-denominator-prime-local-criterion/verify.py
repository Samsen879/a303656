from math import gcd

w = 145136801226917022041956472894336429954

def norm(a, b):
    return a*a - 250*b*b

def F(a, b):
    d = norm(a, b)
    r = a*b + w*d
    return 11*r*r + (200*b*b + 36*d)*r - 16*d*d

assert norm(1929, 122) == 41 and gcd(1929, 122) == 1
assert [x for x in range(41) if norm(x, 1) % 41 == 0] == [2, 39]
assert all(pow(F(x, 1), 20, 41) == 40 for x in (2, 39))

assert norm(7969, 504) == 31**2 and gcd(7969, 504) == 1
assert 504 % 8 == 0 and 7969 * pow(504, -1, 31) % 31 == 8
assert F(7969, 504) % 32 == 4 and pow(F(8, 1), 15, 31) == 1

assert norm(253, 16) == 9 and gcd(253, 16) == 1
assert tuple(F(253, 16) % p for p in (32, 3, 7)) == (4, 1, 6)
for y in range(128):
    # Odd a allows the harmless scale a=1, since F is homogeneous.
    v=F(1,y)
    test=(y%8==0 or y%32 in (6,10))
    mod=v%128
    # The nonzero mod-128 lifts covered by the test have the correct odd mod-8 part.
    assert mod
    k=(mod&-mod).bit_length()-1
    assert k<=4 and (((k%2==0) and (mod>>k)%8==1)==test)
print("literal 41^j exclusion and 31^{2j}/d=9 local escape fixtures passed")
