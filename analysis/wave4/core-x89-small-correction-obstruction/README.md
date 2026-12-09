# CORE-X89 — An obstruction to progression coverage by small power corrections

The source branch was read at 9271d477220329de1168160dd00305d07dd9e3f2. CORE-X86 supplies the balanced Pell orbit and the short rational-rotation result. The argument here uses only the residual, independently of the choice of Gaussian coordinates or quadratic form.

## Simultaneous exact valuations

Fix an arithmetic progression q = r mod M with M positive. For a finite nonempty set S of positive corrections C, take y=2M and let r0 be the representative of r in [1,M]. Set

    F_C = C*y^2 - 1
    P = product(F_C for C in S)
    Q = (1 + (y*r0 - 1)*P^2)/y.

Each F_C is positive and 3 mod 4, so it has a prime p = 3 mod 4 with odd e=v_p(F_C). Each F_C is -1 mod y^2. Thus P^2=1 mod y^2, Q is an integer, and Q=r0 mod y. Also gcd(P,y)=1. Every integer q in Q mod M*P^2 satisfies q=r mod M and y*q=1 mod P^2. For its residual,

    y^2*(q^2-C) = (y*q)^2 - 1 - F_C.

The first two terms together are divisible by p^(2e), and the last term has valuation exactly e. As p does not divide y, the residual has valuation exactly e. The same inverse congruence works for shared primes, including when the F_C have different valuations at a shared prime. The constructed Q is at least P^2/2, so Q^2>max(S), and we may always take positive lifts beyond sqrt(max(S)). By the sum-of-two-squares criterion, every listed residual is obstructed.

## Height for actual exponent rectangles

Use the distinct C=3^c+5^d-1 with 0<=c<=A and 0<=d<=B. Then

    log P <= (A+1)*(B+1)*(log(2*y^2) + max(A*log(3), B*log(5))).

For fixed M, taking A=B=L gives log(M*P^2)=O_M((L+1)^3). For every sufficiently large X, take L=floor(k*(log X)^(1/3)) with fixed sufficiently small k>0. Then M*P^2<X, so [X,2X) contains a q in the constructed residue class. These corrections are all legal there since 3^L+5^L=o(X^2). Thus, in every fixed progression, some q in every sufficiently large dyadic window has no solution with both exponents at most L. In particular these targets rule out a uniform correction bound exp(o((log q)^(1/3))) in any such progression. With A fixed the same argument permits B=floor(k*sqrt(log X)), with k depending on A and M. With B fixed the symmetric claim holds. For progressions consisting of multiples of 6 take 6|M and 6|r.

The obstruction applies regardless of the integrality, height or balance mechanism used to recover the coordinates. It leaves larger legal corrections available and produces neither a full-menu counterexample nor a representation theorem on a progression.

## Exact replay and positive control

For M=6, r=0, A=B=1, the four distinct corrections and witness primes are given below. The replay regenerates the target, independently checks prime status by trial division, and checks the exact valuations by direct residual reduction. A balanced positive representation at that same target uses c=1, d=3.

~~~python
from math import isqrt, prod

y, r0 = 12, 6
pairs = [(1, 11), (3, 431), (5, 719), (7, 19)]
P = prod(C*y*y - 1 for C, _ in pairs)
q, rem = divmod(1 + (y*r0 - 1)*P*P, y)
assert rem == 0 and q == 11782038561198747538566 and q % 6 == 0
assert {C for C, _ in pairs} == {
    3**c + 5**d - 1 for c in range(2) for d in range(2)
}
for C, p in pairs:
    assert p % 4 == 3 and all(p % j for j in range(2, isqrt(p)+1))
    R = q*q - C
    assert R > 0 and R % p == 0 and R % (p*p) != 0

a, b = 5598548207294011429135, 10366903618158088377998
assert a*a + b*b + 3 + 5**3 == 1 + q*q
assert 2*q <= 5*a <= 3*q and 8*q <= 10*b <= 9*q
~~~
