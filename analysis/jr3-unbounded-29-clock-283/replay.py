#!/usr/bin/env python3
"""Exact replay for the three witnesses on 29-power, high-2 returns."""
from math import gcd, isqrt, lcm, prod
from sys import argv

T = (4,3,5,4)
I = (1,0,0,1)
LOCK = ((0,16),(56,106),(0,211),(48645,48921),(0,97843),(42,141),(0,283))
OLD = ((23,24,10),(59,58,43),(67,33,34),(107,54,40),(139,140,90),(479,239,226))


def check(ok, label):
    if not ok:
        raise ValueError(label)


def prime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))


def prime_factors(n):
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


def exact_order(m,o,known=None):
    fs=prime_factors(o) if known is None else known
    check(power(o,m)==I and all(power(o//q,m)!=I for q in fs), ("full order",m))


def residual(j,s,m):
    a,b,_,_=power(j,m)
    return (70*(a+b)**2+4-s)%m


def crt(pairs):
    j,L=0,1
    for r,m in pairs:
        g=gcd(L,m)
        check((r-j)%g==0, ("CRT",r,m))
        j+=L*((r-j)//g*pow(L//g,-1,m//g)%(m//g))
        L=lcm(L,m)
    return j,L


def order2(a):
    return 1 if a==0 else 2 if a==1 else 2**max(2,a-2)


def local_checks():
    for p in (29,47,53,709,211,97843,283):
        check(prime(p), ("prime",p))
    for s,p,o,h,a,b,q in ((2,211,212,106,56,49,53),
                           (6,97843,48921,48921,48645,275,709),
                           (10,283,141,141,42,98,47)):
        check(p%4==3, ("inert prime",p))
        exact_order(p,o)
        check(h==o//gcd(o,2) and 0<=a<h and 0<=b<h, ("scalar period",p))
        check(a!=b and residual(a,s,p)==residual(b,s,p)==0, ("two complete roots",p))
        check(a%q!=0 and b%q!=0, ("forbidden order factor",p))
    for s,p,h,a,j,unit in ((2,211,106,56,10550,92),(6,97843,48921,48645,4759572735,47538),
                             (10,283,141,42,11886,122)):
        check(j%h==a and j%p==0, ("prime-square address",p))
        check(residual(j,s,p*p)==unit*p and power(2*h*p,p*p)==I, ("exact stable depth",p))
    check(gcd(141,48921)==3 and 42%3==48645%3==0 and 98%3==2, "shared factor 3")
    check(pow(15,141,283)==1 and 141//gcd(42,141)==47, "split odd residual clock")
    for p,o,entry in ((29,30,(1,725,87,1)),(47,48,(1,2068,1974,1)),
                      (53,13,(1,795,1325,1)),(709,708,(1,353791,254531,1))):
        exact_order(p,o)
        check(power(o,p*p)==entry!=I, ("nontrivial lift",p))
        exact_order(p*p,p*o)
    for p,o,unit in OLD:
        exact_order(p,o)
        check(power(o,p*p)==(1,3*p*unit%(p*p),5*p*unit%(p*p),1), ("old growth", p))
    check(power(4,16)==I and power(4,32)!=I and power(16,64)==I, "dyadic periods")
    print("283 roots 42,98 mod 141; excess clock 47; depth-one unit 122.")
    print("Sharp forbidden factors for full return orders: 47, 53, 709.")


def verify(M,k):
    check(gcd(k,47*53*709)==1, "admitted full order")
    J,L=crt(((0,k),)+LOCK)
    check(0<J<L and power(J,M)==power(L,M)==I, "full returns")
    for s,p,unit in ((2,211,92),(6,97843,47538),(10,283,122)):
        check(power(L,p*p)==I and residual(J,s,p*p)==p*unit, ("common exact depth",s))
    check(J%16==L%16==0 and residual(J,10,256)==64, "even inert parity")
    print(f"M={M}, exact k={k}, J={J}, period={L}")
    return J


def main():
    local_checks()
    if len(argv)==3:
        a,b=map(int,argv[1:])
        check(a>=0 and b>=2, "use nonnegative a and b at least 2")
        M=2**a*29**b
        k=lcm(order2(a),30*29**(b-1))
        exact_order(M,k)
        verify(M,k)
    else:
        check(len(argv)==1, "use replay.py or replay.py a b")
        core,k=2**11*29**2,222720
        exact_order(core,k)
        J=verify(core,k)
        exact_order(core*47,k)
        check(verify(core*47,k)==J, "first power of 47 preserves the index")
        M=2**16*29**3*prod(p for p,_,_ in OLD)
        k6=lcm(order2(16),30*29**2,*(o for _,o,_ in OLD))
        exact_order(M,k6)
        J=verify(M,k6)
        check(all(residual(J,6,p)==68%p!=0 for p,_,_ in OLD), "six old seeds silent")

        M,k=core*47**2,k*47
        exact_order(M,k)
        check(k%47==0 and gcd(k,53*709)==1, "47-only obstruction")
        J,L=crt(((0,k),)+LOCK[:-2])
        check(power(J,M)==power(L,M)==I, "blocked family still returns")
        check(residual(J,2,211**2)==92*211 and residual(J,6,97843**2)==47538*97843,
              "other two exact depths preserved")
        check(J%16==0 and residual(J,10,256)==64 and residual(J,10,283)==64,
              "native excluded 283 root")
        print(f"Blocked M={M}, exact k={k}, J={J}; both 283 roots miss modulo 47.")
    print("PASS")


if __name__ == "__main__":
    main()

