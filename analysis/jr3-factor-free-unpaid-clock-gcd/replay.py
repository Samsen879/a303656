#!/usr/bin/env python3
"""Exact order-gcd certificates for unpaid shift-10 quotients."""
from functools import lru_cache
from math import gcd, lcm
from sys import argv

T = (4,1)
I = (1,0)
PAID = 3*5*23*29*47
COFACTOR = 790843968091083929481339442454030014478486020801269173501923676517487


def check(ok, label):
    if not ok:
        raise ValueError(label)


def mul(A,B,m):
    x,y=A
    u,v=B
    return (x*u+15*y*v)%m,(x*v+y*u)%m


def square(A,m):
    x,y=A
    return (x*x+15*y*y)%m,2*x*y%m


def power(j,m):
    A,B=I,T
    while j:
        if j%2:
            A=mul(A,B,m)
        B=square(B,m)
        j//=2
    return A


def residual(j,s,m):
    x,y=power(j,m)
    return (70*(x+3*y)**2+4-s)%m


def trace(n,t,d):
    a,b=2,t
    for _ in range(n):
        a,b=b,t*b-d*a
    return a


@lru_cache(maxsize=None)
def K(m):
    return 7**m*trace(m,8,1)-trace(m,-8,49)


def strip_support(n,d):
    while (g:=gcd(n,d))!=1:
        n//=g
    return n


def prime_factors(n):
    p=2
    while p*p<=n:
        if n%p==0:
            yield p
            while n%p==0:
                n//=p
        p+=1
    if n>1:
        yield n


def power_with_twos(odd,b,n):
    a=power(odd,n)
    for _ in range(b):
        a=square(a,n)
    return a


def order_gcd(n,odd,b):
    if n==1:
        return 1
    x,y=power_with_twos(odd,b,n)
    return gcd(n,x-1,y)


def quotient_filter(m):
    check(m>0 and m%2==1, "supply a positive odd quotient")
    n=strip_support(K(m),30)
    b=(n+1).bit_length()-1
    odd=PAID*m
    head=order_gcd(n,odd,b)
    remaining=head
    for q in prime_factors(m):
        remaining=strip_support(remaining,order_gcd(remaining,odd//q,b))
    return head,remaining


def valuation(n,p):
    v=0
    while n%p==0:
        n//=p
        v+=1
    return v


def crt(pairs):
    j,L=0,1
    for a,m in pairs:
        g=gcd(L,m)
        check((a-j)%g==0, ("CRT",a,m))
        j+=L*((a-j)//g*pow(L//g,-1,m//g)%(m//g))
        L=lcm(L,m)
    return j,L


def native_control():
    M=29**2*47**2*2**11
    k=(3*5*29*47)*2**9
    check(power(k,M)==I and all(power(k//q,M)!=I for q in (2,3,5,29,47)), "exact full return order")
    J,L=crt(((0,k),(56,106),(0,211),(48645,48921),(0,97843)))
    check((J,L)==(89851118036806110720,186775209518673630720), "native index")
    check(power(J,M)==power(L,M)==I, "actual complete returns")
    check(power(L,211**2)==power(L,97843**2)==I, "retained depth periods")
    check(residual(J,2,211**2)==92*211 and residual(J,6,97843**2)==47538*97843, "retained exact depths")
    check(residual(J,10,256)==64 and residual(J,10,283)==64, "native shift-10 control")
    check(residual(42,10,283)==0 and power(141,283)==I and power(47,283)!=I
          and power(3,283)!=I, "283 actual clock")
    print(f"Native control: M={M}, k={k}, J={J}; 211 and 97843 depth one.")


def main():
    if len(argv)==2:
        m=int(argv[1])
        head,left=quotient_filter(m)
        print(f"m={m} order-gcd={head} exact-support carrier={left}")
        return
    check(len(argv)==1, "use replay.py or replay.py ODD_QUOTIENT")
    check(K(47)==64*283*7237*66457*COFACTOR, "exact original cofactor")
    check(gcd(COFACTOR,30)==1 and (COFACTOR+1).bit_length()-1==228, "cofactor support and bound")
    x,y=power_with_twos(PAID*47,228,COFACTOR)
    check(3*y%COFACTOR==746029523413673145036198864199896248207675585237529277094787295758437,
          "exact cofactor entry")
    check(gcd(COFACTOR,x-1,y)==gcd(COFACTOR,3*y)==1, "cofactor excluded directly")
    print("C47: gcd with the upper-right entry of T^(2^228 * 470235 * 47) is 1.")

    for m,expected in ((1,1),(29,13747),(47,283),(841,13747),(1363,3890401),(2209,6251753)):
        head,left=quotient_filter(m)
        check((head,left)==(expected,1), ("exact order quotient excluded",m))
        print(f"m={m}: order-gcd={head}, exact-support carrier={left}")

    check(quotient_filter(53)==(2543,2543), "nonempty arithmetic filter")
    check(power(2544,2543)==I and all(power(2544//r,2543)!=I for r in (2,3,53)),
          "2543 exact full order")
    check(residual(455,10,2543)==residual(816,10,2543)==0 and 1272%106==0
          and 56 not in (455%106,816%106), "nonempty carrier still misses native phase")

    C29=K(29)//K(1)
    C1711=K(1711)*K(1)//(K(29)*K(59))
    C141=K(141)*K(1)//(K(3)*K(47))
    check(C29*K(1)==K(29), "exact cyclotomic quotient")
    check(C1711*K(29)*K(59)==K(1711)*K(1), "exact cyclotomic quotient")
    check(C141*K(3)*K(47)==K(141)*K(1), "exact cyclotomic quotient")
    check(valuation(C29,59)==valuation(C1711,59)==2, "two primitive branches and p-step")
    check(valuation(K(47)//K(1),283)==valuation(C141,283)==1, "different primitive branches")
    check(strip_support(59**2,59)==1, "remove the entire forbidden prime support")
    print("Cyclotomic valuation controls: 59 contributes twice at 29 and 1711; 283 once at 47 and 141.")
    native_control()
    print("PASS")


if __name__=="__main__":
    main()

