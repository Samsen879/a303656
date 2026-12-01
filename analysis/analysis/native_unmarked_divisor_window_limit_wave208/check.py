from math import prod

def factor(n):
    f = []
    p = 2
    while p*p <= n:
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        if e:
            f.append((p,e))
        p += 1
    if n > 1:
        f.append((n,1))
    return f

def divisors(f):
    ds = [1]
    for p,e in f:
        ds = [d*p**j for d in ds for j in range(e+1)]
    return ds

s,t = 3**10+5**4, 3**8+5**8
X,z = 49*10**8,10**4
assert s%343 == t%343 == 335
for r,n,balanced in (
    (71, 2944230407, True),
    (71, 3022985951, False),
    (179,2962641275, False),
):
    assert 3*X//5 < n <= 4*X//5 and n%216 == r
    assert (n-s)%343 == (n-t)%343 == 49
    assert (n-s)%43 and (n-t)%43
    m,k = (n-s)//49,(n-t)//49
    fm,fk = factor(m),factor(k)
    for w,f in ((m,fm),(k,fk)):
        assert prod(p**e for p,e in f) == w
        assert all(p <= z and (p%4 != 3 or e%2 == 0) for p,e in f)
    if balanced:
        assert m == 7417*8101 and m//7417 <= z
        assert z//2 <= 7417 <= 2*z
        assert all(p%4 == 1 for p,e in factor(7417))
    else:
        assert all(d < z//2 or d > 2*z for d in divisors(fm))
print("true unmarked pairs with and without a balanced divisor passed")