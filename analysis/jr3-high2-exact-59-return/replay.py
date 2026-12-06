#!/usr/bin/env python3
"""Exact replay of the common 211, 97843 and 59 depths on full returns."""
from math import gcd, isqrt, lcm, prod
from sys import argv

T = (4,3,5,4)
I = (1,0,0,1)
# Five growth primes, their full base orders, and the first lift units.
BASE = ((23,24,10), (67,33,34), (107,54,40), (139,140,90), (479,239,226))
LOCK = ((0,16),(56,106),(0,211),(48645,48921),(0,97843),(11,29),(0,59))
FORBIDDEN = (29,53,709)


def check(ok, label):
    if not ok:
        raise ValueError(label)


def prime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))


def factors(n):
    d=2
    while d*d<=n:
        if n%d==0:
            yield d
            while n%d==0:
                n//=d
        d+=1
    if n>1:
        yield n


def product(A,B,m):
    a,b,c,d=A
    e,f,g,h=B
    return tuple(x%m for x in (a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h))


def power(j,m):
    A,B=I,T
    while j:
        if j%2:
            A=product(A,B,m)
        B=product(B,B,m)
        j//=2
    return A


def residual(j,s,m):
    a,b,_,_=power(j,m)
    return (70*(a+b)**2+4-s)%m


def exact_order(m,o,known_factors=None):
    f=factors(o) if known_factors is None else known_factors
    check(power(o,m)==I and all(power(o//p,m)!=I for p in f), ("full order",m))


def crt(pairs):
    j,n=0,1
    for a,m in pairs:
        d=gcd(m,n)
        check((a-j)%d==0, ("CRT compatibility",a,m))
        j+=n*((a-j)//d*pow(n//d,-1,m//d)%(m//d))
        n=lcm(n,m)
    return j,n


def admits_prime_power(p,e):
    check(prime(p) and e>=1, "supply a prime and positive exponent")
    if p in (2,3,5):
        return True
    if p in FORBIDDEN:
        return e==1
    d=p-(1 if pow(15,(p-1)//2,p)==1 else -1)
    for q in FORBIDDEN:
        while d%q==0:
            d//=q
    return power(d,p)==I


def local_checks():
    for p in (59,211,97843,29,53,709):
        check(prime(p), ("certificate prime",p))
    exact_order(59,58)
    exact_order(211,212)
    exact_order(97843,48921)
    check(power(29,59)==(58,0,0,58) and power(106,211)==(210,0,0,210), "scalar periods")
    for s,p,a,b,q in ((2,211,56,49,53),(6,97843,48645,275,709),(10,59,11,17,29)):
        check(p%4==3 and residual(a,s,p)==residual(b,s,p)==0, ("complete roots",p))
        check(a%q and b%q, ("both roots miss the forbidden order factor",p))
    for s,p,o,j,unit in ((2,211,106,10550,92),(6,97843,48921,4759572735,47538),
                         (10,59,29,649,20)):
        check(j%p==0 and residual(j,s,p*p)==p*unit, ("locked nonzero unit",p))
        check(power(2*p*o,p*p)==I, ("full prime-square period",p))
    for p,o,unit in BASE:
        exact_order(p,o)
        check(power(o,p*p)==(1,3*p*unit%(p*p),5*p*unit%(p*p),1), ("base lift",p))
    for p,o,entry in ((29,30,(1,725,87,1)),(53,13,(1,795,1325,1)),
                      (709,708,(1,353791,254531,1))):
        exact_order(p,o)
        exact_order(p*p,p*o)
        check(power(o,p*p)==entry!=I, ("first lift adds forbidden prime",p))
        check(admits_prime_power(p,1) and not admits_prime_power(p,2), ("growth threshold",p))
    check(power(4,16)==I and power(4,32)!=I, "initial two-adic matrix depth")
    check(power(16,64)==I and residual(0,10,256)==64, "even inert parity on 16 | j")
    print("Exact forbidden full-order factors: 29, 53, 709. No bound at 2.")


def native_fixture(a, exponents, extras):
    powers=tuple(p**e for (p,_,_),e in zip(BASE,exponents))
    M=2**a*prod(powers)*prod(extras)
    two_order=1 if a==0 else 2 if a==1 else 2**max(2,a-2)
    k=lcm(two_order,*(o*p**(e-1) for (p,o,_),e in zip(BASE,exponents)),
          *({29:30,53:13,709:708}[p] for p in extras))
    base_factors={2,3,5,7,11,13,59,239}
    known=sorted(base_factors|{p for p,_,_ in BASE})
    exact_order(M,k,(p for p in known if k%p==0))
    check(gcd(k,29*53*709)==1, "admitted order")
    J,L=crt(((0,k),)+LOCK)
    check(0<J<L and power(J,M)==power(L,M)==I, "complete returns")
    for s,p,unit in ((2,211,92),(6,97843,47538),(10,59,20)):
        check(power(L,p*p)==I and residual(J,s,p*p)==p*unit, ("same-return exact depth",s))
    check(J%16==L%16==0 and residual(J,10,256)==64, "second inert prime by parity")
    check(all(residual(J,6,p)==68%p!=0 for p,_,_ in BASE), "five blocked old primes")
    check(residual(J,6,59)==4, "sixth old shift-6 prime blocked by shift 10")
    print(f"Admitted M={M}, k={k}, J={J}, L={L}")
    print("Depth one at 211, 97843, 59; even inert parity for shift 10.")
    return M,k


def main():
    if len(argv)==3:
        p,e=map(int,argv[1:])
        print("admitted" if admits_prime_power(p,e) else "blocked")
        return
    check(len(argv)==1, "use replay.py or replay.py PRIME EXPONENT")
    local_checks()
    M,k=native_fixture(8,(1,1,1,1,1),(29,))
    check((M,k)==(81503206160128,159001920), "admitted base fixture")
    native_fixture(19,(2,1,3,1,2),(29,53,709))
    M_bad,k_bad=M*29,k*29
    exact_order(M_bad,k_bad,(2,3,5,7,11,29,239))
    J,L=crt(((0,k_bad),)+LOCK[:-2])
    check((M_bad,k_bad,J)==(2363592978643712,4611055680,53749474676110427417280),
          "29-only countercontrol")
    check(power(J,M_bad)==power(L,M_bad)==I, "blocked full return")
    check(residual(J,2,211**2)==92*211 and residual(J,6,97843**2)==47538*97843,
          "other two depths retained")
    check(residual(J,10,59)==5 and residual(J,10,256)==64, "59 blocked on high-2 phase")
    print(f"Blocked M={M_bad}, k={k_bad}, J={J}")
    print("29 is the only forbidden clock factor, and both 59 roots miss.")
    print("PASS")


if __name__ == "__main__":
    main()

