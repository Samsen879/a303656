def mul(a, b, d, q):
    x, y = a
    u, v = b
    return (x*u+d*y*v)%q, (x*v+y*u)%q

def pw(a, n, d, q):
    b = (1, 0)
    while n:
        if n & 1:
            b = mul(b, a, d, q)
        a = mul(a, a, d, q)
        n //= 2
    return b

def hits(seed, U, d, C, k, period):
    q = 5**k
    return [t for t in range(period)
            if mul(seed, pw(U, t, d, q), d, q)[0] == C%q]

U = (19601, 13860)
assert hits((1,1), U, 2, 6, 3, 25) == [24]
assert hits((1,5), U, 2, 1, 5, 125) == [0,109]
assert hits((1,5), U, 2, -24, 4, 25) == [2,7,12,17,22]
assert hits((1,5), U, 2, -24, 5, 125) == []

eps = (16421658242965910275055840472270471049,
       638728478116949861246791167518480580)
seed = (555298474747610,21598607426149)
n, cap, q = 1690646306849,1902767489573,5**26
assert eps[0]**2-661*eps[1]**2 == 1
assert seed[0]**2-661*seed[1]**2 == -2931**2
assert (eps[0]%5,eps[1]%25) == (4,5)
digits = [(mul(seed,pw(eps,n+2*k*5**25,661,5*q),661,5*q)[0]-645)//q
          for k in range(5)]
assert digits == [1,4,2,0,3]
assert n < cap < n+6*5**25 < 2*5**26
print("PASS")
