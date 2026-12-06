from math import isqrt, prod

X, K = 2**48, 2**26
A, q, s, t, p = 557, 1087, 3206, 62174, 88218103
split, D, J = (5, 5, 877, 953), 23, 111143
S = prod(split)
m, n = S*D*J, s + 9*A*q*p

def prime(r):
    return r > 1 and all(r % j for j in range(2, isqrt(r)+1))

assert X < n <= 2*X and n-t == 9*m
assert n % 216 == 11 and n % 7 == 2 and p % 168 == 127
assert X**501 <= p**1000 <= X**990 and q**1000 >= X
assert (p*q)**100000 <= X**99999
assert all(map(prime, (A, q, p, D, J, *split)))
assert A % 4 == 1 and all(r % 4 == 1 for r in split)
assert all(r % 4 == 3 for r in (p, q, D, J))
assert D < X**(1/8) < J and K*J <= m and S < K
cross = [k for k in (1, J) if K*k <= m < D*K*k]
direct = sum(a*b for d, a in ((1,1), (D,-1))
                   for j, b in ((1,1), (J,-1)) if S*d*j < K)
assert cross == [111143] and direct == 1
print(n, S, D, cross, direct)
