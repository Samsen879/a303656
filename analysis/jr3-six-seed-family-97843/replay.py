#!/usr/bin/env python3
"""Exact replay for the 97843 shift-6 witness on the six-seed-silent family."""
from math import gcd, isqrt, lcm, prod
from sys import argv

T = (4, 3, 5, 4)
I = (1, 0, 0, 1)
# Base modulus prime, exact full order, unit in the sqrt(15) coefficient
BASE = ((23,24,10), (59,58,43), (67,33,34), (107,54,40), (139,140,90), (479,239,226))
K0 = 576381960
C, E = 178928, 167112
P, H, A = 97843, 48921, 48645
LOCAL_J = 4759572735
UNIT = 47538


def check(test, label):
    if not test:
        raise ValueError(label)


def prime(p):
    return p > 1 and all(p % d for d in range(2, isqrt(p) + 1))


def prime_divisors(n):
    p = 2
    while p*p <= n:
        if n % p == 0:
            yield p
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        yield n


def product(A, B, m):
    a, b, c, d = A
    e, f, g, h = B
    return tuple(x % m for x in (a*e+b*g, a*f+b*h, c*e+d*g, c*f+d*h))


def power(j, m):
    A, B = I, T
    while j:
        if j % 2:
            A = product(A, B, m)
        B = product(B, B, m)
        j //= 2
    return A


def residual(j, s, m):
    a, b, _, _ = power(j, m)
    return (70*(a+b)**2+4-s) % m


def order_certificate(m, order, factors):
    check(power(order, m) == I, ("order bound", m))
    check(all(power(order // q, m) != I for q in factors), ("exact order", m))


def crt(pairs):
    j, step = 0, 1
    for residue, modulus in pairs:
        d = gcd(step, modulus)
        check((residue-j) % d == 0, ("CRT compatibility", residue, modulus))
        j += step*((residue-j)//d*pow(step//d, -1, modulus//d) % (modulus//d))
        step = lcm(step, modulus)
    return j, step


def local_certificates():
    check(K0 == lcm(*(o for _, o, _ in BASE)), "base order")
    check(gcd(K0, prod(p for p, _, _ in BASE)) == 1, "independent growth factors")
    for p, order, unit in BASE:
        check(prime(p) and p % 4 == 3 and 0 < unit < p, ("base prime", p))
        order_certificate(p, order, prime_divisors(order))
        check(
            power(order, p*p) == (1, 3*p*unit % (p*p), 5*p*unit % (p*p), 1),
            ("prime-power lift", p),
        )
    check(C == lcm(16,106,211) and (E%16,E%106,E%211)==(8,56,0), "initial lock")
    check(power(C,211**2) == I and residual(E,2,211**2) == 92*211, "211 depth")
    check(power(16,64) == I and residual(8,10,256) == 192, "shift 10 parity")

    check(prime(P) and P%4 == 3 and prime(709) and H == 3*23*709, "new prime and order factors")
    check(pow(15,(P-1)//2,P) == 1, "split Pell field")
    order_certificate(P, H, (3,23,709))
    check(gcd(H,C) == 1 and gcd(H,K0) == 3 and A == 69*705, "shared-order factors")
    check(0 < A < H and H-1-A == 275 and 275%3 == 2, "reflected orientation")
    check(residual(A,6,P) == residual(275,6,P) == 0, "both roots")
    check(LOCAL_J%H == A and LOCAL_J%P == 0, "depth-one digit CRT")
    check(residual(LOCAL_J,6,P*P) == P*UNIT, "exact depth-one unit")
    check(power(H,P*P) != I and power(H*P,P*P) == I, "preserving prime-square period")
    check(pow(35,119,239) == 238 and pow((-273)%11,5,11)==10, "exceptional primes miss")
    print("p=97843, full order=48921, roots 48645 and 275")
    print("shared factor 69 | 48645; reflected root 275 already fails modulo 3")
    print("depth-one unit 47538 at j=0 mod 97843 and j=48645 mod 48921")


def fixture(exponents):
    check(len(exponents)==6 and min(exponents)>0, "six positive exponents")
    M = prod(p**e for (p, _, _), e in zip(BASE, exponents))
    k = K0*prod(p**(e-1) for (p, _, _), e in zip(BASE, exponents))
    factors = tuple(prime_divisors(K0)) + tuple(p for (p,_,_), e in zip(BASE,exponents) if e>1)
    order_certificate(M, k, factors)
    J, L = crt(((0,k),(E,C),(A,H),(0,P)))
    check(0<J<L and L == lcm(k,C,H*P), "progression")
    check(power(J,M)==power(L,M)==I, "full matrix returns")
    check(power(L,211**2)==power(L,P**2)==I and L%16==0, "preserving period")
    check(residual(J,2,211**2)==92*211, "same-return shift 2")
    check(residual(J,6,P**2)==UNIT*P, "same-return shift 6")
    check(residual(J,10,256)==192, "same-return shift 10")
    check(all(residual(J,6,p)==68%p!=0 for p,_,_ in BASE), "six old seeds silent")
    print(f"exponents={exponents}")
    print(f"M={M}\nk={k}\nJ={J}\nL={L}")
    print("shift 2 depth one at 211; shift 6 depth one at 97843; shift 10 odd depth by parity")


def main():
    local_certificates()
    if len(argv) == 1:
        fixture((1,1,1,1,1,1))
        fixture((2,3,4,2,3,2))
    else:
        fixture(tuple(int(x) for x in argv[1:]))
    print("PASS")


if __name__ == "__main__":
    main()

