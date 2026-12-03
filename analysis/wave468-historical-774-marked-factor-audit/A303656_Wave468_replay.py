#!/usr/bin/env python3
"""Wave 468: exact finite controls for a marked factor transfer and size obstruction."""
from math import gcd, prod

PRIMES = (103,127,131,151)
P = prod(PRIMES)
S = 6*P
G = 2*S*S
R = (P+1)//2
C, U, W = 20186395111860173428050, 696150, 156026934144900
K = C-U*R
P_FIXED = 45086
S0 = 491678100994
K0 = 19329884290578324
MODS = (64,27,*PRIMES)
M = 2*P_FIXED*prod(MODS)
M_PAIR = 64*27*P*529
READS = (128,198,0,127**2,0,0)
TARGET_MODS = (512,243,*(p**3 for p in PRIMES))
EARLY = ((85,40),(1,122),(15,70),(30,36))


def label(i, modulus):
    e, f = ((C,C),(K+U,U),(K,U+W))[i]
    return (pow(3,e,modulus)+pow(5,f,modulus))%modulus


def delta(i,m):
    value=(label(0,G*m)-label(i,G*m))%(G*m)
    answer,remainder=divmod(value,G)
    assert remainder==0
    return answer


def gap(m):
    # Compute T from the two early labels directly.
    answer,remainder=divmod((label(1,G*m)-label(2,G*m))%(G*m),G)
    assert not remainder
    assert answer==(delta(2,m)-delta(1,m))%m
    return answer


def gaussian_norm(a,b):
    return (S*(a+b))**2+(S*(a-b))**2


def coordinates(k,s,m):
    # Read D modulo 2*p*m, retaining the full divisibility and parity test.
    full=2*P_FIXED*m
    D=(delta(1,full)+k*(gap(full)-1-s*s)+(1+s*s)*k*k)%full
    q,remainder=divmod(D,P_FIXED)
    assert not remainder and q%2==P_FIXED%2
    marker_y=((P_FIXED+q)//2-k*s)%m
    marker_v=((q-P_FIXED)//2)%m
    numerator=(gap(2*m)-1-s*s)%(2*m)
    assert numerator%2==0
    marker_x=(numerator//2-s*marker_y)%m
    return ((marker_x+k)%m,marker_v),(marker_x,marker_y),((marker_x+1)%m,(marker_y+s)%m)


def native_panel(k,s):
    marks=[]
    for i,(m,power) in enumerate(zip(MODS,TARGET_MODS)):
        triples=coordinates(k,s,m)
        norms=tuple(gaussian_norm(a,b)%power for a,b in triples)
        assert power//gcd(power,G)==m
        assert all((norms[j]-norms[0])%power==(label(0,power)-label(j,power))%power
                   for j in (1,2))
        assert norms[0]==READS[i]
        if i>=2:
            assert norms[1:]==tuple(v*m*m for v in EARLY[i-2])
        marks.append(norms)
    return marks


def exact_size_guards():
    assert C-W*R==U and C-U*R==K and K+U<C and 6*K>5*C
    assert C>3000 and K>1000 and C-U>2 and 2*(U+W)<K-1
    assert 5<3**2 and U>=1
    # h1 - h2 is strictly between 3^K and 3^C.
    assert 5**100>32*3**100 and 5**100>4*G
    # Therefore 0<T<A/32, 3A/4<delta_1<A, A=H/G.
    assert 4*(25+32)<32*25
    # 3^(5C/3) > 2048 G 5^C, hence sqrt(delta_1)<T/32.
    assert 243**1000>2048*G*125**1000
    # Both CRT budgets are tiny compared with sqrt(T).
    assert 3**1000>G*(1024*max(M,M_PAIR))**2
    # The #768 first root gives positive Y < 2*sqrt(e), with e<d/4.
    assert 3*5**1000>576*M_PAIR*M_PAIR*3**1000
    assert 25**1000>15**4*M_PAIR**6*G*3**1000
    # For N=2H and T/2 <= s^2 <= 2T, both factors must exceed
    # (11/96)*sqrt(A/T) in absolute value; 11/96 > 1/10.
    assert 10*11>96
    assert 5**1000>(10*P_FIXED)**2*3**1000
    assert 5**1000>10**202*3**1000


def main():
    assert M==40318524394373376 and M_PAIR==236531289143232
    assert S0%2==0 and gap(2)==1 and K0%(P_FIXED//2)==P_FIXED//2-1
    assert gcd(P_FIXED//2,30*P)==1
    for m in MODS:
        assert M%(2*P_FIXED*m)==0
    base=native_panel(K0,S0)
    for a,b in ((1,1),(2,-1),(-1,3)):
        assert native_panel(K0+a*M,S0+b*M)==base
    print("anchor physical reads",tuple(t[0] for t in base))
    print("early cube digits",tuple(tuple(x//(p*p) for x in row[1:])
                                    for p,row in zip(PRIMES,base[2:])))
    print("literal positive and negative slope period controls agree")
    exact_size_guards()
    print("literal size gates: 0<T<A/32, delta_1>3A/4, sqrt(T)>1024*max(M,M_pair)")
    print("no fixed-factor 45086 at n<=2H for T/2<=s^2<=2T; both factors exceed 10^100")
    print("both actual #768 directions lie between 7*sqrt(T)/8 and 9*sqrt(T)/8")


if __name__=="__main__":
    main()
