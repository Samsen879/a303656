#!/usr/bin/env python3
"""Sharp full-order class for the 211 and 97843 witnesses."""
from math import gcd, isqrt, lcm
from sys import argv

T = (4, 3, 5, 4)
I = (1, 0, 0, 1)
M0, K0 = 647722139473, 576381960
K0_FACTORS = (2,3,5,7,11,29,239)
C, E = 178928, 167112
P, H, A = 97843, 48921, 48645


def check(test, label):
    if not test:
        raise ValueError(label)


def prime(p):
    return p > 1 and all(p % d for d in range(2,isqrt(p)+1))


def product(A, B, m):
    a,b,c,d = A
    e,f,g,h = B
    return tuple(x % m for x in (a*e+b*g, a*f+b*h, c*e+d*g, c*f+d*h))


def power(j, m):
    A,B = I,T
    while j:
        if j % 2:
            A = product(A,B,m)
        B = product(B,B,m)
        j //= 2
    return A


def residual(j, s, m):
    a,b,_,_ = power(j,m)
    return (70*(a+b)**2+4-s) % m


def exact_order(m, order, prime_factors):
    check(power(order,m)==I, ("order bound", m))
    check(all(power(order//q,m)!=I for q in prime_factors), ("exact order", m))


def crt(pairs):
    j, step = 0, 1
    for residue, modulus in pairs:
        d = gcd(step,modulus)
        check((residue-j)%d == 0, ("CRT compatibility", residue, modulus))
        j += step*((residue-j)//d*pow(step//d,-1,modulus//d)%(modulus//d))
        step = lcm(step, modulus)
    return j,step


def allowed_prime_power(r, e):
    check(prime(r) and e>=1, "supply a prime and a positive exponent")
    if r == 2:
        return e <= 5
    if r in (3,5):
        return True
    if r in (53,709):
        return e == 1
    chi = 1 if pow(15,(r-1)//2,r)==1 else -1
    d = r-chi
    while d % 16 == 0:
        d //= 2
    for q in (53,709):
        while d % q == 0:
            d //= q
    return power(d,r)==I


def baseline():
    for p in (53,709,211,2837,P):
        check(prime(p), ("prime",p))
    exact_order(211,212,(2,53))
    exact_order(P,H,(3,23,709))
    check(H==3*23*709 and (211%4,P%4)==(3,3), "inert primes and full order factors")
    check(power(106,211)==(210,0,0,210), "211 scalar period")
    check(residual(56,2,211)==residual(49,2,211)==0, "211 complete roots")
    check((56%53,49%53)==(3,49), "both 211 roots miss factor 53")
    check(residual(A,6,P)==residual(275,6,P)==0, "97843 complete roots")
    check((A%709,275%709)==(433,275), "both 97843 roots miss factor 709")
    check(power(C,211**2)==I and residual(E,2,211**2)==92*211, "fixed shift-2 digit")
    j = 4759572735
    check(j%H==A and j%P==0 and residual(j,6,P*P)==47538*P, "fixed shift-6 digit")
    check(power(H*P,P*P)==I, "preserving full prime-square order")
    check(power(16,64)==I, "dyadic period")
    check((residual(0,10,256),residual(8,10,256))==(64,192), "dyadic phases")
    check(power(4,32)!=I and power(8,32)==I and power(8,64)!=I, "last allowed 2-power")
    exact_order(53,13,(13,))
    exact_order(709,708,(2,3,59))
    check(power(13,53**2)==(1,795,1325,1), "53 nontrivial lift")
    check(power(708,709**2)==(1,353791,254531,1), "709 nontrivial lift")
    check(power(4,16)==I and power(4,32)!=I, "dyadic initial depth")
    exact_order(53**2,689,(13,53))
    exact_order(709**2,501972,(2,3,59,709))
    check(allowed_prime_power(53,1) and not allowed_prime_power(53,2), "53 lift boundary")
    check(allowed_prime_power(709,1) and not allowed_prime_power(709,2), "709 lift boundary")
    check(all(allowed_prime_power(p,20) for p in (3,5,23,59,67,107,139,479)), "unbounded good lifts")
    check(not allowed_prime_power(211,1) and not allowed_prime_power(P,1), "witness primes as moduli")
    print("Prime-power thresholds: 2^5, 53^1, 709^1")


def controls():
    M = M0*32*53*709
    k = lcm(K0,8,13,708)
    exact_order(M,k,K0_FACTORS+(13,59))
    J,L = crt(((0,k),(E,C),(A,H),(0,P)))
    check((M,k,J,L)==(
        778862554719261472,442084963320,
        13269008002146165049861080,15776036249913668319711120
    ), "admitted fixture")
    check(power(J,M)==power(L,M)==I, "admitted complete returns")
    check(power(L,211**2)==power(L,P**2)==I and L%16==0, "admitted locked period")
    check((residual(J,2,211**2),residual(J,6,P**2),residual(J,10,256))==
          (92*211,47538*P,192), "admitted common valuations")
    print(f"Admitted M={M}, exact order={k}, J={J}")
    print("Shift 2 and 6 have exact depth one, and shift 10 has odd inert parity.")

    exact_order(2837,1418,(2,709))
    check(not allowed_prime_power(2837,1), "isolated obstructing growth prime")
    M = M0*2837
    k = lcm(K0,1418)
    check((M,k)==(1837587709684901,408654809640), "countercontrol modulus")
    exact_order(M,k,K0_FACTORS+(709,))
    check(k%16==8 and k%53!=0 and k%709==0, "709 only obstruction")
    J,L = crt(((0,k),(E,C)))
    check((J,L)==(7674128670229560,9139973472408240), "countercontrol phase")
    check(power(J,M)==power(L,M)==I, "countercontrol complete returns")
    check(residual(J,2,211**2)==92*211 and residual(J,10,256)==192, "other two conditions hold")
    check(residual(J,6,P)==67185, "actual blocked residual")
    print(f"Blocked M={M}, exact order={k}, J={J}")
    print("Neither 97843 root is reachable at any full return. Other two conditions are retained.")


def main():
    if len(argv) == 3:
        r,e = map(int,argv[1:])
        print("admitted" if allowed_prime_power(r,e) else "blocked")
        return
    check(len(argv)==1, "use replay.py or replay.py PRIME EXPONENT")
    baseline()
    controls()
    print("PASS")


if __name__ == "__main__":
    main()

