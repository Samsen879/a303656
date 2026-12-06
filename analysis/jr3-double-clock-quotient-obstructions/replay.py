#!/usr/bin/env python3
"""Exact certificates for the double-clock shift-10 obstructions."""
from math import gcd, isqrt, lcm, prod
from sys import argv

T = (4,3,5,4)
I = (1,0,0,1)
ODD_ORDER = 3*5*29*47
LOCK = ((56,106),(0,211),(48645,48921),(0,97843))
SUMS = (
    (1,0,1),
    (3,51,2),
    (7,153168,25795),
    (9,8492267,1075404),
    (19,4319250900379595,530939823361638),
    (23,10214057951291874357,8388543869026996640),
)
FACTORS_29 = ((2,6),(59,2),(233,1),(523,1),(7481,1),(18269,1),
              (15228307,1),(140881361,1),(147305443,1),(267143011,1))
DYADIC_NORMS = (
    ((2,2),(751,1)),
    ((2,2),(503,1),(4583,1)),
    ((2,2),(17,2),(1553,1),(47399057,1)),
    ((2,2),(31,2),(1469057,1),(61769567,1),(20758758751,1)),
)
C47 = 790843968091083929481339442454030014478486020801269173501923676517487


def check(ok, label):
    if not ok:
        raise ValueError(label)


def prime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))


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


def exact_order(m,o,factors):
    check(power(o,m)==I and all(power(o//q,m)!=I for q in factors), ("exact order",m))


def residual(j,s,m):
    a,b,_,_=power(j,m)
    return (70*(a+b)**2+4-s)%m


def trace(n,one,norm):
    a,b=2,one
    for _ in range(n):
        a,b=b,one*b-norm*a
    return a


def K(m):
    return 7**m*trace(m,8,1)-trace(m,-8,49)


def crt(pairs):
    j,L=0,1
    for a,m in pairs:
        g=gcd(L,m)
        check((a-j)%g==0, ("CRT",a,m))
        j+=L*((a-j)//g*pow(L//g,-1,m//g)%(m//g))
        L=lcm(L,m)
    return j,L


def native_family(a):
    check(a>=0,"nonnegative 2-exponent")
    M=29**2*47**2*2**a
    k=ODD_ORDER*2**max(4,a-2)
    exact_order(M,k,(2,3,5,29,47))
    J,L=crt(((0,k),)+LOCK)
    check(power(J,M)==power(L,M)==I, "actual full returns")
    check(power(L,211**2)==power(L,97843**2)==I, "retained depth periods")
    check(residual(J,2,211**2)==92*211 and residual(J,6,97843**2)==47538*97843, "retained exact depths")
    check(residual(J,10,256)==64 and residual(J,10,59)==5 and residual(J,10,283)==64, "native shift 10")
    for index,p,bad,s in ((1,211,163,2),(3,97843,13199,6)):
        locks=list(LOCK)
        locks[index]=(bad,p)
        wrong,_=crt(((0,k),)+tuple(locks))
        check(power(wrong,M)==I and residual(wrong,s,p*p)==0, ("forbidden depth-one digit",p))
    print(f"a={a}, M={M}, k={k}, J={J}, L={L}")
    print("Exact depth one at 211 and 97843; shift-10 odd part 1 mod 4; 59 and 283 silent.")


def common_controls():
    exact_order(29**2,870,(2,3,5,29))
    exact_order(47**2,2256,(2,3,47))
    check(power(4,16)==I and power(4,32)!=I, "dyadic depth")
    check(power(16,64)==I and residual(0,10,256)==64, "dyadic phase")
    for s,p,h,a,b,j,u,slope in (
        (2,211,106,56,49,10550,92,125),
        (6,97843,48921,48645,275,4759572735,47538,71657),
    ):
        check(a+b==h-1 and residual(a,s,p)==residual(b,s,p)==0, ("two roots",p))
        check(j%p==0 and j%h==a and residual(j,s,p*p)==u*p, ("zero digit and slope anchor",p))
        check((residual(j+h,s,p*p)//p-u)%p==slope*h%p, ("digit slope",p))
        check(power(2*h*p,p*p)==I, ("digit period",p))
    check((-92*pow(125,-1,211))%211==163, "211 bad digit")
    check((-47538*pow(71657,-1,97843))%97843==13199, "97843 bad digit")
    check(crt(((56,106),(48645,48921)))==(2934984,5185626), "common scalar phase")


def quotient_controls():
    for m,u,v in SUMS:
        check(K(m)==64*(u*u+v*v) and gcd(u,v)==1, ("primitive sum of squares",m))
    check(K(5)==64*379*20959, "exact fifth quotient integer")
    check(K(29)==prod(p**e for p,e in FACTORS_29), "exact 29 factorization")
    for m,ps in ((5,(379,20959)),(29,tuple(p for p,_ in FACTORS_29))):
        check(all(prime(p) for p in ps), ("prime factors",m))
        check(all(p%(m*m) not in (1,m*m-1) for p in ps if p%4==3), ("extra order factor",m))
    x=91529793312084451703427484077448360019
    y=177673564617887335802561900173453174956
    check(K(53)==64*2543*72503*409477*(x*x+y*y) and gcd(x,y)==1, "53 inert support")
    check(all(prime(p) for p in (2543,72503,409477)) and 409477%4==1, "53 named factors")
    for p,o,h,a,b in ((2543,2544,1272,455,816),(72503,72504,36252,8892,27359)):
        exact_order(p,o,tuple(q for q in (2,3,53,19) if o%q==0))
        check(o==2*h and h%106==0 and a+b==h-1, ("53 roots period",p))
        check(residual(a,10,p)==residual(b,10,p)==0 and 56 not in (a%106,b%106),
              ("53 root conflict with 211",p))
    check(K(47)==64*283*7237*66457*C47, "47 cofactor identity")
    check(all(prime(p) for p in (283,7237,66457)) and (7237%4,66457%4)==(1,1),
          "47 checked factors")
    check(283%2209 not in (1,2208), "old 283 clock is too small")
    x,y,d=-32,-6,7
    for n,fac in enumerate(DYADIC_NORMS,2):
        modulus=2**(n+4)
        check(x*x+55*y*y==prod(p**e for p,e in fac), ("dyadic norm",n))
        check(all(prime(p) and p%modulus!=modulus-1 for p,_ in fac), ("dyadic support",n))
        x,y,d=x*x-55*y*y-2*d*d,2*x*y,d*d
    print("Odd quotient exclusions: 1, 3, 5, 7, 9, 19, 23, 29, 53.")
    print("Pure dyadic escape requires order at least 64 and p+1 divisible by 2^(t+7).")
    print("The 47 cofactor is retained as an unresolved necessary filter.")


def main():
    common_controls()
    quotient_controls()
    if len(argv)==1:
        native_family(11)
        native_family(37)
    else:
        check(len(argv)==2, "use replay.py or replay.py a")
        native_family(int(argv[1]))
    print("PASS")


if __name__=="__main__":
    main()

