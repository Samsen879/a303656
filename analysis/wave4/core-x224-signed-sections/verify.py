"""Run with python3 verify.py. No target search."""
from math import gcd, isqrt
from itertools import product


def norm_test(r):
    assert r > 0
    p = 2
    while p*p <= r:
        parity = 0
        while r % p == 0:
            r //= p
            parity ^= 1
        if p % 4 == 3 and parity:
            return False
        p += 1
    return r % 4 != 3


def check(T, U, V, d, a, b, c):
    D = a*a+b*b
    h = D-c*c
    w = a*U+b*V+c*T
    Z = a*V-b*U
    assert T > d > 0 and T*T-U*U-V*V == d*d
    assert Z*Z == h*T*T+2*c*w*T-w*w-D*d*d
    assert (h*T+c*w)**2-h*Z*Z == D*(w*w+h*d*d)
    assert (D*U, D*V) == (a*(w-c*T)-b*Z, b*(w-c*T)+a*Z)
    if h == 0:
        assert c*w > 0
        g = gcd(c,w)
        assert gcd(w*w+c*c*d*d,c*w) == g*g*gcd(d*d,abs(w)//g)
    return w


def replay():
    counts = [0,0,0]
    # Use R=27,S=3 for a
    # blocked pair at legal shifts 4,28, with valuations 3 and 1.
    for T,U,V,d in [(15,9,0,12),(3,2,-2,1),(5,0,4,3)]:
        for a,b,c in product(range(-6,7), repeat=3):
            if a or b:
                check(T,U,V,d,a,b,c)
                h = a*a+b*b-c*c
                counts[1+(h>0)-(h<0)] += 1
    print('negative/null/positive checks',counts)
    assert not norm_test(27) and not norm_test(3)
    seeds, finals = set(), set()
    X = 10**7
    for i,j in product(range(5,11,2), repeat=2):
        if gcd(i,j) != 1:
            continue
        for x in range(-35,36):
            m = 1-(i*i+j*j)//2-i*x
            if m % j:
                continue
            y = m//j
            S = x*x+y*y
            if not 2500 <= 9*S <= 10000:
                continue
            T,U,V = S+1,S+x*i+y*j,x*j-y*i
            assert 2*check(T,U,V,1,-1,0,1) == i*i+j*j
            assert T%2 and norm_test(T-1) and norm_test(T+1)
            seeds.add(T+3)
            if U < V:
                U,V = -U,-V
            w = U+V
            while 8*T < X:
                t,u,v = 3*T+2*U-2*V,2*T+2*U-V,-2*T-U+2*V
                assert 3*T <= t < 6*T and u >= v
                assert check(t,u,v,1,1,1,0) == w
                T,U,V = t,u,v
            assert T%2 and T+3 <= X and abs(w)<10000
            assert norm_test(T-1) and norm_test(T+1)
            finals.add(T+3)
    print('distinct seeds / finals',len(seeds),len(finals))
    print('final target range',min(finals),max(finals))


if __name__ == '__main__':
    replay()
