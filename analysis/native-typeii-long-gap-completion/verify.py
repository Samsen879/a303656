from math import gcd, isqrt

X, s, q, a = 10**11, 3**3+5, 13, 1
cases = [
    (3**11+5**9, 929, (71,101), (20,23),
     [(124898662804,39971,60091,(43,109)),
      (162311662948,39047,79939,(6091,))]),
    (3**17+5**7, 1129, (4597,), (20,27),
     [(124045968676,39079,61043,(47,127)),
      (153193081684,40429,72869,(73,101))]),
]
def prod(xs):
    z = 1
    for x in xs:
        z *= x
    return z

def prime(p):
    return p >= 2 and all(p % d for d in range(2, isqrt(p)+1))

for t,m,df,squares,rows in cases:
    d, h = prod(df), (t-s)//4
    D, c, j = m*d, q*a, 108
    assert t*t > X and t**4 <= X**3 and s**4 <= X
    assert m == sum(x*x for x in squares) and a == 1
    assert h % q and gcd(D,c*108) == 1
    assert q**10 > X and q**5 <= X
    K, E, signs = [], [], []
    for n,l,r,ef in rows:
        e, k = prod(ef), l*r
        assert all(map(prime, (q,l,r,*df,*ef)))
        assert len(set(df)) == len(df)
        assert min(ef)**80 > X
        assert l < r and l**12 > X**5 and l%4 == r%4
        assert X < n <= 2*X and n%216 == 4
        assert (n-s)%16 == (n-t)%16 == 4
        assert (d*e)**3 > X**2 and (d*e)**10 <= X**7
        assert min(d,e)**25 > X**8
        assert n == 4*q*a*k+s == 4*m*d*e+t
        assert gcd(m,a*k) == 1 and gcd((m*d*e)*(q*a*k),35) == 1
        K.append(k)
        E.append(e)
        signs.append(1 if l%4 == 1 else -1)

    l1,l2 = rows[0][1],rows[1][1]
    M = l1*l2
    assert len({z for row in rows for z in row[1:3]}) == 4
    assert E[1]-E[0] == c*j and K[1]-K[0] == D*j
    assert E[1]*K[0]-E[0]*K[1] == h*j
    assert gcd(h*D,M) == 1
    assert D%l1 == (-h*pow(E[0],-1,l1))%l1
    assert D%l2 == (-h*pow(E[1],-1,l2))%l2
    print(h, D, j, signs[0]*signs[1], M)
