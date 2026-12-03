from math import gcd, lcm

T, I = (4, 3, 5, 4), (1, 0, 0, 1)
p, q, c = 211, 211**2, 211**3


def check(condition):
    if not condition:
        raise ArithmeticError("shift-2 control failed")


def mul(a, b, m):
    return tuple(sum(a[2*i+h]*b[2*h+j] for h in (0, 1)) % m
                 for i in (0, 1) for j in (0, 1))


def power(j, m):
    a = T if j >= 0 else (4, -3, -5, 4)
    b, j = I, abs(j)
    while j:
        if j & 1:
            b = mul(b, a, m)
        a, j = mul(a, a, m), j // 2
    return b


def n(j, m):
    a, b, _, _ = power(j, m)
    return (70*(a+b)**2 + 4) % m


check(p % 4 == 3 and all(p % d for d in range(2, 15)))
for t, m, primes in ((212, p, (2, 53)), (44732, q, (2, 53, 211))):
    check(power(t, m) == I and all(power(t//d, m) != I for d in primes))
check(power(44732, c) != I and power(212*p*p, c) == I)
for j in (49, 56):
    check(n(j, p) == 2 and n(-j-1, p) == 2)
check(power(2*49+1, p) != power(2*56+1, p))

# Direct root fails, reflected root succeeds on a literal mod-4 return.
source, target = 208, 33340
t, k = 44732, 4
g = gcd(2*k, t)
check((t//2) % g != 0 and (t//2-2*(2*source+1)) % g == 0)
check(power(source, 4) == power(target, 4) == I)
check(power(2*target+1, q) == tuple(-x % q for x in power(-2*source-1, q)))
check((n(source, q)-34, n(target, q)-2) == (80*p, 131*p))

# The unique shift-2 hit modulo 212 on this offset class freezes at depth 2.
e, k, source = 22740, 4*p*p, 6789932
check(power(e, 4) == power(k, 4) == I and (source-e) % k == 0)
check((e % 212, source % 212) == (56, 208))
check(lcm(k, 212) == 212*p*p and n(e, c)-2 == 16*q)
check(n(source, q)-34 == 152*p)

# Optional e=0 return control at one prime. The row hits and has depth 1.
j = 56 + 212*((-56) % p)
check(j % 106 == 56 and j % p == 0 and n(j, q)-2 == 92*p)

print("PASS: two signed roots, full return, and the infinite exact-depth-2 obstruction")
