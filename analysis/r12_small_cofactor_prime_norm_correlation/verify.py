from math import isqrt, prod

X, s, t, A, q = 2**48, 3206, 62174, 557, 1087
rows = [
    (88223983, (5, 7237, 1476191917), True),
    (88227679, (293, 431, 571, 727, 1019), False),
]
def prime(p):
    return p > 1 and all(p % d for d in range(2, isqrt(p)+1))

for p, factors, hit in rows:
    n = s + 9*A*q*p
    assert X < n <= 2*X and n % 216 == 11 and n % 7 == 2
    assert p % 168 == 127 and q % 4 == 3 and A % 4 == 1
    assert all(map(prime, (A, q, p, *factors)))
    assert X**501 <= p**1000 <= X**990 and q**1000 >= X
    assert (p*q)**100000 <= X**99999
    assert n-t == 9*prod(factors) and len(set(factors)) == len(factors)
    assert all(f >= 431 for f in factors if f % 4 == 3)
    assert all(f % 4 == 1 for f in factors) == hit
    print(n, (n-t)//9, hit)

